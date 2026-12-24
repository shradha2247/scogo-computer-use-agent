
from listener import listen_and_transcribe
from executor import execute_command
from screen_reader import read_screen


def start_agent():
    print("\n================================")
    print("     SCOGO AI COMPUTER AGENT")
    print("================================")

    print("\nAvailable voice commands:")
    print("- Open Chrome")
    print("- Open Notepad")
    print("- Open Calculator")
    print("- Read my screen")
    print("- Stop")

    while True:
        try:
            command = listen_and_transcribe()

            if not command:
                print("No instruction detected. Try again.")
                continue

            normalized = command.lower().strip().rstrip(".,!?")

            if normalized in ["stop", "exit", "quit"]:
                print("Stopping Scogo AI Agent.")
                break

            elif normalized in [
                "read my screen",
                "read the screen",
                "read screen"
            ]:
                print("\nCapturing and reading your screen...")
                screen_text = read_screen()

                if screen_text.strip():
                    print("\nScreen reading completed.")
                else:
                    print("No readable text detected.")

            else:
                print("\nInstruction received:", command)
                execute_command(command)

        except KeyboardInterrupt:
            print("\nAgent stopped by user.")
            break

        except Exception as error:
            print("An error occurred:", error)


if __name__ == "__main__":
    start_agent()
