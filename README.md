# OmniTick: High-Concurrency Event Ticketing API

⚡ Quick Start

Get the system up and running in 60 seconds:

```bash
git clone https://github.com/your-username/omnitick-backend.git
cd omnitick-backend
docker-compose up --build
```

Access the interactive docs at: http://localhost:8000/docs

📖 Project Overview

OmniTick is a production-grade backend service built to handle high-concurrency event bookings. Unlike basic CRUD apps, OmniTick implements database-level atomicity to prevent double-bookings and uses an asynchronous task architecture to manage high-load periods without sacrificing user experience.

Key Engineering Focus:
- Race Condition Prevention: Uses SQL constraints and ACID transactions.
- Resiliency: Implements exponential backoff for external mail services.
- Observability: Structured logging and health check endpoints.

🚀 Features

- Atomic Bookings: Ensures a seat is never sold twice via UNIQUE constraints.
- Async Notifications: Confirmation emails handled by Celery/Redis workers.
- Auto-Documentation: Interactive Swagger/OpenAPI UI.
- Containerized: Fully reproducible environment using Docker.
- Validated Input: Strict data parsing using Pydantic models.

🛠️ Tech Stack

- Language: Python 3.10+
- Framework: FastAPI
- Database: PostgreSQL
- Task Queue: Celery + Redis
- Testing: Pytest
- DevOps: Docker & Docker Compose

📁 Project Structure

```
├── app/
│   ├── api/          # Route handlers (Endpoints)
│   ├── core/         # Config and security (JWT, Env)
│   ├── models/       # SQL Alchemy / Database models
│   ├── schemas/      # Pydantic models (Validation)
│   ├── services/     # Business logic (The "Chef's" kitchen)
│   └── tasks/        # Asynchronous Celery workers
├── tests/            # Pytest suite (Unit & Integration)
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

⚙️ Installation & Environment

Clone the Repo: `git clone ...`

Create .env file:

```env
DATABASE_URL=postgresql://user:pass@db:5432/omnitick
REDIS_URL=redis://redis:6379/0
SECRET_KEY=your_super_secret_key
MAIL_API_KEY=your_key_here
```

🧪 Running Tests

Senior developers check for this first.

```bash
docker-compose run app pytest
```

📡 API Usage Example

Create a Booking
`POST /api/v1/bookings`

```json
{
  "event_id": "uuid-123",
  "user_id": "uuid-456",
  "attendee_count": 2
}
```

Response (201 Created):

```json
{
  "status": "success",
  "booking_id": "uuid-789",
  "message": "Booking confirmed. Confirmation email is being processed."
}
```

📽️ Demo

(Place a GIF here showing your FastAPI Swagger UI and a terminal window running Docker logs side-by-side)

🤝 Contributing

1. Fork the project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

📄 License

Distributed under the MIT License. See LICENSE for more information.

---

Your Next Step

Would you like me to show you how to write the specific SQLAlchemy model for this project that includes the UniqueConstraint we discussed? This is the "secret sauce" that proves you can prevent race conditions!
