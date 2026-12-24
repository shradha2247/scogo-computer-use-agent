
from brain import understand_instruction
from executor import execute_ai_action

def main():
    print("\n===== SCOGO AI AGENT TEST =====")

    instruction = input("\nWhat should I do? ")

    print("\nUnderstanding instruction...")
    result = understand_instruction(instruction)

    print("\nAI-generated action:")
    print(result)

    execute_ai_action(result)


if __name__ == "__main__":
    main()
