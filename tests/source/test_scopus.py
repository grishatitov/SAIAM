import unittest
from datetime import date
from unittest.mock import patch

from source.scopus import Scopus


class ScopusTests(unittest.TestCase):
    @patch.object(Scopus, "get")
    def test_search(self, get):
        client = Scopus("https://example.org", "sample", date(2020, 2, 15), date(2026, 4, 9), 5)
        item = {
            "dc:title": "Energy", "dc:creator": "Smith J",
            "prism:coverDate": "2024-01-30", "prism:doi": "10.1/ABC",
        }
        outside = {**item, "prism:coverDate": "2026-04-10"}
        get.return_value.json.return_value = {"search-results": {"entry": [outside, item]}}
        paper, = client.results("solar")
        params, headers = get.call_args.args
        self.assertEqual(headers["X-ELS-APIKey"], "sample")
        self.assertEqual(params["query"], 'TITLE-ABS-KEY("solar") AND PUBYEAR > 2019 AND PUBYEAR < 2027')
        self.assertEqual(paper["authors"], "Smith J")
        self.assertEqual(paper["year"], 2024)
        self.assertEqual(paper["doi"], "10.1/abc")
