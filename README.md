Intelligent SQL Query & Financial Insight System
==================================================

Overview
--------
This project is a robust, production-grade backend system designed to convert natural language financial questions into SQL queries, execute them securely, and generate professional financial insights. It features advanced analytics, cost tracking, query history, caching, and supports both synchronous and asynchronous processing. The system is built using FastAPI, SQLAlchemy, and integrates with a local LLM (Ollama) for insight generation.

Key Features
------------
1. Natural Language to SQL Conversion
   - Converts user questions into parameterized SQL queries using a dedicated parsing service.
   - Ensures SQL safety with validation and guards against injection.

2. Secure SQL Execution
   - Executes only validated, parameterized SQL queries.
   - Handles errors and edge cases gracefully.

3. LLM-Based Financial Insights
   - Generates concise, formal, and actionable financial insights using a local LLM (Ollama).
   - Insights are tailored for professional use, with recommendations and comparisons where possible.

4. Query History
   - Every query, generated SQL, result, and insight is logged in the database.
   - Endpoint: `/query-history?user_id=...` returns the last 20 queries for a user.

5. Analytics Endpoint
   - Provides total spend, spend by category, and monthly trends for each user.
   - Endpoint: `/analytics?user_id=...`

6. Cost Tracking
   - Returns total, average, highest, and lowest transaction amounts for a user.
   - Endpoint: `/cost-tracking?user_id=...`

7. Caching
   - Frequently asked questions and their results are cached for performance.
   - Reduces LLM and database load for repeated queries.

8. Asynchronous Processing
   - Supports async query processing for long-running insight generation.
   - Endpoint: `/query?async_process=true` returns immediately; result is available in query history.

9. Model Listing
   - Endpoint: `/models` lists available LLM models (for legacy Gemini support).

10. API Documentation
    - Interactive API documentation is available at `/docs` (Swagger UI).

Technology Stack
----------------
- Python 3.10+
- FastAPI (REST API framework)
- SQLAlchemy (ORM and database access)
- SQLite (default database, easily swappable)
- httpx (async HTTP client for LLM integration)
- cachetools (in-memory caching)
- Ollama (local LLM server)
- Pydantic (data validation)
- dotenv (environment variable management)

Project Structure
-----------------
- app/
    - main.py                : FastAPI application entry point
    - routes/
        - query.py           : Main query endpoint and logic
        - analytics.py       : Analytics, cost tracking, and query history endpoints
    - database/
        - db.py              : Database engine and session management
        - models.py          : ORM models (Transaction, QueryHistory)
        - seed_data.py       : Sample data seeding script
    - schemas/
        - request_schema.py  : Pydantic models for request validation
        - response_schema.py : Pydantic models for response formatting
    - services/
        - llm_service.py     : LLM integration and prompt engineering
        - sql_generator.py   : Natural language to SQL conversion logic
        - query_executor.py  : Secure SQL execution
        - cache_service.py   : Caching layer
    - utils/
        - sql_guard.py       : SQL safety validation
        - validators.py      : Input validation utilities
    - .env                   : Environment variables (database URL, LLM config, cache TTL)

Endpoints Summary
-----------------
- POST   /query                : Submit a question, get SQL, result, and insight (sync or async)
- GET    /query-history        : Retrieve last 20 queries for a user
- GET    /analytics            : Get total spend, spend by category, monthly trend
- GET    /cost-tracking        : Get total, average, highest, lowest transaction for a user
- GET    /models               : List available LLM models
- GET    /docs                 : Interactive API documentation

Environment Configuration
-------------------------
- .env file in project root. Example:
    OLLAMA_BASE_URL=http://localhost:11434
    OLLAMA_MODEL=llama2
    DATABASE_URL=sqlite:///./transactions.db
    CACHE_TTL=300

Setup & Usage
-------------
1. Install dependencies:
       pip install -r requirements.txt
2. Set up the .env file in the project root with the required variables.
3. (Optional) Seed the database:
       python -m app.database.seed_data
4. Start the Ollama server (ensure the model is available).
5. Run the FastAPI backend:
       python -m app.main
6. Access API docs at http://localhost:8000/docs

Security & Best Practices
-------------------------
- All SQL queries are validated for safety before execution.
- All endpoints use Pydantic models for strict input validation.
- Caching is used to prevent redundant LLM/database calls.
- Async processing is available for long-running tasks.
- Query history and analytics endpoints are paginated and efficient.

Extensibility
-------------
- Easily add new analytics or reporting endpoints in routes/analytics.py.
- Swap out the LLM provider by updating llm_service.py and .env.
- Add new transaction categories or users via seed_data.py.

Contact & Support
-----------------
For questions, issues, or contributions, please contact the project maintainer.

Images
------
![Screenshot 2026-04-27 225718](Screenshot 2026-04-27 225718.png)
![Screenshot 2026-04-28 025127](Screenshot 2026-04-28 025127.png)
![Screenshot 2026-04-28 025455](Screenshot 2026-04-28 025455.png)
