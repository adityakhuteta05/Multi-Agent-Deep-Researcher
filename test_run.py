from crew import kickoff_research
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def run_test():
    api_key = os.environ.get("SERPER_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("Error: Please set your SERPER_API_KEY in the .env file first!")
        sys.exit(1)
        
    print("Starting Multi-Agent Deep Research...\n")
    print("Query: What is the current latest version of Python and its major new features?")
    print("-" * 50)
    
    try:
        result = kickoff_research("What is the current latest version of Python and its major new features?")
        print("\n\n" + "=" * 50)
        print("RESEARCH REPORT:")
        print("=" * 50)
        print(result)
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    run_test()
