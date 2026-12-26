# TaxiFair-v2 — Fleet, Route & Revenue Management System

A Python-based backend application designed to manage taxi routes, vehicle assignments, shift schedules, and revenue estimations using modern SQLAlchemy 2.0 ORM patterns.

## Key Features
- **Route & Shift Management:** Tracks route names, morning/afternoon schedules, operational notes, and legacy departure mappings.
- **Fleet Integration:** Relational database mapping linking routes directly to assigned vehicles (`ForeignKey` & SQLAlchemy `relationship`).
- **Revenue Estimation:** Built-in tracking for estimated route revenue (`estimated_revenue`) to support financial planning and fleet optimization.
- **Automated Testing Support:** Maintains backwards-compatible schema fields (`day_of_week`, `departure_time`, `vehicle_id`) for seamless test suite execution.

## Tech Stack
- **Language:** Python 3.10+ (Type-annotated with `Mapped` & `mapped_column`)
- **Database / ORM:** SQLAlchemy 2.0
- **Architecture:** Modular `app/` structure (`app/models/`, `app/db/`)

## Security & Best Practices
- **Parameterized Queries via ORM:** Uses SQLAlchemy ORM models to prevent SQL injection vulnerabilities.
- **Strict Type Safety:** Utilizes Python type hints (`str | None`, `float | None`) and explicit column constraints (`String(150)`, `nullable=True`) for robust input validation.
