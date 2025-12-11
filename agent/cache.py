"""
Content caching module for storing and retrieving parsed webpage content.
"""

import os
import json
import hashlib
import time
from pathlib import Path
from typing import Optional, Dict, Any


class ContentCache:
    """Cache for storing parsed webpage content with TTL support."""

    def __init__(self, cache_dir: str = ".cache", ttl_hours: int = 24):
        """
        Initialize the cache.

        Args:
            cache_dir: Directory to store cache files
            ttl_hours: Time-to-live for cached content in hours
        """
        self.cache_dir = Path(cache_dir)
        self.ttl_seconds = ttl_hours * 3600
        self._ensure_cache_dir()

    def _ensure_cache_dir(self):
        """Create cache directory if it doesn't exist."""
        self.cache_dir.mkdir(exist_ok=True)

    def _get_cache_key(self, url: str) -> str:
        """
        Generate MD5 hash of URL for cache filename.

        Args:
            url: The URL to hash

        Returns:
            MD5 hash string
        """
        return hashlib.md5(url.encode('utf-8')).hexdigest()

    def _get_cache_path(self, url: str) -> Path:
        """Get the full path for a cached URL."""
        cache_key = self._get_cache_key(url)
        return self.cache_dir / f"{cache_key}.json"

    def _is_cache_valid(self, cache_path: Path) -> bool:
        """
        Check if cached file is still valid (not expired).

        Args:
            cache_path: Path to cache file

        Returns:
            True if cache is valid, False otherwise
        """
        if not cache_path.exists():
            return False

        file_age = time.time() - cache_path.stat().st_mtime
        return file_age < self.ttl_seconds

    def get(self, url: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve cached content for a URL.

        Args:
            url: URL to retrieve from cache

        Returns:
            Cached content dict or None if not found/invalid
        """
        cache_path = self._get_cache_path(url)

        if not self._is_cache_valid(cache_path):
            return None

        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cached_data = json.load(f)
                return cached_data.get('content')
        except (json.JSONDecodeError, IOError, KeyError) as e:
            print(f"Warning: Failed to read cache for {url}: {e}")
            # Remove corrupted cache file
            try:
                cache_path.unlink()
            except:
                pass
            return None

    def set(self, url: str, content: Dict[str, Any]) -> None:
        """
        Store content in cache for a URL.

        Args:
            url: URL to cache content for
            content: Content dict to cache
        """
        cache_path = self._get_cache_path(url)

        cache_data = {
            'url': url,
            'timestamp': time.time(),
            'content': content
        }

        try:
            with open(cache_path, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Warning: Failed to write cache for {url}: {e}")

    def clear(self) -> None:
        """Clear all cached files."""
        for cache_file in self.cache_dir.glob("*.json"):
            try:
                cache_file.unlink()
            except IOError as e:
                print(f"Warning: Failed to delete cache file {cache_file}: {e}")

    def get_cache_info(self) -> Dict[str, Any]:
        """
        Get information about the cache.

        Returns:
            Dict with cache statistics
        """
        cache_files = list(self.cache_dir.glob("*.json"))
        total_size = sum(f.stat().st_size for f in cache_files)

        valid_count = 0
        for cache_file in cache_files:
            if self._is_cache_valid(cache_file):
                valid_count += 1

        return {
            'cache_dir': str(self.cache_dir),
            'total_files': len(cache_files),
            'valid_files': valid_count,
            'expired_files': len(cache_files) - valid_count,
            'total_size_bytes': total_size,
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'ttl_hours': self.ttl_seconds / 3600
        }