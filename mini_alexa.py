"""Mini Alexa: a small, offline, text-only Python assistant.

This is a beginner-friendly rule-based program. Its perceptron is a teaching
example that performs arithmetic; it does not learn or call an AI model.
"""

from datetime import datetime
import random
import re


QUOTES = [
    "Small steps every day add up to big changes.",
    "You do not have to be perfect to make progress.",
    "Every expert was once a beginner.",
    "Keep going; your effort matters.",
]

JOKES = [
    "Why did the computer get cold? It left its Windows open!",
    "Why was the math book sad? It had too many problems.",
    "What do you call a sleeping bull? A bulldozer!",
]

FACTS = [
    "A day on Venus is longer than its year.",
    "Honey can remain edible for a very long time when stored well.",
    "Octopuses have three hearts.",
]

HELP_TEXT = """Here are some things you can ask me to do:
  help                         Show this list
  time or date                 Tell you the current local date and time
  calculate 12 / 3             Do +, -, *, or / calculations
  quote                        Share a motivational quote
  joke                         Tell a joke
  fact                         Share a fact
  game                         Play the number guessing game
  activity                     Suggest an activity for this time of day
  perceptron                   Try a tiny perceptron calculation
  exit, quit, or bye           End the session
"""


def show_time() -> None:
    """Display the computer's current local date and time."""
    now = datetime.now()
    time_text = now.strftime("%I:%M %p").lstrip("0")
    date_text = now.strftime("%A, %B") + f" {now.day}, {now.year}"
    print(f"It is {time_text} on {date_text}.")


def calculate(command: str) -> None:
    """Safely calculate two numbers and one supported arithmetic operation."""
    expression = re.sub(r"^(calculate|what is|compute)\s+", "", command.strip(), flags=re.I)
    match = re.fullmatch(r"\s*(-?\d+(?:\.\d+)?)\s*([+*/-])\s*(-?\d+(?:\.\d+)?)\s*\??\s*", expression)
    if not match:
        print("Please use two numbers and +, -, *, or /. Example: calculate 12 / 3")
        return

    left, operator, right = match.groups()
    first, second = float(left), float(right)
    if operator == "+":
        answer = first + second
    elif operator == "-":
        answer = first - second
    elif operator == "*":
        answer = first * second
    else:
        if second == 0:
            print("I can't divide by zero. Try a different second number.")
            return
        answer = first / second

    # Display whole-number answers without an unnecessary decimal part.
    if answer.is_integer():
        answer = int(answer)
    print(f"The answer is {answer}.")


def play_guessing_game() -> None:
    """Let the user guess a random number, with a fixed number of tries."""
    secret_number = random.randint(1, 20)
    attempts = 5
    print(f"I'm thinking of a number from 1 to 20. You have {attempts} tries!")
    for attempt in range(1, attempts + 1):
        guess_text = input(f"Try {attempt}/{attempts}: ").strip()
        try:
            guess = int(guess_text)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess == secret_number:
            print("You got it! Nice guessing!")
            return
        if guess < secret_number:
            print("A little higher!")
        else:
            print("A little lower!")

    print(f"Nice try! The number was {secret_number}.")


def recommend_activity() -> None:
    """Suggest an activity using the current hour and simple rules."""
    hour = datetime.now().hour
    if 5 <= hour < 12:
        activity = "Good morning! You could plan your day or take a short walk."
    elif 12 <= hour < 17:
        activity = "It's afternoon. You could take a stretch break or enjoy a snack."
    elif 17 <= hour < 21:
        activity = "It's evening. You could relax with a hobby or connect with a friend."
    else:
        activity = "It's late. You could wind down with a book and get ready for rest."
    print(activity)


def read_number(prompt: str) -> float:
    """Read a numeric value, repeating the prompt until it is valid."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("Please enter a number, such as 2 or 0.5.")


def show_perceptron_demo() -> None:
    """Calculate a tiny, hand-set perceptron example for teaching."""
    print("A perceptron is a simple teaching model: it multiplies each input")
    print("by a weight, adds a bias, then applies a threshold. It does not learn.")
    inputs = [read_number("Input 1 (0 or 1 is common): "),
              read_number("Input 2 (0 or 1 is common): ")]
    weights = [read_number("Weight 1: "), read_number("Weight 2: ")]
    bias = read_number("Bias: ")

    # The weighted sum is the input evidence; the threshold turns it into 0/1.
    weighted_sum = inputs[0] * weights[0] + inputs[1] * weights[1] + bias
    output = 1 if weighted_sum >= 0 else 0
    print(f"Weighted sum = ({inputs[0]} × {weights[0]}) + "
          f"({inputs[1]} × {weights[1]}) + {bias} = {weighted_sum:g}")
    print(f"Output = {output} (1 when the sum is at least 0, otherwise 0).")


def handle_command(command: str, name: str) -> bool:
    """Handle one command. Return False when the assistant should exit."""
    text = command.strip().lower()
    if text in {"exit", "quit", "bye", "goodbye"}:
        print(f"Goodbye, {name}! Have a lovely day.")
        return False
    if text in {"help", "commands", "what can you do"}:
        print(HELP_TEXT)
    elif text in {"time", "date", "what time is it", "what is the date", "what's the date"}:
        show_time()
    elif text.startswith(("calculate ", "what is ", "compute ")):
        calculate(command)
    elif text in {"quote", "motivation", "motivational quote"}:
        print(random.choice(QUOTES))
    elif text in {"joke", "tell me a joke"}:
        print(random.choice(JOKES))
    elif text in {"fact", "tell me a fact"}:
        print(random.choice(FACTS))
    elif text in {"game", "guessing game", "play a game"}:
        play_guessing_game()
    elif text in {"activity", "recommend an activity", "what should i do"}:
        recommend_activity()
    elif text in {"perceptron", "perceptron demo", "show perceptron"}:
        show_perceptron_demo()
    elif not text:
        print("Type a command, or type 'help' to see what I can do.")
    else:
        print(f"I'm not sure how to help with that, {name}. Type 'help' to see my commands.")
    return True


def main() -> None:
    """Welcome the user, remember their name, and run the command loop."""
    print("Hello! I'm Mini Alexa, your offline terminal assistant.")
    name = input("What should I call you? ").strip()
    if not name:
        name = "friend"
    print(f"Nice to meet you, {name}! Type 'help' to get started.")

    while True:
        try:
            command = input(f"{name}> ")
        except (EOFError, KeyboardInterrupt):
            print(f"\nGoodbye, {name}! Have a lovely day.")
            break
        if not handle_command(command, name):
            break


if __name__ == "__main__":
    main()
