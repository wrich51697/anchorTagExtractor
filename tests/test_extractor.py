# Author: William Richmond
# Description: Offline regression checks for HTML extraction and SQLite persistence.
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
import requests
import sqlite3
from extractor.anchor_extractor import AnchorExtractor
from extractor.database_manager import DatabaseManager


class ExtractionTests(unittest.TestCase):
    def test_mixed_case_and_multiple_anchors(self):
        self.assertEqual(AnchorExtractor.extract_anchor_lines(['<A HREF="x">x</A><a>y</a>']),
                         ['<A HREF="x">', '<a>'])

    def test_multiline_anchor(self):
        self.assertEqual(AnchorExtractor.extract_anchor_lines(['<a', ' href="x">x</a>']), ['<a\n href="x">'])

    def test_ignores_comments_script_text_and_other_elements(self):
        self.assertEqual(AnchorExtractor.extract_anchor_lines([
            '<!-- <a href="x"> -->', '<script><a href="y"></script>', '<abbr>x</abbr>']), [])

    def test_empty_html(self):
        self.assertEqual(AnchorExtractor.extract_anchor_lines([]), [])

    @patch('extractor.anchor_extractor.requests.get')
    def test_http_fetch_uses_timeouts(self, get):
        response = Mock(text='<a href="x">')
        get.return_value.__enter__.return_value = response
        self.assertEqual(AnchorExtractor.fetch_root_document('https://example.com'), ['<a href="x">'])
        get.assert_called_once_with('https://example.com', timeout=(5, 15))
        response.raise_for_status.assert_called_once()

    @patch('extractor.anchor_extractor.requests.get', side_effect=requests.Timeout)
    def test_fetch_error_is_not_silent_success(self, get):
        with self.assertRaises(requests.Timeout):
            AnchorExtractor.fetch_root_document('https://example.com')

    @patch('extractor.anchor_extractor.requests.get')
    def test_rejects_non_web_urls_before_network_access(self, get):
        for url in ('file:///etc/passwd', 'example.com', 'https://'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                AnchorExtractor.fetch_root_document(url)
        get.assert_not_called()


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'tags.db'
        self.manager = DatabaseManager(self.path)
        self.addCleanup(self.manager.close)

    def test_existing_empty_database_receives_schema(self):
        self.path.touch()
        self.manager.initialize_database()
        self.manager.insert_lines(['<a href="x">'])
        self.assertEqual(self.manager.conn.execute('SELECT line FROM storage').fetchall(), [('<a href="x">',)])

    def test_repeated_initialization_and_parameterized_storage(self):
        tag = "<a href=\"x'); DROP TABLE storage; --\">"
        self.manager.initialize_database()
        connection = self.manager.conn
        self.manager.insert_into_database(tag)
        self.manager.initialize_database()
        self.assertIs(self.manager.conn, connection)
        row = self.manager.conn.execute('SELECT curtime, line FROM storage').fetchone()
        self.assertEqual(row[1], tag)
        self.assertTrue(row[0].endswith('+00:00'))

    def test_connection_can_close_and_reopen(self):
        self.manager.insert_lines(['first', 'second'])
        self.manager.close()
        self.manager.initialize_database()
        self.assertEqual(self.manager.conn.execute('SELECT COUNT(*) FROM storage').fetchone()[0], 2)
