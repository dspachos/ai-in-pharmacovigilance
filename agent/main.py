#!/usr/bin/env python3
"""
Web Content Fetcher - A tool to fetch and extract readable content from web pages.
"""

import argparse
import asyncio
import json
import os
import sys
import time

import aiohttp
import dspy

from fetcher import WebContentFetcher


def configure_dspy_lm():
    """Configure DSPy language model with environment variables.

    Requires:
        - LLM_BASE_MODEL: The model identifier (e.g., openai/gpt-4, claude-3-sonnet)
        - LLM_BASE_URL: The base URL for the LiteLLM endpoint
        - LLM_API_KEY: API key for the endpoint

    Returns:
        dspy.LM: Configured language model
    """
    # Configure language model with custom LiteLLM endpoint
    model = os.getenv("LLM_BASE_MODEL")
    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")

    if model and base_url and api_key:
        # Configure DSPy with custom OpenAI-compatible endpoint
        # Using the new DSPy API format with kwargs
        lm = dspy.LM(
            model,
            api_base=base_url,
            api_key=api_key,
            temperature=0.0,
            max_tokens=4000,
        )
        dspy.settings.configure(lm=lm)
        return lm
    else:
        raise ValueError(
            "Please set LLM_BASE_MODEL, LLM_BASE_URL and LLM_API_KEY environment variables"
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

    # Define DSPy signature for demographic, medication, and adverse events prediction
    class DemographicMedicationAndAdverseEventsPrediction(dspy.Signature):
        """Predict demographics, extract medication information, and identify adverse events for person(s) mentioned in the content.

        The content may contain information about one or multiple people. For each
        person identified, provide their estimated age group, gender, medications
        mentioned (brand name or active ingredient) with dosage, and any adverse events
        or side effects they're experiencing.

        Age groups:
        - child (0-12)
        - teenager (13-17)
        - young_adult (18-25)
        - adult (26-45)
        - middle_aged (46-65)
        - senior (65+)

        Look for:
        - Medications: Brand names (e.g., Tylenol, Advil, Prozac, Zoloft), active ingredients (e.g., acetaminophen, ibuprofen, fluoxetine, sertraline), dosage information
        - Adverse events: Side effects, adverse reactions, symptoms caused by medications, negative experiences with drugs
        """

        content = dspy.InputField(
            desc="Text content to analyze for demographic, medication, and adverse event information"
        )
        predictions = dspy.OutputField(
            desc="JSON object with predictions. Use format: {'persons': [{'age_group': 'child/teenager/young_adult/adult/middle_aged/senior', 'gender': 'male/female/unknown', 'medications': [{'name': 'drug_name', 'dosage': 'dosage_info_or_null'}], 'adverse_events': [{'event': 'description_of_adverse_event', 'related_medication': 'medication_name_or_null'}], 'confidence': 'high/medium/low', 'evidence': 'supporting text'}]}"
        )

    # Define DSPy module for demographic, medication, and adverse events prediction
    class DemographicMedicationAndAdverseEventsPredictor(dspy.Module):
        def __init__(self):
            super().__init__()
            self.predict = dspy.ChainOfThought(
                DemographicMedicationAndAdverseEventsPrediction
            )

        def forward(self, content):
            # Truncate content if too long
            if len(content) > 8000:
                content = content[:8000] + "..."

            return self.predict(content=content)

    # Create and return the agent
    agent = DemographicMedicationAndAdverseEventsPredictor()
    return agent


async def process_with_dspy_agent(agent, content, url):
    """Process content using DSPy demographic, medication, and adverse events predictor.

    Args:
        agent: DSPy agent instance
        content (str): Content to process
        url (str): Source URL for reference

    Returns:
        dict: Processed content with demographic, medication, and adverse event predictions
    """
    if not agent:
        return {
            "url": url,
            "demographics": None,
            "error": "DSPy agent not available",
            "success": False,
        }

    try:
        # Use DSPy agent to predict demographics, medications, and adverse events
        result = agent(content=content)

        # Parse the JSON response
        import json

        try:
            predictions = json.loads(result.predictions)
        except json.JSONDecodeError:
            # If JSON parsing fails, try to extract the information
            predictions = {"raw_response": result.predictions}

        # Define age group ranges for display
        age_group_ranges = {
            "child": " (0-12)",
            "teenager": " (13-17)",
            "young_adult": " (18-25)",
            "adult": " (26-45)",
            "middle_aged": " (46-65)",
            "senior": " (65+)",
        }

        # Display the demographic, medication, and adverse events predictions
        print(f"\n{'-' * 20} Predicted AD {'-' * 20}")

        if isinstance(predictions, dict) and "persons" in predictions:
            for i, person in enumerate(predictions["persons"], 1):
                age_group = person.get("age_group", person.get("age", "unknown"))
                age_display = (
                    age_group + age_group_ranges.get(age_group, "")
                    if age_group != "unknown"
                    else "unknown"
                )

                print(f"Person {i}:")
                print(f"  Age Group: {age_display}")
                print(f"  Gender: {person.get('gender', 'unknown')}")

                # Display medications if present
                medications = person.get("medications", [])
                if medications and isinstance(medications, list):
                    print(f"  Medications:")
                    for med in medications:
                        med_name = med.get("name", "unknown")
                        dosage = med.get("dosage")
                        if dosage:
                            print(f"    • {med_name} - {dosage}")
                        else:
                            print(f"    • {med_name} - dosage not specified")
                else:
                    print(f"  Medications: None identified")

                # Display adverse events if present
                adverse_events = person.get("adverse_events", [])
                if adverse_events and isinstance(adverse_events, list):
                    print(f"  Adverse Events:")
                    for event in adverse_events:
                        event_desc = event.get("event", "unknown")
                        related_med = event.get("related_medication")
                        if related_med:
                            print(f"    • {event_desc} (related to: {related_med})")
                        else:
                            print(f"    • {event_desc}")
                else:
                    print(f"  Adverse Events: None identified")

                print(f"  Confidence: {person.get('confidence', 'unknown')}")
                print(f"  Evidence: {person.get('evidence', 'not provided')}")
                print()
        else:
            print(
                "Demographic, medication, and adverse events predictions:", predictions
            )

        print(f"{'-' * 60}")

        return {"url": url, "demographics": predictions, "success": True}

    except Exception as e:
        print(
            f"✗ Error analyzing demographics, medications, and adverse events with DSPy: {e}"
        )
        return {"url": url, "demographics": None, "error": str(e), "success": False}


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


async def fetch_webpage_content(fetcher, session, url, timeout=10, dspy_agent=None):
    """Fetch content from a webpage using the fetcher with caching."""
    try:
        # Get content using fetcher (with caching)
        content_data = await fetcher.get_content(session, url, timeout)

        if content_data.get("status") == "error":
            print(f"Error fetching {url}: {content_data.get('error', 'Unknown error')}")
            return {
                "url": url,
                "title": None,
                "content": None,
                "demographics": None,
                "success": False,
                "error": content_data.get("error", "Unknown error"),
                "source": content_data.get("source", "unknown"),
            }

        # Display source information
        source = content_data.get("source", "unknown")
        source_icon = "🗂️" if source == "cache" else "🌐"
        print(f"  {source_icon} Content from {source}")

        # Extract content
        title = content_data.get("title")
        content = content_data.get("content")

        # Process content with DSPy agent if available
        demographics = None
        if dspy_agent and content and content != "No readable content found":
            demographics_result = await process_with_dspy_agent(
                dspy_agent, content, url
            )
            demographics = demographics_result.get("demographics")

        return {
            "url": url,
            "title": title,
            "content": content,
            "demographics": demographics,
            "success": True,
            "source": source,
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
            "source": "error",
        }


async def process_urls(urls, delay, timeout, dspy_agent=None):
    """Process all URLs concurrently with rate limiting and caching."""
    # Initialize fetcher with caching
    fetcher = WebContentFetcher(cache_dir=".cache", cache_ttl_hours=24)

    # Show cache info at start
    cache_info = fetcher.get_cache_info()
    if cache_info["valid_files"] > 0:
        print(
            f"Cache: {cache_info['valid_files']} valid files ({cache_info['total_size_mb']} MB)"
        )

    connector = aiohttp.TCPConnector(limit=5, limit_per_host=1)
    timeout_config = aiohttp.ClientTimeout(total=timeout)

    async with aiohttp.ClientSession(
        connector=connector, timeout=timeout_config
    ) as session:
        tasks = []
        for i, url in enumerate(urls):
            if not fetcher.validate_url(url):
                print(f"Skipping invalid URL: {url}")
                continue

            print(f"\nProcessing URL {i + 1}/{len(urls)}")

            # Create task for each URL
            task = fetch_webpage_content(fetcher, session, url, timeout, dspy_agent)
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
                processed_results.append(
                    {
                        "url": urls[i] if i < len(urls) else "unknown",
                        "title": None,
                        "content": None,
                        "demographics": None,
                        "success": False,
                        "error": str(result),
                        "source": "exception",
                    }
                )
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
    parser.add_argument(
        "--clear-cache",
        action="store_true",
        help="Clear the content cache before processing",
    )

    args = parser.parse_args()

    # Read URLs from file
    urls = read_urls_from_file(args.file_path)

    if not urls:
        print("No URLs found in the file.")
        sys.exit(1)

    print(f"Found {len(urls)} URL(s) to process.")

    # Clear cache if requested
    if args.clear_cache:
        print("\n{'=' * 60}")
        print("CLEARING CACHE")
        print(f"{'=' * 60}")
        fetcher = WebContentFetcher()
        fetcher.clear_cache()
        print(f"{'=' * 60}")

    # Create DSPy agent for demographic prediction
    dspy_agent = create_dspy_agent()

    # Process URLs asynchronously
    start_time = time.time()
    results = asyncio.run(process_urls(urls, args.delay, args.timeout, dspy_agent))
    end_time = time.time()

    # Show failed URLs if any
    failed = sum(1 for r in results if not r["success"])
    if failed > 0:
        print(f"\nFailed URLs ({failed}):")
        for result in results:
            if not result["success"]:
                print(f"  - {result['url']}: {result.get('error', 'Unknown error')}")

    # Show cache status
    fetcher = WebContentFetcher()
    cache_info = fetcher.get_cache_info()
    print(
        f"\nCache: {cache_info['valid_files']} files ({cache_info['total_size_mb']} MB)"
    )


if __name__ == "__main__":
    main()
