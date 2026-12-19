'''
A Gooey example showing use of richtext display in the console pannel.
'''

from gooey import Gooey, GooeyParser

# The console styles text with standard ANSI escape codes. Libraries such as
# colored, termcolor and rich print the same codes.
BOLD = '\033[1m'
UNDERLINE = '\033[4m'
RED = '\033[31m'
GREEN = '\033[32m'
BLUE = '\033[34m'
RESET = '\033[0m'


@Gooey(richtext_controls=True, auto_start=True)
def main():
    parser = GooeyParser(description='Just display the console')

    parser.parse_args()
    print(f"{BOLD}This is bold.{RESET}")
    print(f"{UNDERLINE}This is underlined.{RESET}")
    print(f"{GREEN}This is green.{RESET}")
    print(f"{RED}This is red.{RESET}")
    print(f"{BLUE}{BOLD}This is blue and bold.{RESET}")


if __name__ == '__main__':
    main()
