from langgraph.graph import StateGraph, END
from typing import TypedDict
from retrieval import retrieve
from llm import generate_answer

class State(TypedDict):
    query: str
    answer: str

# Process node
def process(state):
    query = state["query"]

    print("\n🔥 PROCESS NODE RUNNING")

    # TEMP FIX (skip retrieval)
    context = "This is sample context about refund policy."

    answer = generate_answer(context, query)

    print("✅ Generated answer")

    return {
        "query": query,
        "answer": answer
    }

# Output node
def output_node(state):
    print("\n🔥 OUTPUT NODE RUNNING")
    return state

# Build graph
graph = StateGraph(State)

graph.add_node("process", process)
graph.add_node("output", output_node)

# Entry
graph.set_entry_point("process")

# Direct flow (NO routing for now)
graph.add_edge("process", "output")
graph.add_edge("output", END)

# Compile
app = graph.compile()