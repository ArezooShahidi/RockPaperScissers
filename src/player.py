import random
from logging_module import logger
from colorama import Fore, Style


class Player:
    def __init__(self, name):
        self.name = name
        self.wins = 0
        self.losses = 0

    def choose(self):
        raise NotImplementedError("Subclasses must implement choose()")


class HumanPlayer(Player):
    def choose(self):
        while True:
            logger.highlight(f"{self.name}, enter one of these options:")
            choice = input(Fore.YELLOW + "(rock, paper, scissors): " + Style.RESET_ALL).lower().strip()
            if choice in ['rock', 'paper', 'scissors']:
                logger.info(f"You chose → {choice.upper()}")
                return choice
            logger.error("Invalid choice! Please try again.")


class ComputerPlayer(Player):
    def choose(self):
        choice = random.choice(['rock', 'paper', 'scissors'])
        logger.info(f"Computer randomly picked → {choice.upper()}")
        return choice
