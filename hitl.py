def human_intervention(state):
    print("\n⚠️ Escalating to Human Support...\n")
    human_response = input("Enter human response: ")
    return {"answer": human_response}