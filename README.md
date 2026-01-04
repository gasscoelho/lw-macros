# Last War Macros

A desktop automation tool for the Last War mobile game, featuring a modern GUI built with CustomTkinter. Automate repetitive tasks like helping friends and healing soldiers using computer vision and mouse automation.

<!-- images -->
_main screen_
<img width="1025" height="752" alt="image" src="https://github.com/user-attachments/assets/768e8ae0-5ccc-49b6-bac6-b19fca4b9838" />

---

_configuration screen_
<img width="1022" height="749" alt="image" src="https://github.com/user-attachments/assets/9263ee80-31d3-455d-9973-1dc851e371fe" />

---

_activity screen_
<img width="1022" height="749" alt="image" src="https://github.com/user-attachments/assets/9c25b9b2-6f84-484a-96b1-3900ad89f505" />


## Features

- **Automated Macros**
  - **Help Friends**: Automatically clicks handshake icons to help alliance members
  - **Auto Heal Soldiers**: Multi-step automation for healing troops (Hospital → Heal → Ask Help → Get Troops)
  
- **Modern GUI**
  - Dark-themed interface built with CustomTkinter
  - Real-time activity logging and click counter
  - Master control for all macros
  - Individual macro toggles
  
- **Customizable Settings**
  - Adjustable confidence threshold (0-100%)
  - Multi-monitor support
  - Configurable click cooldown and scan intervals
  - Thread-safe concurrent macro execution

## Requirements

- Python 3.11 or higher
- Windows, macOS, or Linux
- The Last War game running on your primary or secondary monitor

## Installation

### Option 1: Using uv (Recommended)

[uv](https://github.com/astral-sh/uv) is a fast Python package installer and resolver that handles virtual environments automatically.

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh  # On Windows: use the installer from the website

# Install the project (uv handles venv creation)
uv venv --python 3.13
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .
```

### Option 2: Traditional pip

#### Linux/macOS
```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate

# Install the package with dependencies
pip install --upgrade pip
pip install -e .
```

#### Windows
```bash
# Create virtual environment
python -m venv .venv

# Set execution policy (if needed for activation)
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

# Activate virtual environment
.venv\Scripts\activate

# Install the package with dependencies
python -m pip install --upgrade pip
python -m pip install -e .
```

## Usage

### GUI Mode (Recommended)
```bash
python -m app.ui.app
```

### CLI Mode (Deprecated)
```bash
python -m app.main
```

## How It Works

1. **Image Detection**: Uses OpenCV template matching to find game UI elements
2. **Mouse Automation**: PyAutoGUI handles clicking on detected elements
3. **Multi-threading**: Each macro runs in its own thread for concurrent execution
4. **Screen Capture**: Uses mss library for fast, cross-platform screenshots

## Configuration

The app uses sensible defaults, but you can adjust:
- **Confidence Threshold**: How precisely images must match (default: 80%)
- **Monitor**: Which display to capture (0 for primary, 1 for secondary)
- **Click Cooldown**: Delay between clicks in milliseconds
- **Scan Interval**: Time between screen scans in seconds

## Building Standalone Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller app.spec
```

The executable will be created in the `dist/` directory.

## Design System

https://coolors.co/palette/1c1c1c-f5c518-e5e5e5-006a6a
