from logging_module import logger
from colorama import Fore, Style

from src.player import HumanPlayer, ComputerPlayer

from src.matchmaking import Match


class RpsGame:
    def __init__(self):
        self.history = []
        self.players = {}

    def _add_player(self, player):
        if isinstance(player, HumanPlayer):
            self.players[player.name] = player

    def play_round(self, player1, player2):
        match = Match(player1, player2)
        self.history.append(match)
        print(Fore.MAGENTA + "\n" + str(match) + Style.RESET_ALL)
        return match.winner

    @staticmethod
    def show_scoreboard(player1, player2):
        logger.title("\n====== SCOREBOARD ======")
        print(
            f"{Fore.YELLOW}{player1.name}{Style.RESET_ALL} "
            f"| Wins: {Fore.GREEN}{player1.wins}{Style.RESET_ALL}  "
            f"| Losses: {Fore.RED}{player1.losses}{Style.RESET_ALL}"
        )
        print(
            f"{Fore.YELLOW}{player2.name}{Style.RESET_ALL} "
            f"| Wins: {Fore.GREEN}{player2.wins}{Style.RESET_ALL}  "
            f"| Losses: {Fore.RED}{player2.losses}{Style.RESET_ALL}"
        )
        print("=" * 28)

    def show_history(self):
        if not self.history:
            logger.error("\nNo matches played yet.")
            return

        logger.title("\n------ MATCH HISTORY ------")
        for i, match in enumerate(self.history, 1):
            print(Fore.CYAN + f"Match {i}: {match}" + Style.RESET_ALL)

    @staticmethod
    def winner_policy(player1, player2):
        return player1.wins == 3 or player2.wins == 3

    def play_pvp(self):
        logger.title("\n🎮 PLAYER vs PLAYER MODE 🎮")
        name1 = input("Enter Player 1 name: ").strip()
        name2 = input("Enter Player 2 name: ").strip()

        p1 = self.players.get(name1, HumanPlayer(name1))
        p2 = self.players.get(name2, HumanPlayer(name2))

        self._add_player(p1)
        self._add_player(p2)
        flag = True

        while flag:
            self.play_round(player1=p1, player2=p2)
            self.show_scoreboard(p1, p2)

            if self.winner_policy(p1, p2):
                logger.success("\n🏁 MATCH FINISHED! Someone reached 3 wins!")

                while True:
                    play_again = input("\nPlay another match? (y/n): ").lower().strip()
                    if play_again == 'n':
                        flag = False
                        break
                    elif play_again == 'y':
                        p1.wins = p1.losses = 0
                        p2.wins = p2.losses = 0
                        break
                    logger.error("Invalid input, try again.")

    def play_pve(self):
        logger.title("\n🤖 PLAYER vs COMPUTER MODE 🤖")
        name = input("Enter your name: ").strip()

        player = self.players.get(name, HumanPlayer(name))
        computer = ComputerPlayer("Computer")

        self._add_player(player)
        flag = True

        while flag:
            self.play_round(player, computer)
            self.show_scoreboard(player, computer)

            if self.winner_policy(player, computer):
                logger.success("\n🏁 MATCH FINISHED! Someone reached 3 wins!")

                while True:
                    play_again = input("\nPlay another match? (y/n): ").lower().strip()
                    if play_again == 'n':
                        flag = False
                        break
                    elif play_again == 'y':
                        player.wins = player.losses = 0
                        computer.wins = computer.losses = 0
                        break
                    logger.error("Invalid input, try again.")

    def run(self):
        logger.title("\n🔥 WELCOME TO ROCK – PAPER – SCISSORS 🔥")
        logger.slow_print("Policy: First to win 3 rounds takes the match.\n", Fore.CYAN)

        while True:
            logger.highlight("\nOptions:")
            print(Fore.CYAN + "1. Player vs Player")
            print("2. Player vs Computer")
            print("3. View History")
            print("4. Quit" + Style.RESET_ALL)

            choice = input(Fore.YELLOW + "Select mode (1-4): " + Style.RESET_ALL).strip()

            if choice == '1':
                self.play_pvp()
            elif choice == '2':
                self.play_pve()
            elif choice == '3':
                self.show_history()
            elif choice == '4':
                logger.success("Thanks for playing! Goodbye! 👋")
                break
            else:
                logger.error("Invalid choice. Please try again.")


# Run the game
if __name__ == "__main__":
    game = RpsGame()
    game.run()
