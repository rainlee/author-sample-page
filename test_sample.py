import unittest
from pathlib import Path
from check_sample import preflight

sample = Path(__file__).with_name('index.html').read_text(encoding='utf-8')
edited = (sample.replace('Sea Room','Late Tide').replace('Nell Ash','Kai Bright')
          .replace('Every room in the hotel','Each cabin').replace('Sunday letter','weekly digest')
          .replace('example.org','signup.invalid'))


class Checks(unittest.TestCase):
    def test_starter(self):
        self.assertEqual(len(preflight(sample)),5)

    def test_edited(self):
        self.assertEqual(preflight(edited),[])

    def test_links(self):
        for host in ('user@site.invalid', 'news.example.org', '[', 'site.invalid:wrong'):
            self.assertTrue(preflight(edited.replace('signup.invalid', host)))
        self.assertTrue(preflight(edited.replace('https:', 'http:')))
        self.assertTrue(preflight(edited+'<a href="/">Extra</a>'))

    def test_structure(self):
        for change in (edited.replace('viewport','broken'), edited+'<script></script>',
                       edited.replace('Late Tide','Changed',1), edited.replace('<article','<aside')):
            self.assertTrue(preflight(change))
