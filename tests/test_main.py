import unittest
from main import QUIZZES

class QuizTests(unittest.TestCase):
    def test_answer_indexes(self):
        for questions in QUIZZES.values():
            for question, options, answer, explanation in questions:
                self.assertIn(answer, range(len(options)))
                self.assertTrue(explanation)

if __name__ == "__main__":
    unittest.main()
