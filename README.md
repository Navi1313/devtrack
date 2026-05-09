Design Decision

Why OOP classes instead of Django models?

The data is stored in JSON files rather than a database. Using Python OOP classes (BaseEntity, Reporter, Issue) keeps the data modeling layer clean and independent from Django's ORM.

The abstract base class BaseEntity enforces that every entity must implement validate() — this means validation logic lives inside the class itself, not scattered across views. This makes the code easier to test, extend, and reason about.

Using subclasses CriticalIssue and LowPriorityIssue demonstrates polymorphism — the same describe() method call returns different output based on the object type, without any if/else in the response logic.

Postman Testing

Success — POST /api/issues/

Method: POST
URL: http://127.0.0.1:8000/api/issues/
Body: raw JSON (see sample request above)
Expected: 201 Created with message field
Failure — POST /api/issues/ with empty title

Method: POST
URL: http://127.0.0.1:8000/api/issues/
Body: { "id": 2, "title": "", "description": "...", "status": "open", "priority": "high", "reporter_id": 1 }
Expected: 400 Bad Request { "error": "Title cannot be empty" }
Not Found — GET /api/issues/?id=999

Method: GET
URL: http://127.0.0.1:8000/api/issues/?id=999
Expected: 404 Not Found { "error": "Issue not found" }

<img width="1440" height="900" alt="Screenshot 2026-05-09 at 6 54 54 PM" src="https://github.com/user-attachments/assets/7aee8bc2-2595-4264-bd15-242586c481bd" />
<img width="937" height="622" alt="Screenshot 2026-05-09 at 6 35 52 PM" src="https://github.com/user-attachments/assets/bdddc4a0-3285-4ace-bc4d-4c3aab595cc5" />
<img width="951" height="669" alt="Screenshot 2026-05-09 at 6 36 23 PM" src="https://github.com/user-attachments/assets/b4197bdf-88e8-4da3-8cc0-a21d118cb3b5" />
<img width="937" height="622" alt="Screenshot 2026-05-09 at 6 35 52 PM" src="https://github.com/user-attachments/assets/d8ef550f-2f6c-491c-b9c3-17b7e7cf659c" />


