## Design Decision
 
### Why OOP classes instead of Django models?
 
The data is stored in JSON files rather than a database. Using Python OOP classes (`BaseEntity`, `Reporter`, `Issue`) keeps the data modeling layer clean and independent from Django's ORM.
 
The abstract base class `BaseEntity` enforces that every entity must implement `validate()` — this means validation logic lives inside the class itself, not scattered across views. This makes the code easier to test, extend, and reason about.
 
Using subclasses `CriticalIssue` and `LowPriorityIssue` demonstrates polymorphism — the same `describe()` method call returns different output based on the object type, without any if/else in the response logic.
 
---
## Postman Testing
 
### Success — POST /api/issues/
 
- Method: POST
- URL: `http://127.0.0.1:8000/api/issues/`
- Body: raw JSON (see sample request above)
- Expected: 201 Created with message field
### Failure — POST /api/issues/ with empty title
 
- Method: POST
- URL: `http://127.0.0.1:8000/api/issues/`
- Body: `{ "id": 2, "title": "", "description": "...", "status": "open", "priority": "high", "reporter_id": 1 }`
- Expected: 400 Bad Request `{ "error": "Title cannot be empty" }`
### Not Found — GET /api/issues/?id=999
 
- Method: GET
- URL: `http://127.0.0.1:8000/api/issues/?id=999`
- Expected: 404 Not Found `{ "error": "Issue not found" }`