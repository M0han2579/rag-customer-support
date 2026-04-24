print("STARTED")

from graph import app

print("IMPORT DONE")

query = input("Ask your question: ")

# 🔥 TRY BLOCK (VERY IMPORTANT)
try:
    result = app.invoke({"query": query})
    print("\nDEBUG RESULT:", result)

    if result and "answer" in result:
        print("\nFinal Answer:\n", result["answer"])
    else:
        print("\n⚠️ No answer returned")

except Exception as e:
    print("\nERROR:", e)