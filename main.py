from agent.core import run_agent
from utils.logger import setup_logger, log_step
import os

def main():
    logger = setup_logger()
    log_step(logger, "AI Agent with Tools Started")
    print("\n" + "="*50)
    print("🤖 AI Agent with Tools")
    print("Supports: Web Search | Calculator | File Reader")
    print("Multilingual: English & Arabic")
    print("Type 'exit' to quit")
    print("="*50 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "خروج"]:
                print("Goodbye! / مع السلامة 👋")
                break
            print("\nAgent is thinking...\n")
            answer = run_agent(user_input)
            print(f"\n🤖 Agent: {answer}\n")
            print("-"*50 + "\n")
        except KeyboardInterrupt:
            print("\nGoodbye! / مع السلامة 👋")
            break

if __name__ == "__main__":
    main()