"""
Content fetcher module with caching support.
"""

import aiohttp
import re
from readability import parse
from typing import Optional, Dict, Any, AsyncGenerator
from urllib.parse import urlparse
from cache import ContentCache


class WebContentFetcher:
    """Fetches and parses web content with caching support."""

    def __init__(self, cache_dir: str = ".cache", cache_ttl_hours: int = 24):
        """
        Initialize the fetcher with cache.

        Args:
            cache_dir: Directory for cache storage
            cache_ttl_hours: Cache time-to-live in hours
        """
        self.cache = ContentCache(cache_dir, cache_ttl_hours)

    def validate_url(self, url: str) -> bool:
        """
        Basic URL validation.

        Args:
            url: URL to validate

        Returns:
            True if valid, False otherwise
        """
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except:
            return False

    def parse_content(self, html_content: str, base_uri: str) -> Dict[str, Any]:
        """
        Parse HTML content and extract readable text.

        Args:
            html_content: Raw HTML content
            base_uri: Base URI for resolving relative links

        Returns:
            Dict with parsed content information
        """
        # Extract readable content using readability
        readable_article = parse(html_content, base_uri=base_uri)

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

        return {
            "title": readable_article.title,
            "content": content,
            "content_length": len(content or ""),
            "excerpt": readable_article.excerpt,
            "byline": readable_article.byline
        }

    async def fetch_from_web(self, session: aiohttp.ClientSession, url: str, timeout: int = 30) -> Optional[Dict[str, Any]]:
        """
        Fetch and parse content from the web.

        Args:
            session: aiohttp ClientSession
            url: URL to fetch
            timeout: Request timeout in seconds

        Returns:
            Parsed content dict or None if failed
        """
        try:
            # Add headers to mimic a browser
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }

            # Fetch the webpage
            async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=timeout)) as response:
                response.raise_for_status()
                html_content = await response.text()

                # Parse the content
                parsed_content = self.parse_content(html_content, url)

                return {
                    "url": url,
                    "status": "success",
                    "fetched_at": None,  # Will be set by caller
                    **parsed_content
                }

        except aiohttp.ClientError as e:
            return {
                "url": url,
                "status": "error",
                "error": str(e),
                "fetched_at": None
            }
        except Exception as e:
            return {
                "url": url,
                "status": "error",
                "error": str(e),
                "fetched_at": None
            }

    async def get_content(self, session: aiohttp.ClientSession, url: str, timeout: int = 30,
                         force_refresh: bool = False) -> Dict[str, Any]:
        """
        Get content for a URL, using cache if available.

        Args:
            session: aiohttp ClientSession
            url: URL to fetch
            timeout: Request timeout in seconds
            force_refresh: If True, skip cache and always fetch from web

        Returns:
            Content dict with source information
        """
        import time

        # Check cache first (unless force refresh)
        if not force_refresh:
            cached_content = self.cache.get(url)
            if cached_content:
                return {
                    **cached_content,
                    "source": "cache",
                    "url": url
                }

        # Fetch from web
        print(f"  Fetching from web: {url}")
        content = await self.fetch_from_web(session, url, timeout)

        if content and content.get("status") == "success":
            # Set fetch timestamp
            content["fetched_at"] = time.time()
            content["source"] = "web"

            # Store in cache
            self.cache.set(url, content)

            return content
        elif content:
            content["source"] = "web_error"
            return content
        else:
            return {
                "url": url,
                "status": "error",
                "error": "Unknown error",
                "source": "unknown",
                "fetched_at": None
            }

    def clear_cache(self) -> None:
        """Clear the content cache."""
        self.cache.clear()
        print("Cache cleared successfully")

    def get_cache_info(self) -> Dict[str, Any]:
        """Get cache information."""
        return self.cache.get_cache_info()