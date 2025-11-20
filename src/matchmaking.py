from logging_module import logger
from colorama import Fore, Style


class Match:
    def __init__(self, player1, player2):
        logger.title("\n⚔️  NEW ROUND STARTED ⚔️")
        self.player1 = player1
        self.player2 = player2
        self.choice1 = player1.choose()
        self.choice2 = player2.choose()
        self.winner = self._determine_winner()

    def _determine_winner(self):
        if self.choice1 == self.choice2:
            logger.highlight("\n🤝 It's a TIE!")
            return "Tie"

        win_conditions = {'rock': 'scissors', 'scissors': 'paper', 'paper': 'rock'}

        if win_conditions[self.choice1] == self.choice2:
            self.player1.wins += 1
            self.player2.losses += 1
            logger.success(f"\n🏆 Winner → {self.player1.name.upper()}!")
            return self.player1.name
        else:
            self.player2.wins += 1
            self.player1.losses += 1
            logger.success(f"\n🏆 Winner → {self.player2.name.upper()}!")
            return self.player2.name

    def __str__(self):
        return (
            f"{Fore.CYAN}{self.player1.name} chose {self.choice1.upper()}\t"
            f"{Fore.YELLOW}{self.player2.name} chose {self.choice2.upper()}\t"
            f"{Fore.GREEN}Winner: {self.winner}{Style.RESET_ALL}"
        )
