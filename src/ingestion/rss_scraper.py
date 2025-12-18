import feedparser
from datetime import datetime, UTC
from typing import List, Dict, Optional
from loguru import logger

class RSSScraper:
    def __init__(self, feeds: List[str]):
        """
        Initialize the RSS Scraper with a list of feed URLs.
        
        Args:
            feeds (List[str]): List of RSS feed URLs.
        """
        self.feeds = feeds

    def fetch_feed(self, url: str) -> Optional[List[Dict]]:
        """
        Fetch and parse a single RSS feed.
        
        Args:
            url (str): The URL of the RSS feed.
            
        Returns:
            Optional[List[Dict]]: A list of parsed entries or None if failed.
        """
        try:
            logger.info(f"Fetching feed: {url}")
            feed = feedparser.parse(url)
            
            if feed.bozo:
                logger.warning(f"Feed {url} parsing encountered issues: {feed.bozo_exception}")
                # Continue anyway as feedparser often handles malformed feeds gracefully
            
            entries = []
            for entry in feed.entries:
                parsed_entry = {
                    "title": entry.get("title", "No Title"),
                    "link": entry.get("link", ""),
                    "summary": entry.get("summary", "") or entry.get("description", ""),
                    "published": entry.get("published", "") or entry.get("updated", ""),
                    "source": feed.feed.get("title", "Unknown Source"),
                    "source_url": url,
                    "ingested_at": datetime.now(UTC).isoformat()
                }
                entries.append(parsed_entry)
            
            logger.info(f"Successfully fetched {len(entries)} entries from {url}")
            return entries
            
        except Exception as e:
            logger.error(f"Error fetching feed {url}: {e}")
            return None

    def scrap_all(self) -> List[Dict]:
        """
        Fetch all configured feeds.
        
        Returns:
            List[Dict]: Aggregated list of all feed entries.
        """
        all_entries = []
        for url in self.feeds:
            entries = self.fetch_feed(url)
            if entries:
                all_entries.extend(entries)
        return all_entries

if __name__ == "__main__":
    # Example usage
    test_feeds = [
        "https://feeds.feedburner.com/TheHackersNews",
        "https://www.bleepingcomputer.com/feed/"
    ]
    scraper = RSSScraper(test_feeds)
    results = scraper.scrap_all()
    print(f"Total articles fetched: {len(results)}")
    if results:
        print(f"Sample article: {results[0]['title']}")
