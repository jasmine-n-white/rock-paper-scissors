import unittest
from unittest.mock import patch, MagicMock
import random
from game import get_computer_choice, determine_winner


class TestRockPaperScissors(unittest.TestCase):
    
    def test_determine_winner_tie_scenarios(self):
        """Test all tie scenarios"""
        self.assertEqual(determine_winner('rock', 'rock'), "It's a tie!")
        self.assertEqual(determine_winner('paper', 'paper'), "It's a tie!")
        self.assertEqual(determine_winner('scissors', 'scissors'), "It's a tie!")
    
    def test_determine_winner_user_wins(self):
        """Test all scenarios where user wins"""
        # Rock beats scissors
        self.assertEqual(determine_winner('rock', 'scissors'), "You win!")
        # Paper beats rock
        self.assertEqual(determine_winner('paper', 'rock'), "You win!")
        # Scissors beats paper
        self.assertEqual(determine_winner('scissors', 'paper'), "You win!")
    
    def test_determine_winner_computer_wins(self):
        """Test all scenarios where computer wins"""
        # Scissors beats rock (computer wins)
        self.assertEqual(determine_winner('rock', 'paper'), "Computer wins!")
        # Rock beats scissors (computer wins)
        self.assertEqual(determine_winner('scissors', 'rock'), "Computer wins!")
        # Paper beats scissors (computer wins)
        self.assertEqual(determine_winner('paper', 'scissors'), "Computer wins!")
    
    def test_get_computer_choice_returns_valid_choice(self):
        """Test that computer choice is always valid"""
        valid_choices = ['rock', 'paper', 'scissors']
        
        # Test multiple times to ensure randomness works correctly
        for _ in range(100):
            choice = get_computer_choice()
            self.assertIn(choice, valid_choices)
    
    @patch('random.choice')
    def test_get_computer_choice_uses_random(self, mock_random_choice):
        """Test that get_computer_choice uses random.choice correctly"""
        mock_random_choice.return_value = 'rock'
        
        result = get_computer_choice()
        
        # Verify random.choice was called with correct choices
        mock_random_choice.assert_called_once_with(['rock', 'paper', 'scissors'])
        self.assertEqual(result, 'rock')
    
    @patch('builtins.input')
    def test_get_user_choice_valid_input(self, mock_input):
        """Test get_user_choice with valid inputs"""
        from game import get_user_choice
        
        # Test each valid choice
        valid_choices = ['rock', 'paper', 'scissors']
        for choice in valid_choices:
            mock_input.return_value = choice
            result = get_user_choice()
            self.assertEqual(result, choice)
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_get_user_choice_invalid_then_valid_input(self, mock_print, mock_input):
        """Test get_user_choice with invalid input followed by valid input"""
        from game import get_user_choice
        
        # First input is invalid, second is valid
        mock_input.side_effect = ['invalid', 'rock']
        
        result = get_user_choice()
        
        # Should return the valid choice
        self.assertEqual(result, 'rock')
        # Should print error message for invalid input
        mock_print.assert_called_with("Invalid choice. Please try again.")
    
    @patch('builtins.input')
    @patch('builtins.print')
    def test_get_user_choice_case_insensitive(self, mock_print, mock_input):
        """Test that get_user_choice handles different cases correctly"""
        from game import get_user_choice
        
        test_cases = ['ROCK', 'Paper', 'ScIsSoRs']
        expected_results = ['rock', 'paper', 'scissors']
        
        for test_input, expected in zip(test_cases, expected_results):
            mock_input.return_value = test_input
            result = get_user_choice()
            self.assertEqual(result, expected)


class TestGameIntegration(unittest.TestCase):
    """Integration tests for the complete game logic"""
    
    def test_all_possible_game_outcomes(self):
        """Test that all possible game combinations work correctly"""
        choices = ['rock', 'paper', 'scissors']
        
        # Test all 9 possible combinations
        expected_results = {
            ('rock', 'rock'): "It's a tie!",
            ('rock', 'paper'): "Computer wins!",
            ('rock', 'scissors'): "You win!",
            ('paper', 'rock'): "You win!",
            ('paper', 'paper'): "It's a tie!",
            ('paper', 'scissors'): "Computer wins!",
            ('scissors', 'rock'): "Computer wins!",
            ('scissors', 'paper'): "You win!",
            ('scissors', 'scissors'): "It's a tie!",
        }
        
        for (user_choice, computer_choice), expected_result in expected_results.items():
            with self.subTest(user=user_choice, computer=computer_choice):
                result = determine_winner(user_choice, computer_choice)
                self.assertEqual(result, expected_result)


if __name__ == '__main__':
    # Run the tests
    unittest.main(verbosity=2)
