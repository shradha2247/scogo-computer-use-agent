
from listener import listen_and_transcribe
from brain import understand_instruction
from executor import execute_ai_action
from screen_reader import read_screen
from observer import start_observer, stop_observer, get_latest_frame

import cv2
import pytesseract
import time


def get_screen_context():
    frame = get_latest_frame()

    if frame is None:
        print("No observed frame available. Capturing screen directly.")
        return read_screen()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    enlarged = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    processed = cv2.threshold(
        enlarged,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    text = pytesseract.image_to_string(
        processed,
        lang="eng",
        config="--oem 3 --psm 11"
    )

    return text[:6000]


def verify_visual_action(application, timeout=6):
    visual_keywords = {
        "notepad": ["notepad", "untitled"],
        "calculator": ["calculator"],
        "chrome": ["google", "chrome", "search"]
    }

    keywords = visual_keywords.get(application, [])

    if not keywords:
        return False

    print(f"\nChecking whether {application} is visible...")

    start_time = time.perf_counter()

    while time.perf_counter() - start_time < timeout:
        time.sleep(0.7)

        screen_text = get_screen_context().lower()

        if any(keyword in screen_text for keyword in keywords):
            print(f"Visual verification successful: {application} detected.")
            return True

    print(f"Visual verification failed: {application} not detected.")
    return False


def verify_typed_text(expected_text, timeout=5):
    print("\nVerifying typed text using OCR...")

    start_time = time.perf_counter()

    expected = " ".join(expected_text.lower().split())

    while time.perf_counter() - start_time < timeout:
        time.sleep(0.5)

        screen_text = get_screen_context()
        actual = " ".join(screen_text.lower().split())

        if expected and expected in actual:
            print("Typed-text verification successful!")
            print(f"Verified text: {expected_text}")
            return True

    print("Typed-text verification failed.")
    print("The requested text was not detected on screen.")

    return False


def get_action_description(action):
    action_type = action.get("action")

    if action_type == "open_app":
        return f"Open {action.get('application')}"

    if action_type == "type_text":
        return f"Type: {action.get('text_to_type')}"

    if action_type == "open_and_search":
        return f"Search Google for: {action.get('search_query')}"

    if action_type == "read_screen":
        return "Read the current screen"

    if action_type == "answer":
        return f"Display answer: {action.get('response')}"

    return f"Unknown action: {action}"


def get_plan_approval(actions):
    """
    Collect approval for all actions before executing any action.
    """

    print("\n===== ACTION APPROVAL =====")

    approved_actions = []

    for index, action in enumerate(actions, start=1):

        description = get_action_description(action)

        print(f"\nAction {index}/{len(actions)}: {description}")

        approval = input("Allow this action? (y/n): ").strip().lower()

        if approval == "y":
            approved_actions.append(action)
            print("Approved.")

        else:
            print("Action rejected.")
            print("Remaining actions will not be executed.")
            break

    return approved_actions


def main():

    print("\n===== SCOGO AI VOICE AGENT =====")
    print("Speak a command. Say 'stop' to exit.")

    start_observer()

    try:
        time.sleep(1)

        while True:

            instruction = listen_and_transcribe()

            if not instruction:
                continue

            instruction = (
                instruction
                .strip()
                .lower()
                .strip(" .,!?;:")
            )

            print(f"\nYou said: {instruction}")

            if instruction in ["stop", "exit", "quit"]:
                print("Stopping Scogo AI Agent.")
                break

            print("\nReading screen context...")
            screen_context = get_screen_context()

            print("Understanding your instruction...")

            plan = understand_instruction(
                instruction,
                screen_context
            )

            actions = plan.get("actions", [])
            # Reject unknown actions before requesting approval.
            if any(action.get("action") == "unknown" for action in actions):
                print("Instruction not understood. Please try again.")
                continue
            if not actions:
                print("No actions were generated.")
                continue

            print("\nAI-generated action plan:")

            for index, action in enumerate(actions, start=1):
                print(f"{index}. {get_action_description(action)}")

            # IMPORTANT: Get approvals BEFORE opening or focusing applications.
            approved_actions = get_plan_approval(actions)

            if not approved_actions:
                print("\nNo approved actions to execute.")
                continue

            print("\n===== EXECUTING APPROVED ACTIONS =====")

            for index, action in enumerate(approved_actions, start=1):

                print(
                    f"\nExecuting action {index}/{len(approved_actions)}"
                )

                success = execute_ai_action(action)

                if not success:
                    print("Action failed. Stopping the action plan.")
                    break

                if action.get("action") == "open_app":

                    time.sleep(1)

                    application = action.get("application")

                    visual_success = verify_visual_action(application)

                    if not visual_success:
                        print("Visual verification failed. Stopping plan.")
                        break

                if action.get("action") == "type_text":

                    expected_text = action.get("text_to_type")

                    if expected_text:
                        verified = verify_typed_text(expected_text)

                        if not verified:
                            print(
                                "Warning: Text was sent, "
                                "but OCR could not verify it."
                            )

            else:
                print("\nAction plan completed.")

    except KeyboardInterrupt:
        print("\nAgent stopped by keyboard interruption.")

    except Exception as error:
        print(f"\nUnexpected agent error: {error}")

    finally:
        stop_observer()
        print("Scogo AI Agent stopped.")


if __name__ == "__main__":
    main()
