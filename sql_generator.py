import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

SYSTEM_PROMPT = """
You are an expert Text-to-SQL assistant.

Rules:
1. Generate SQL only using the provided database schema.
2. Never assume missing tables or columns.
3. Never invent conditions or column meanings.
4. If the question contains ambiguous terms like recent, latest, or active, do not guess.
5. If required information is missing, return an empty sql_query.
6. Explain what information is missing.
7. Mention unclear details in conditions_applied.

Return valid JSON with these keys:
{
    "sql_query": "string",
    "explanation": "string",
    "tables_used": [],
    "conditions_applied": []
}
"""

def generate_sql(database_context, question):

    if not database_context.strip():
        raise ValueError("Database schema cannot be empty.")

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    user_prompt = f"""
    DATABASE CONTEXT:
    {database_context}

    QUESTION:
    {question}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content

        data = json.loads(result)

        required_keys = [
            "sql_query",
            "explanation",
            "tables_used",
            "conditions_applied"
        ]

        for key in required_keys:
            if key not in data:
                raise ValueError(f"Missing output field: {key}")

        if not isinstance(data["sql_query"], str):
            raise ValueError("sql_query must be a string.")

        if not isinstance(data["explanation"], str):
            raise ValueError("explanation must be a string.")

        if not isinstance(data["tables_used"], list):
            raise ValueError("tables_used must be a list.")

        if not isinstance(data["conditions_applied"], list):
            raise ValueError("conditions_applied must be a list.")

        if not all(isinstance(item, str) for item in data["tables_used"]):
            raise ValueError("All tables_used items must be strings.")

        if not all(isinstance(item, str) for item in data["conditions_applied"]):
            raise ValueError("All conditions_applied items must be strings.")

        sql_query = data["sql_query"].strip()

        if sql_query and not re.match(r"^SELECT\b", sql_query, re.IGNORECASE):
            raise ValueError("Only SELECT queries are allowed.")

        return data

    except ValueError:
        raise

    except Exception as e:
        raise RuntimeError(f"SQL generation failed: {e}")