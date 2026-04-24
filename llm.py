def generate_answer(context, query):
    return f"""
Answer based on context:

{context[:200]}

Question: {query}
"""