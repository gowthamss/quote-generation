# Quote Notification Generator

A simple Python script that fetches random quotes from the [Quotable API](https://quotable.io/) and displays them as Windows toast notifications (like Windows Update popups).

## Features

- ✨ Fetches random quotes from Quotable API (thousands of quotes available)
- 🔔 Displays quotes as Windows toast notifications
- 📍 Notification appears bottom-right of screen for ~8 seconds
- 🐧 Works from WSL (Windows Subsystem for Linux) on Windows

## Prerequisites

- **Windows** (with WSL for Linux users)
- **Python 3.6+**
- **pip** (Python package manager)

## Installation

1. Clone or download this repository:
   ```bash
   cd quote-generation
   ```

2. Create a Python virtual environment:

   **On Linux/WSL:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   **On Windows (Command Prompt):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **On Windows (PowerShell):**
   ```bash
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   > **Note:** Creating a virtual environment isolates project dependencies and is especially useful in managed environments where you may not have permissions to install packages globally.

## Usage

Run the script from your WSL terminal:
```bash
python quote_notifier.py
```

You should see:
1. Console output showing the fetched quote
2. A toast notification popup in the bottom-right corner of your Windows screen

## Example Output

```
📬 Fetching random quote...
   Quote: The only way to do great work is to love what you do.
   Author: Steve Jobs
   Sending notification...
✓ Notification sent successfully!
```

## Running on a Schedule (Optional)

### From WSL (Linux):
Use `crontab` to run every hour:
```bash
crontab -e
# Add this line:
0 * * * * cd /path/to/quote-generation && python quote_notifier.py
```

### From Windows:
Use Task Scheduler:
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., hourly)
4. Set action: `C:\path\to\python.exe C:\path\to\quote_notifier.py`

## How It Works

1. Script makes HTTP request to `https://zenquotes.io/api/random`
2. Parses the JSON response to extract quote and author
3. Creates a custom notification window positioned at bottom-right of screen
4. Notification displays for exactly 60 seconds before automatically closing

## Dependencies

- **requests**: For making HTTP requests to the Quotable API
- **tkinter**: Built-in Python GUI library for displaying notifications (no separate installation needed)

## API Source

Quotes are sourced from [ZenQuotes](https://zenquotes.io/), which provides a free API with thousands of quotes.

## License

MIT
