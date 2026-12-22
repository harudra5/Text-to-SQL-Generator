# Text-to-SQL-Generator
A Generative AI application that converts natural language questions into SQL queries using a user-provided database schema.

## Project Overview
Text-to-SQL Generator is a Generative AI application that converts natural language questions into SQL queries using a user-provided database schema.

It helps users who understand their data requirements but may not know SQL.

## Features
- Converts natural language questions into SQL queries.
- Uses the provided database schema.
- Handles missing schema information.
- Identifies ambiguous questions without guessing.
- Generates structured JSON output.
- Provides SQL explanations.
- Identifies tables and conditions used.
- Allows only SELECT queries.
- Validates user inputs and generated JSON.

## Technologies Used
- Python
- OpenAI API (GPT-4o-mini)
- Streamlit
- JSON
- Regular Expressions
- python-dotenv

## Project Structure
```text
Text-to-SQL-Generator/
│
├── src/
│   └── sql_generator.py
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:
```bash
cd Text-to-SQL-Generator
```

3. Create a virtual environment:
```bash
python -m venv venv
```

4. Activate the environment (Windows):
```bash
venv\Scripts\activate
```

5. Install dependencies:
```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your API key:
```text
OPENAI_API_KEY=your_api_key_here
```

## Run the Application
```bash
streamlit run app.py
```

## Example

**Database Schema:**
```text
users(id, name, age, city)
```

**User Question:**
```text
Show all users older than 25
```

**Generated SQL:**
```sql
SELECT * FROM users WHERE age > 25;
```

## Output Format
The application returns structured JSON:

```json
{
  "sql_query": "SELECT * FROM users WHERE age > 25;",
  "explanation": "The query filters users whose age is greater than 25.",
  "tables_used": ["users"],
  "conditions_applied": ["age > 25"]
}
```

## Limitations
- Database schema must be provided manually.
- The application generates SQL but does not execute queries against a database.
- Only SELECT queries are allowed.

## Future Enhancements
- Automatic database schema extraction.
- Support for multiple database systems.
- SQL syntax validation using a SQL parser.
- Database integration and controlled query execution.

## Video Demo

https://github.com/user-attachments/assets/6b152df1-4101-4ca4-98ba-ad2a1b8c1cdd


## Author
Harish Alakuntla
