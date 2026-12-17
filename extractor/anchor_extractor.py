# anchor_extractor.py
# Author: William Richmond
# Date: 2024-12-11
# Class: CYBR-260-45
# Assignment: Anchor Tag Extractor - Anchor Extractor Module
# Description: Handles extraction of anchor tags from web documents.
# Revised on: 2024-12-11

from html.parser import HTMLParser
from urllib.parse import urlsplit
import requests


class _AnchorParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.tags.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


class AnchorExtractor:
    """Fetch static HTML and extract opening anchor tags without opening a GUI."""

    @staticmethod
    def fetch_root_document(url):
        parsed = urlsplit(url)
        if parsed.scheme not in ('http', 'https') or not parsed.hostname:
            raise ValueError('Enter a complete http:// or https:// URL.')
        with requests.get(url, timeout=(5, 15)) as response:
            response.raise_for_status()
            return response.text.splitlines()

    @staticmethod
    def extract_anchor_lines(lines):
        # Preserve the public method name, but parse HTML instead of matching '<a '.
        parser = _AnchorParser()
        parser.feed('\n'.join(lines))
        parser.close()
        return parser.tags
