# CyberBoot 🚀

A small Python project that displays an ASCII-style title, runs a simple animated loading bar, and displays a completion message when finished.

## 📌 About

CyberBoot is a simple Python script that uses the `pyfiglet` library to generate stylised ASCII text.

The program:
- Displays **CyberBoot** using the `slant` font.
- Runs an animated loading bar in the terminal.
- Updates the loading bar every second.
- Displays **Complete** when the loading process finishes.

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

The program will display the CyberBoot banner, followed by a loading animation and a completion message.

## 📷 Example Output

```text
   _____      _               ____              _   
  / ____|    | |             |  _ \            | |  
 | |    _   _| |__   ___ _ __| |_) | ___   ___ | |_ 
 | |   | | | | '_ \ / _ \ '__|  _ < / _ \ / _ \| __|
 | |___| |_| | |_) |  __/ |  | |_) | (_) | (_) | |_ 
  \_____\__, |_.__/ \___|_|  |____/ \___/ \___/ \__|
         __/ |                                      
        |___/                                       
Loading: [----------]
Loading: [=---------]
Loading: [==--------]
Loading: [===-------]
...
Complete
```

*Note: The actual ASCII output may vary depending on the terminal and font.*

## 📚 Libraries Used

- **time** – Used to add delays between loading bar updates.
- **pyfiglet** – Used to generate large ASCII-style text.

## 🎯 Purpose

This is a small beginner-friendly Python project designed to experiment with terminal output, ASCII art, loops, and basic loading animations.

## 📄 License

This project is open-source. Feel free to explore, modify, and learn from the code.
