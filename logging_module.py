import time
from colorama import Fore, Style


class Logger:
    @staticmethod
    def slow_print(text, color=Fore.WHITE, delay=0.02):
        for char in text:
            print(color + char, end="", flush=True)
            time.sleep(delay)
        print(Style.RESET_ALL)

    @staticmethod
    def success(msg):
        print(Fore.GREEN + msg + Style.RESET_ALL)

    @staticmethod
    def error(msg):
        print(Fore.RED + msg + Style.RESET_ALL)

    @staticmethod
    def info(msg):
        print(Fore.CYAN + msg + Style.RESET_ALL)

    @staticmethod
    def title(msg):
        print(Fore.MAGENTA + Style.BRIGHT + msg + Style.RESET_ALL)

    @staticmethod
    def highlight(msg):
        print(Fore.YELLOW + Style.BRIGHT + msg + Style.RESET_ALL)


logger = Logger()