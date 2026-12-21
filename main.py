from Agents import ResearchOrchestrator


def main() -> None:
    query = "How and why is graph so important from Big tech perspective?"

    orchestrator = ResearchOrchestrator()
    state = orchestrator.orchestrate(query)

    print(f"Query: {state.query}\n")

    if state.factcheck_output:
        print("Final Summary:")
        print(state.factcheck_output.final_summary)
        print(f"Confidence Score: {state.factcheck_output.confidence_score}/10")
        print(f"Reasoning: {state.factcheck_output.reasoning}\n")
    elif state.summarizer_output:
        print("Summary (unverified):")
        print(state.summarizer_output.summary)
    elif state.search_output:
        print("Detailed Answer (unsummarized):")
        print(state.search_output.detailed_answer)

    sources = state.search_output.sources if state.search_output else []
    print("\nSources:")
    if sources:
        for source in sources:
            print(f"- {source}")
    else:
        print("- None provided")


if __name__ == "__main__":
    main()