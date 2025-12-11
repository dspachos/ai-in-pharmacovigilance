#!/usr/bin/env python3
"""
Web Content Fetcher - A tool to fetch and extract readable content from web pages.
"""

import argparse
import asyncio
import aiohttp
import sys
import os
from readability import parse
from urllib.parse import urlparse
import time
import re
import dspy


def configure_dspy_lm():
    """Configure DSPy language model with environment variables.

    Requires:
        - LLM_BASE_URL: The base URL for the LiteLLM endpoint
        - LLM_API_KEY: API key for the endpoint

    Returns:
        dspy.LM: Configured language model
    """
    # Configure language model with custom LiteLLM endpoint
    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")

    if base_url and api_key:
        # Configure DSPy with custom OpenAI-compatible endpoint
        # Using the new DSPy API format with kwargs
        lm = dspy.LM(
            "openai/claude-3-5-sonnet",
            api_base=base_url,
            api_key=api_key,
            temperature=0.0,
            max_tokens=4000,
        )
        dspy.settings.configure(lm=lm)
        return lm
    else:
        raise ValueError(
            "Please set LLM_BASE_URL and LLM_API_KEY environment variables"
        )


def create_dspy_agent():
    """Create and return a DSPy agent for demographic prediction.

    Returns:
        A configured DSPy agent/module for predicting age and gender
    """
    # Ensure DSPy is configured
    try:
        lm = configure_dspy_lm()
    except ValueError as e:
        print(f"⚠️  DSPy configuration error: {e}")
        print("Continuing without demographic analysis...")
        return None

    # Define DSPy signature for demographic prediction
    class DemographicPrediction(dspy.Signature):
        """Predict the age and gender of person(s) mentioned in the content.

        The content may contain information about one or multiple people. For each
        person identified, provide their estimated age and gender based on contextual
        clues, language patterns, and explicit mentions in the text.
        """
        content = dspy.InputField(desc="Text content to analyze for demographic information")
        predictions = dspy.OutputField(desc="JSON object with demographic predictions. Use format: {'persons': [{'age': number, 'gender': 'male/female/unknown', 'confidence': high/medium/low, 'evidence': 'supporting text'}]}")

    # Define DSPy module for demographic prediction
    class DemographicPredictor(dspy.Module):
        def __init__(self):
            super().__init__()
            self.predict = dspy.ChainOfThought(DemographicPrediction)

        def forward(self, content):
            # Truncate content if too long
            if len(content) > 8000:
                content = content[:8000] + "..."

            return self.predict(content=content)

    # Create and return the agent
    agent = DemographicPredictor()
    return agent


async def process_with_dspy_agent(agent, content, url):
    """Process content using DSPy demographic predictor.

    Args:
        agent: DSPy agent instance
        content (str): Content to process
        url (str): Source URL for reference

    Returns:
        dict: Processed content with demographic predictions
    """
    if not agent:
        return {
            "url": url,
            "demographics": None,
            "error": "DSPy agent not available",
            "success": False
        }

    try:
        # Use DSPy agent to predict demographics
        result = agent(content=content)

        # Parse the JSON response
        import json
        try:
            predictions = json.loads(result.predictions)
        except json.JSONDecodeError:
            # If JSON parsing fails, try to extract the information
            predictions = {"raw_response": result.predictions}

        # Display the demographic predictions
        print(f"\n{'-' * 20} Predicted Demographics {'-' * 20}")

        if isinstance(predictions, dict) and 'persons' in predictions:
            for i, person in enumerate(predictions['persons'], 1):
                print(f"Person {i}:")
                print(f"  Age: {person.get('age', 'unknown')}")
                print(f"  Gender: {person.get('gender', 'unknown')}")
                print(f"  Confidence: {person.get('confidence', 'unknown')}")
                print(f"  Evidence: {person.get('evidence', 'not provided')}")
                print()
        else:
            print("Demographic predictions:", predictions)

        print(f"{'-' * 60}")

        return {
            "url": url,
            "demographics": predictions,
            "success": True
        }

    except Exception as e:
        print(f"✗ Error analyzing demographics with DSPy: {e}")
        return {
            "url": url,
            "demographics": None,
            "error": str(e),
            "success": False
        }


def read_urls_from_file(file_path):
    """Read URLs from a file, one URL per line."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            urls = [
                line.strip() for line in f if line.strip() and not line.startswith("#")
            ]
        return urls
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)


async def fetch_webpage_content(session, url, timeout=10, dspy_agent=None):
    """Fetch content from a webpage and extract readable text using python-readability."""
    try:
        # Add headers to mimic a browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        # Fetch the webpage
        async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
            response.raise_for_status()
            html_content = await response.text()

            # Extract readable content
            readable_article = parse(html_content, base_uri=url)

            # Get the best available content
            content = None
            if readable_article.text_content:
                content = readable_article.text_content
            elif readable_article.content:
                # Strip HTML from content if text_content is not available
                content = re.sub(r'<[^<]+?>', '', readable_article.content)
                content = re.sub(r'\s+', ' ', content).strip()
            else:
                # Fallback: extract text using regex
                content = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL)
                content = re.sub(r'<style[^>]*>.*?</style>', '', content, flags=re.DOTALL)
                content = re.sub(r'<[^<]+?>', '', content)
                content = re.sub(r'\s+', ' ', content).strip()
                if len(content) < 100:
                    content = "No readable content found"

            # Clean up the content
            if content and content != "No readable content found":
                content = re.sub(r'\n\s*\n', '\n\n', content)
                content = content.strip()

            # Process content with DSPy agent if available
            demographics = None
            if dspy_agent and content and content != "No readable content found":
                demographics_result = await process_with_dspy_agent(dspy_agent, content, url)
                demographics = demographics_result.get("demographics")

            return {
                "url": url,
                "title": readable_article.title,
                "content": content,
                "demographics": demographics,
                "success": True,
            }

    except aiohttp.ClientError as e:
        print(f"Error fetching {url}: {e}")
        return {
            "url": url,
            "title": None,
            "content": None,
            "demographics": None,
            "success": False,
            "error": str(e),
        }
    except Exception as e:
        print(f"Error processing {url}: {e}")
        return {
            "url": url,
            "title": None,
            "content": None,
            "demographics": None,
            "success": False,
            "error": str(e),
        }


def validate_url(url):
    """Basic URL validation."""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False


async def process_urls(urls, delay, timeout, dspy_agent=None):
    """Process all URLs concurrently with rate limiting."""
    connector = aiohttp.TCPConnector(limit=5, limit_per_host=1)
    timeout_config = aiohttp.ClientTimeout(total=timeout)

    async with aiohttp.ClientSession(connector=connector, timeout=timeout_config) as session:
        tasks = []
        for i, url in enumerate(urls):
            if not validate_url(url):
                print(f"Skipping invalid URL: {url}")
                continue

            print(f"\nProcessing URL {i+1}/{len(urls)}")

            # Create task for each URL
            task = fetch_webpage_content(session, url, timeout, dspy_agent)
            tasks.append(task)

            # Add delay between creating tasks (but not between executing them)
            if i < len(urls) - 1 and delay > 0:
                await asyncio.sleep(delay)

        # Execute all tasks
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to error results
        processed_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                processed_results.append({
                    "url": urls[i] if i < len(urls) else "unknown",
                    "title": None,
                    "content": None,
                    "demographics": None,
                    "success": False,
                    "error": str(result),
                })
            else:
                processed_results.append(result)

        return processed_results


def main():
    """Main function to handle command line arguments and process URLs."""
    parser = argparse.ArgumentParser(
        description="Fetch and extract readable content from web pages listed in a file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py urls.txt
  python main.py /path/to/urls.txt --delay 2
        """,
    )

    parser.add_argument("file_path", help="Path to file containing URLs (one per line)")
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Delay between requests in seconds (default: 1.0)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Request timeout in seconds (default: 30)",
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="Only show summary information, not full content",
    )

    args = parser.parse_args()

    # Read URLs from file
    urls = read_urls_from_file(args.file_path)

    if not urls:
        print("No URLs found in the file.")
        sys.exit(1)

    print(f"Found {len(urls)} URL(s) to process.")

    # Create DSPy agent for demographic prediction
    dspy_agent = create_dspy_agent()

    # Process URLs asynchronously
    start_time = time.time()
    results = asyncio.run(process_urls(urls, args.delay, args.timeout, dspy_agent))
    end_time = time.time()

    # Print summary
    print(f"\n{'=' * 60}")
    print("PROCESSING SUMMARY")
    print(f"{'=' * 60}")

    successful = sum(1 for r in results if r["success"])
    failed = len(results) - successful
    with_demographics = sum(1 for r in results if r.get("demographics") is not None)
    duration = end_time - start_time

    print(f"Total URLs processed: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"With demographic analysis: {with_demographics}")
    print(f"Total time: {duration:.2f} seconds")
    print(f"Average time per URL: {duration/len(results):.2f} seconds")

    if failed > 0:
        print(f"\nFailed URLs:")
        for result in results:
            if not result["success"]:
                print(f"  - {result['url']}: {result.get('error', 'Unknown error')}")

    # Show demographic summary if available
    if with_demographics > 0:
        print(f"\n{'=' * 60}")
        print("DEMOGRAPHIC ANALYSIS SUMMARY")
        print(f"{'=' * 60}")

        total_persons = 0
        for result in results:
            if result.get("demographics") and isinstance(result["demographics"], dict) and "persons" in result["demographics"]:
                persons = result["demographics"]["persons"]
                if isinstance(persons, list):
                    total_persons += len(persons)
                    print(f"\n{result['url']}: {len(persons)} person(s) identified")

        print(f"\nTotal persons identified across all URLs: {total_persons}")


if __name__ == "__main__":
    main()