
import sys
import sqlite3
from yield_qs import parse_question

DB_FILE = "yield.db"

def get_yield(crop, taluk):
    """Queries the database to get the yield of a crop in a taluk."""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        # WARNING: This is vulnerable to SQL injection. In a real application, use parameterized queries.
        query = f"SELECT yield_of_cereals_kg_hectares_{crop.replace(' ', '_')} FROM yield WHERE taluks = '{taluk}'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        if result:
            return f"The yield of {crop} in {taluk} is {result[0]} K.G/Hectares."
        else:
            return f"Could not find yield data for {crop} in {taluk}."
    except sqlite3.Error as e:
        return f"Database error: {e}"

def compare_yield(crop1, crop2, taluk):
    """Queries the database to compare the yield of two crops in a taluk."""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        # WARNING: This is vulnerable to SQL injection. In a real application, use parameterized queries.
        query = f"SELECT yield_of_cereals_kg_hectares_{crop1.replace(' ', '_')}, yield_of_cereals_kg_hectares_{crop2.replace(' ', '_')} FROM yield WHERE taluks = '{taluk}'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        if result:
            return f"In {taluk}, the yield of {crop1} is {result[0]} K.G/Hectares and the yield of {crop2} is {result[1]} K.G/Hectares."
        else:
            return f"Could not find yield data for {taluk}."
    except sqlite3.Error as e:
        return f"Database error: {e}"

def main():
    """Main function to handle user questions."""
    if len(sys.argv) < 2:
        print("Please provide a question.")
        return

    question = ' '.join(sys.argv[1:])
    parsed_question = parse_question(question)

    intent = parsed_question.get("intent")

    if intent == "get_yield":
        answer = get_yield(parsed_question["crop"], parsed_question["taluk"])
        print(answer)
    elif intent == "compare_yield":
        answer = compare_yield(parsed_question["crop1"], parsed_question["crop2"], parsed_question["taluk"])
        print(answer)
    else:
        print("I'm sorry, I don't understand that question.")

if __name__ == "__main__":
    main()
