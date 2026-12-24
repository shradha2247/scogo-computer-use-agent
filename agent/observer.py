
import mss
import cv2
import numpy as np
import time
import threading


# Shared screen data
latest_frame = None
frame_lock = threading.Lock()

observer_running = False
observer_thread = None


def capture_screenshot():
    """Capture and save one screenshot."""
    with mss.MSS() as screen:
        monitor = screen.monitors[1]
        screenshot = np.array(screen.grab(monitor))

        screenshot = cv2.cvtColor(
            screenshot,
            cv2.COLOR_BGRA2BGR
        )

        filename = "current_screen.png"
        cv2.imwrite(filename, screenshot)

        print(f"Screenshot saved: {filename}")
        return filename


def get_latest_frame():
    """Return the most recently captured screen frame."""
    with frame_lock:
        if latest_frame is None:
            return None

        return latest_frame.copy()


def observe_screen(interval=0.5, threshold=2.0):
    """Continuously capture the screen and detect visual changes."""

    global latest_frame, observer_running

    print("Screen observer started.")

    previous_gray = None

    with mss.MSS() as screen:
        monitor = screen.monitors[1]

        while observer_running:
            screenshot = np.array(screen.grab(monitor))

            frame = cv2.cvtColor(
                screenshot,
                cv2.COLOR_BGRA2BGR
            )

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            if previous_gray is not None:
                difference = cv2.absdiff(
                    previous_gray,
                    gray
                )

                change_score = np.mean(difference)

                if change_score > threshold:
                    print(
                        f"Screen change detected: {change_score:.2f}"
                    )

            with frame_lock:
                latest_frame = frame.copy()

            previous_gray = gray
            time.sleep(interval)

    print("Screen observer stopped.")


def start_observer():
    """Start screen monitoring in the background."""

    global observer_running, observer_thread

    if observer_running:
        print("Observer is already running.")
        return

    observer_running = True

    observer_thread = threading.Thread(
        target=observe_screen,
        daemon=True
    )

    observer_thread.start()


def stop_observer():
    """Stop background screen monitoring."""

    global observer_running, observer_thread

    observer_running = False

    if observer_thread is not None:
        observer_thread.join(timeout=2)

    print("Observer stop requested.")


if __name__ == "__main__":
    start_observer()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        stop_observer()
