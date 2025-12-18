import pytest
from src.ingestion.rss_scraper import RSSScraper

def test_rss_scraper_initialization():
    feeds = ["http://example.com/rss"]
    scraper = RSSScraper(feeds)
    assert scraper.feeds == feeds

def test_rss_scraper_fetch_mock(mocker):
    # Mock feedparser.parse
    mock_feed = mocker.Mock()
    mock_feed.bozo = False
    mock_feed.entries = [
        {
            "title": "Test Article",
            "link": "http://example.com/article",
            "summary": "This is a test summary.",
            "published": "Mon, 18 Dec 2025 12:00:00 GMT"
        }
    ]
    # Set up the feed title correctly for the .get() call
    mock_feed.feed.get.side_effect = lambda key, default: "Test Source" if key == "title" else default
    
    mocker.patch("feedparser.parse", return_value=mock_feed)
    
    scraper = RSSScraper(["http://example.com/rss"])
    results = scraper.scrap_all()
    
    assert len(results) == 1
    assert results[0]["title"] == "Test Article"
    assert results[0]["source"] == "Test Source"
