import os
import praw
from telethon import TelegramClient, events
from loguru import logger
from typing import List, Dict, Optional
import asyncio

class SocialScraper:
    def __init__(self):
        """
        Initialize Social Media Scrapers (Reddit & Telegram).
        Requires environment variables to be set.
        """
        # Reddit Setup
        self.reddit = None
        if os.getenv("REDDIT_CLIENT_ID") and os.getenv("REDDIT_CLIENT_SECRET"):
            try:
                self.reddit = praw.Reddit(
                    client_id=os.getenv("REDDIT_CLIENT_ID"),
                    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
                    user_agent=os.getenv("REDDIT_USER_AGENT", "AutoCTI_Agent/1.0")
                )
                logger.info("Reddit client initialized.")
            except Exception as e:
                logger.error(f"Failed to initialize Reddit client: {e}")

        # Telegram Setup
        self.telegram_client = None
        self.api_id = os.getenv("TELEGRAM_API_ID")
        self.api_hash = os.getenv("TELEGRAM_API_HASH")
        if self.api_id and self.api_hash:
            self.telegram_client = TelegramClient('anon', int(self.api_id), self.api_hash)
            logger.info("Telegram client configured (connection requires async loop).")

    def scrape_reddit(self, subreddits: List[str], limit: int = 10) -> List[Dict]:
        """
        Scrape latest posts from specified subreddits.
        """
        if not self.reddit:
            logger.warning("Reddit client not initialized. Skipping.")
            return []

        results = []
        try:
            for sub_name in subreddits:
                subreddit = self.reddit.subreddit(sub_name)
                for submission in subreddit.new(limit=limit):
                    results.append({
                        "source": "Reddit",
                        "subreddit": sub_name,
                        "title": submission.title,
                        "text": submission.selftext,
                        "url": submission.url,
                        "created_utc": submission.created_utc,
                        "score": submission.score
                    })
            logger.info(f"Scraped {len(results)} Reddit posts.")
            return results
        except Exception as e:
            logger.error(f"Error scraping Reddit: {e}")
            return results

    async def scrape_telegram(self, channels: List[str], limit: int = 10) -> List[Dict]:
        """
        Scrape messages from Telegram channels.
        NOTE: This requires an active session.
        """
        if not self.telegram_client:
            logger.warning("Telegram client not initialized. Skipping.")
            return []

        results = []
        try:
            await self.telegram_client.start()
            for channel in channels:
                async for message in self.telegram_client.iter_messages(channel, limit=limit):
                    if message.text:
                        results.append({
                            "source": "Telegram",
                            "channel": channel,
                            "text": message.text,
                            "date": message.date.isoformat(),
                            "sender_id": message.sender_id
                        })
            logger.info(f"Scraped {len(results)} Telegram messages.")
            return results
        except Exception as e:
            logger.error(f"Error scraping Telegram: {e}")
            return results
        finally:
            await self.telegram_client.disconnect()

if __name__ == "__main__":
    # Example usage
    scraper = SocialScraper()
    
    # Reddit
    reddit_posts = scraper.scrape_reddit(["netsec", "cybersecurity"])
    for post in reddit_posts:
        print(f"[Reddit] {post['title']}")

    # Telegram (Async)
    # asyncio.run(scraper.scrape_telegram(["some_security_channel"]))
