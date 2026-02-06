import unittest
from main import first_non_repeating_letter


class TestMain(unittest.TestCase):
    def test_Should_handle_simple_cases(self):
        self.assertEqual(first_non_repeating_letter('a'), 'a')
        self.assertEqual(first_non_repeating_letter('stress'), 't')
        self.assertEqual(first_non_repeating_letter('moonmen'), 'e')
        
    
    def test_Should_handle_empty_strings(self):
        self.assertEqual(first_non_repeating_letter(''), '')

     
    def test_Should_handle_string_without_unique_characters(self):
        self.assertEqual(first_non_repeating_letter('abba'), '')
        self.assertEqual(first_non_repeating_letter('aa'), '')

    
    def test_Should_handle_exotic_characters(self):
        self.assertEqual(first_non_repeating_letter('~><#~><'), '#')
        self.assertEqual(first_non_repeating_letter('hello world, eh?'), 'w')


    def test_Should_handle_letter_case_correctly(self):
        self.assertEqual(first_non_repeating_letter('sTreSS'), 'T')
        self.assertEqual(first_non_repeating_letter('Go hang a salami, I\'m a lasagna hog!'), ',')
        self.assertEqual(first_non_repeating_letter("Who is my widdle silly mopy doggy then?"), 'p')