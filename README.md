# CyberBoot 🚀

A small Python project that displays a cyber-themed ASCII title, runs an animated loading bar with a percentage counter, and displays a system initialization message when finished.

## 📌 About

CyberBoot is a simple Python script that uses the `pyfiglet` library to generate stylised ASCII text.

The program:
- Displays **CyberBoot** using the `slant` font.
- Runs an animated loading bar in the terminal.
- Updates the loading bar with a percentage counter.
- Displays a system initialization message when the loading process finishes.
- Works on both Windows and Linux.

## 🛠️ Requirements

- Python 3.x
- `pyfiglet`

## 📦 Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/TigerTigin/CyberBoot.git
   ```

2. Navigate into the project directory:

   ```bash
   cd CyberBoot
   ```

3. Install the required dependency:

   ```bash
   pip install pyfiglet
   ```

## ▶️ Usage

Run the Python script using:

```bash
python main.py
```

The program will display the CyberBoot banner, followed by an animated loading bar with a percentage counter and a final system initialization message.

## 📷 Example Output

```text
   ______      __               ____              __
  / ____/_  __/ /_  ___  _____ / __ )____  ____  / /_
 / /   / / / / __ \/ _ \/ ___// __  / __ \/ __ \/ __/
/ /___/ /_/ / /_/ /  __/ /   / /_/ / /_/ / /_/ / /_
\____/\__, /_.___/\___/_/   /_____/\____/\____/\__/
     /____/

Initializing system...

Loading: [==========] 100%

   ______                          __
  / ____/___  ____ ___  ____  ____/ /
 / /   / __ \/ __ `__ \/ __ \/ __  /
/ /___/ /_/ / / / / / / /_/ / /_/ /
\____/\____/_/ /_/ /_/\____/\__,_/

[+] SYSTEM INITIALIZED SUCCESSFULLY
```

*Note: The actual ASCII output may vary depending on the terminal and font.*

## 📚 Libraries Used

- **time** – Used to add delays between loading bar updates.
- **sys** – Used to update terminal output and display the loading animation.
- **pyfiglet** – Used to generate large ASCII-style text.

## 🎯 Purpose

This is a small beginner-friendly Python project designed to experiment with terminal output, ASCII art, loops, and basic loading animations while creating a cyber-themed system boot sequence.

## 🖥️ Compatibility

- Windows
- Linux

## 📄 License

This project is open-source. Feel free to explore, modify, and learn from the code.
