from llm_tutorial import generate_query
from prolog_runner import run_query

def main():
    # Step 1: Get user input
    question = input("Ask a question about college students:\n> ")

    # Step 2: Generate Prolog query using LangChain LLM
    print("\nGenerating Prolog query...")
    prolog_query = generate_query(question)
    print(f"Generated Prolog query: {prolog_query}\n")

    # Step 3: Run Prolog query using your existing runner
    print("Running Prolog query...")
    results = run_query(prolog_query)

    # Step 4: Display results
    if "error" in results:
        print("Error:", results["error"])
    else:
        print("Results:")
        for r in results["results"]:
            print(r)

if __name__ == "__main__":
    main()

