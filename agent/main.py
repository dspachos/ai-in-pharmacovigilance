#!/usr/bin/env python3
"""
Web Content Fetcher - A tool to fetch and extract readable content from web pages.
"""

import argparse
import asyncio
import aiohttp
import sys
from readability import parse
from urllib.parse import urlparse
import time
import re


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


async def fetch_webpage_content(session, url, timeout=10):
    """Fetch content from a webpage and extract readable text using python-readability."""
    try:
        # Add headers to mimic a browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        print(f"\n{'=' * 60}")
        print(f"Fetching: {url}")
        print(f"{'=' * 60}")

        # Fetch the webpage
        async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
            response.raise_for_status()
            html_content = await response.text()
            print(f"Fetched {len(html_content)} characters of HTML")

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

            # Output the extracted content
            print(f"Title: {readable_article.title}")
            print(f"URL: {url}")
            print(f"Content Length: {len(content)} characters")
            print(f"\n{'-' * 40} CONTENT {'-' * 40}")
            print(content)
            print(f"{'-' * 60}")

            return {
                "url": url,
                "title": readable_article.title,
                "content": content,
                "success": True,
            }

    except aiohttp.ClientError as e:
        print(f"Error fetching {url}: {e}")
        return {
            "url": url,
            "title": None,
            "content": None,
            "success": False,
            "error": str(e),
        }
    except Exception as e:
        print(f"Error processing {url}: {e}")
        return {
            "url": url,
            "title": None,
            "content": None,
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


async def process_urls(urls, delay, timeout):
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
            task = fetch_webpage_content(session, url, timeout)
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

    # Process URLs asynchronously
    start_time = time.time()
    results = asyncio.run(process_urls(urls, args.delay, args.timeout))
    end_time = time.time()

    # Print summary
    print(f"\n{'=' * 60}")
    print("PROCESSING SUMMARY")
    print(f"{'=' * 60}")

    successful = sum(1 for r in results if r["success"])
    failed = len(results) - successful
    duration = end_time - start_time

    print(f"Total URLs processed: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Total time: {duration:.2f} seconds")
    print(f"Average time per URL: {duration/len(results):.2f} seconds")

    if failed > 0:
        print(f"\nFailed URLs:")
        for result in results:
            if not result["success"]:
                print(f"  - {result['url']}: {result.get('error', 'Unknown error')}")


if __name__ == "__main__":
    main()