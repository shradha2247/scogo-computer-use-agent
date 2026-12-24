
import subprocess
import time
import webbrowser
from urllib.parse import quote

import pyautogui
import pygetwindow as gw


ALLOWED_APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": "chrome.exe"
}

last_opened_application = None


def is_process_running(process_name):
    result = subprocess.run(
        ["tasklist", "/FI", f"IMAGENAME eq {process_name}"],
        capture_output=True,
        text=True
    )

    return process_name.lower() in result.stdout.lower()


def find_application_window(application):
    """Find a visible application window."""

    titles = {
        "notepad": ["Notepad"],
        "calculator": ["Calculator"],
        "chrome": ["Chrome"]
    }

    for title in titles.get(application, []):
        windows = gw.getWindowsWithTitle(title)

        for window in windows:
            if window.width > 0 and window.height > 0:
                return window

    return None


def focus_application(application):
    """Bring the requested application to the foreground."""

    window = find_application_window(application)

    if window is None:
        print(f"Could not find the {application} window.")
        return False

    try:
        if window.isMinimized:
            window.restore()

        window.activate()

        time.sleep(1)

        active_window = gw.getActiveWindow()

        if active_window is None:
            print("Could not confirm the active window.")
            return False

        if application.lower() not in active_window.title.lower():
            print("Application did not receive foreground focus.")
            return False

        print(f"{application.capitalize()} is now in the foreground.")
        return True

    except Exception as error:
        print(f"Window focus error: {error}")
        return False


def execute_ai_action(data):
    """Execute one validated AI-generated action."""

    global last_opened_application

    action = data.get("action")

    # OPEN APPLICATION
    if action == "open_app":

        application = data.get("application")

        if application not in ALLOWED_APPS:
            print("Application is not allowed.")
            return False

            print(f"\nScogo AI wants to open {application}.")
            approval = input("Allow? (y/n): ").strip().lower()

            if approval != "y":
                print("Action cancelled.")
                return False

        if not is_process_running(ALLOWED_APPS[application]):
            subprocess.Popen(ALLOWED_APPS[application])

        print(f"Launch requested. Verifying {application}...")

        for _ in range(10):
            time.sleep(0.5)

            if is_process_running(ALLOWED_APPS[application]):
                window = find_application_window(application)

                if window is not None:
                    last_opened_application = application
                    print(f"Verification successful: {application} is running.")
                    return True

        print(f"Could not verify {application}.")
        return False

    # OPEN AND SEARCH
    elif action == "open_and_search":

        search_query = data.get("search_query")

        if not search_query:
            print("No search query provided.")
            return False

        print(f"\nScogo AI wants to search: {search_query}")
        approval = input("Allow? (y/n): ").strip().lower()

        if approval != "y":
            print("Search cancelled.")
            return False

        url = "https://www.google.com/search?q=" + quote(search_query)

        webbrowser.open(url)

        print("Search opened in the default browser.")
        return True

    # TYPE TEXT
    elif action == "type_text":

        text_to_type = data.get("text_to_type")

        if not text_to_type:
            print("No text provided.")
            return False

        if last_opened_application != "notepad":
            print("No verified Notepad target is available.")
            print("Please open Notepad first.")
            return False

        print(f"\nScogo AI wants to type: {text_to_type}")
        approval = input("Allow? (y/n): ").strip().lower()

        if approval != "y":
            print("Typing cancelled.")
            return False

        print("Bringing Notepad to the foreground...")

        if not focus_application("notepad"):
            print("Could not focus Notepad. Typing cancelled.")
            return False

        # Click inside the Notepad editing area.
        window = find_application_window("notepad")

        if window is None:
            print("Notepad window disappeared.")
            return False

        x = window.left + min(150, window.width // 2)
        y = window.top + min(150, window.height // 2)

        pyautogui.click(x, y)
        time.sleep(0.3)

        pyautogui.write(
            text_to_type,
            interval=0.02
        )

        print("Text sent to Notepad.")
        return True

    # READ SCREEN
    elif action == "read_screen":

        from screen_reader import read_screen

        read_screen()
        return True

    # ANSWER
    elif action == "answer":

        response = data.get("response")

        if response:
            print(f"\nScogo AI: {response}")
            return True

        print("No answer was provided.")
        return False

    # UNKNOWN
    elif action == "unknown":

        print("Scogo AI could not understand that instruction.")
        return False

    print("Unsupported action.")
    return False
