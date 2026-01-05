# PythonDjangoTutorial

Production-grade **Django REST API backend tutorial** built step-by-step with an **industry-first mindset**.  
This repository demonstrates how a senior backend engineer designs, structures, and implements Django APIs — **not tutorial-style code**.

---

## 🎯 Purpose

This project is created to:
- Demonstrate **real-world Django REST Framework usage**
- Showcase **clean architecture & REST semantics**
- Provide **interview-ready, production-quality code**
- Help recruiters quickly assess hands-on Django backend capability

> ⚠️ Frontend/templates are intentionally excluded.  
> This is a **pure API backend project**.

---

## 🧱 Tech Stack

- Python 3.12
- Django (latest stable)
- Django REST Framework (DRF)
- SQLite (local development)
- MySQL 8 (production-ready configuration)
- Git

---

## 📁 Project Structure (Simplified)

```
PythonDjangoTutorial/
├── apps/
│   └── users/
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       └── urls.py
│
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── local.py
│   │   └── production.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

---

## 🧠 Concepts Covered (So Far)

### 1️⃣ Django Fundamentals
- Django philosophy & request lifecycle
- Project vs App architecture (domain-driven)
- Environment-based settings (`base / local / production`)
- API-only Django setup (no templates)

---

### 2️⃣ Django REST Framework (DRF) Core
- APIView vs Django views
- DRF Request vs Django Request (`request.data`)
- Response handling & HTTP status codes
- REST semantics (GET, POST, PUT, PATCH, DELETE)

---

### 3️⃣ Serializers & Validation
- Serializer vs ModelSerializer
- Field-level validation
- Object-level validation
- Custom error messages
- `raise_exception=True` pattern

---

### 4️⃣ Django ORM & Database
- Models & ORM fundamentals
- Migrations (creation, inspection, execution)
- CRUD operations via ORM
- Safe querying patterns
- Soft delete strategy (`is_active` flag)

---

### 5️⃣ REST API Design (Production Style)
- List, Create, Retrieve, Update, Delete APIs
- Correct PUT vs PATCH usage
- Soft delete instead of physical delete
- Proper HTTP response codes
- 404 handling with `get_object_or_404`

---

### 6️⃣ DRF Abstractions (Clean Code)
- APIView (full control)
- GenericAPIView + Mixins (reduced boilerplate)
- ViewSets with Routers (disciplined usage)
- Custom destroy logic in ViewSet

---

## 🔐 Users API (Implemented)

### Endpoints (via Router)

| Method | Endpoint | Description |
|------|--------|------------|
| GET | `/api/v1/users/` | List active users |
| POST | `/api/v1/users/` | Create user |
| GET | `/api/v1/users/{id}/` | Retrieve user |
| PUT | `/api/v1/users/{id}/` | Full update |
| PATCH | `/api/v1/users/{id}/` | Partial update |
| DELETE | `/api/v1/users/{id}/` | Soft delete |

---

## 🧪 Health Check

```
GET /api/v1/health/
```

Response:
```json
{
  "status": "ok",
  "service": "users"
}
```

---

## ✅ Engineering Principles Followed

- Thin views, strong serializers
- Explicit is better than implicit
- REST-first API design
- Soft deletes for safety
- Clean separation of concerns
- Interview-friendly, readable code

---

## 🚀 Status

✔ Foundation complete  
✔ Full CRUD implemented  
✔ ViewSets & Routers applied correctly  

Next planned topics:
- Authentication & Permissions
- Pagination & Filtering
- MySQL optimization
- Service layer & clean architecture

---

