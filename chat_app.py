from qs import parse_question
from qry import run_query
from ag import generate_answer

print("🌾 Project Samarth — Ask your question (type 'exit' to quit)\n")

while True:
    user_q = input("You: ")
    if user_q.lower() in ("exit", "quit"):
        break

    intent_data = parse_question(user_q)
    print("🧠 Parsed intent:", intent_data)

    result_df = run_query(intent_data)
    answer = generate_answer(intent_data, result_df)
    print("\nSamarth:", answer, "\n")
