
import cv2
import pytesseract
import mss
import numpy as np

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def capture_screen():
    with mss.MSS() as screen:
        monitor = screen.monitors[1]
        screenshot = np.array(screen.grab(monitor))

        return cv2.cvtColor(
            screenshot,
            cv2.COLOR_BGRA2BGR
        )


def read_screen():
    image = capture_screen()

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Enlarge image to improve text recognition
    enlarged = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    # Improve contrast using thresholding
    processed = cv2.threshold(
        enlarged,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    # Extract text
    config = "--oem 3 --psm 11"

    text = pytesseract.image_to_string(
        processed,
        lang="eng",
        config=config
    )

    print("\n========== SCREEN CONTENT ==========")
    print(text)
    print("====================================")

    return text


if __name__ == "__main__":
    read_screen()
