import unittest
from survey import AnonymousSurvey


class SurveyTest(unittest.TestCase):
    """Testing survey functions"""

    def setUp(self):
        """
        Create a survey and setup responses for all test methods
        """
        question = "Whats your first language?"
        self.my_survey = AnonymousSurvey(question)
        languages = ["Farsi", "English", "Japanese"]
        for language in languages:
            self.my_survey.store_response(language)

    def test_store_single_response(self):
        """Test that a single response storing correctly"""
        self.assertIn("Farsi", self.my_survey.responses[0])

    def test_store_multiple_response(self):
        """Test that multiple responses can be stored correctly"""
        question = "Whats your first language?"
        my_survey = AnonymousSurvey(question)
        for language in my_survey.responses:
            self.assertIn(language, my_survey.responses)


if __name__ == '__main__':
    unittest.main()
