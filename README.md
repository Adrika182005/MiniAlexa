# Mini Alexa (Offline Terminal Assistant)

Mini Alexa is a small, text-only assistant written in Python. It uses only the Python standard library, works offline, and keeps your name only while the program is running.

## Start the assistant

1. Install Python 3 if it is not already installed.
2. Open a terminal in the folder containing `mini_alexa.py`.
3. Run:

   ```text
   python mini_alexa.py
   ```

   On some computers, use `python3 mini_alexa.py` instead.
4. Enter your name, then type a command at the prompt.

## Try these commands

- `help` — list all commands
- `time` or `date` — show the computer's local date and time
- `calculate 12 / 3` — calculate using `+`, `-`, `*`, or `/`
- `quote`, `joke`, or `fact` — choose a random item from a built-in list
- `game` — guess a number from 1 to 20 in five tries
- `activity` — get a simple suggestion based on the current time
- `perceptron` — enter two inputs, two weights, and a bias to see a simple calculation
- `exit`, `quit`, or `bye` — end the program

The perceptron is only an educational arithmetic example. It does not train or use a real AI model. No data is saved after the program closes.
