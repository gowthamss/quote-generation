#!/usr/bin/env python3
"""
Quote Notification Generator

Generates random quotes from the Quotable API and displays them as Windows toast notifications.

Run with:
    python quote_notifier.py

Requirements:
    pip install requests
"""

import requests
import tkinter as tk
from tkinter import font
import threading


def get_random_quote():
    """
    Fetch a random quote from ZenQuotes API.

    Returns:
        tuple: (quote_content, author) or (None, None) if API call fails
    """
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=5)
        response.raise_for_status()
        data = response.json()[0]
        return data.get("q"), data.get("a").replace(", type.fit", "")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching quote: {e}")
        return None, None


def send_notification(title, message, duration=60):
    """
    Send a Windows notification popup window.

    Args:
        title (str): Notification title
        message (str): Notification message
        duration (int): How long to display in seconds (default: 60)

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        def show_notification():
            try:
                # Create window
                root = tk.Tk()
                root.attributes('-topmost', True)
                root.attributes('-alpha', 0.95)
                root.geometry("500x200")

                # Position bottom-right
                screen_width = root.winfo_screenwidth()
                screen_height = root.winfo_screenheight()
                x = screen_width - 520
                y = screen_height - 250
                root.geometry(f"+{x}+{y}")

                # Configure window
                root.config(bg="#1e1e1e")
                root.title("Quote Notifier")

                # Title label
                title_font = font.Font(family="Segoe UI", size=12, weight="bold")
                title_label = tk.Label(
                    root,
                    text=title,
                    font=title_font,
                    bg="#1e1e1e",
                    fg="#4fc3f7",
                    wraplength=460,
                    justify=tk.LEFT,
                    padx=15,
                    pady=10
                )
                title_label.pack()

                # Message label
                msg_font = font.Font(family="Segoe UI", size=10)
                msg_label = tk.Label(
                    root,
                    text=message,
                    font=msg_font,
                    bg="#1e1e1e",
                    fg="#ffffff",
                    wraplength=460,
                    justify=tk.LEFT,
                    padx=15,
                    pady=10
                )
                msg_label.pack(fill=tk.BOTH, expand=True)

                # Close after duration
                root.after(duration * 1000, root.destroy)
                root.mainloop()
            except Exception as e:
                print(f"Error in notification display: {e}")
                import traceback
                traceback.print_exc()

        # Run in background thread so it doesn't block
        thread = threading.Thread(target=show_notification, daemon=False)
        thread.start()
        return True
    except Exception as e:
        print(f"Error sending notification: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main function to fetch and display a quote notification."""
    print("📬 Fetching random quote...")
    quote, author = get_random_quote()

    if not quote:
        print("✗ Failed to fetch quote")
        return

    # Format for notification
    title = f"Quote by {author}" if author else "Quote of the Moment"
    message = quote

    print(f"   Quote: {quote}")
    print(f"   Author: {author}")
    print(f"   Sending notification...")

    if send_notification(title, message, duration=15):
        print("✓ Notification sent successfully!")
    else:
        print("✗ Failed to send notification")


if __name__ == "__main__":
    main()
