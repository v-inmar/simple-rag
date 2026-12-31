---
name: fastapi-microservices
description: Build and structure Python microservices using FastAPI, following clean architecture and microservices best practices.
---

# FastAPI Microservices Skill

When developing microservices with FastAPI, follow these guidelines.

## **Architecture**

* Design services around specific business responsibilities.  
* Keep microservices independent and loosely coupled.  
* Each service should own its database and business logic.  
* Use REST APIs for synchronous communication between services.  
* Use message brokers for asynchronous communication when appropriate.  
* Ensure each microservice is independently deployable.

## **Project Structure**

Organize the backend by microservice first, then by responsibility within each service.

**Root structure:**

```
backend/
├── services/
│   ├── auth_service/
│   ├── user_service/
│   └── order_service/
├── api_gateway/
├── shared/
├── infrastructure/
├── docker-compose.yml
└── README.md
```

&nbsp;

**Individual microservice structure:**

```
user_service/
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── routes/
│   │   └── dependencies.py
│   ├── core/
│   ├── domain/
│   ├── schemas/
│   ├── services/
│   ├── repositories/
│   └── infrastructure/
│       └── database/
├── tests/
├── migrations/
├── Dockerfile
├── requirements.txt
└── .env.example
```

&nbsp;

### **Directory Responsibilities**

* `api/`: HTTP endpoints, routers, and dependencies.  
* `core/`: Configuration, logging, and exceptions.  
* `domain/`: Business entities, interfaces, and domain rules.  
* `schemas/`: Pydantic request and response models.  
* `services/`: Business logic and use cases.  
* `repositories/`: Database queries and persistence.  
* `infrastructure/`: Database connections and external integrations.  
* `tests/`: Unit and integration tests.  
* `migrations/`: Database schema migrations.

## **Development**

* Use Python type hints.  
* Use Pydantic for validation and serialization.  
* Use SQLAlchemy for database interactions.  
* Use dependency injection.  
* Use async operations when appropriate.  
* Manage configuration through environment variables.  
* Keep API endpoints thin.  
* Place business logic in the service layer.  
* Keep database operations in the repository layer.

## **Best Practices**

* Implement consistent error handling.  
* Add structured logging.  
* Implement health check endpoints.  
* Use Docker for service containerization.  
* Write unit and integration tests.  
* Never hardcode credentials or secrets.  
* Avoid unnecessary abstractions and dependencies.  
* Keep services independently testable and deployable.  
* Avoid sharing business logic or database models between microservices.  
* Keep shared modules limited to infrastructure utilities and communication contracts.

## **Agent Instructions**

When implementing or modifying a microservice:

1. Inspect the existing project structure.  
2. Understand the service responsibilities.  
3. Follow existing coding conventions.  
4. Respect service boundaries and database ownership.  
5. Follow the established directory structure.  
6. Write clean, modular, maintainable code.  
7. Avoid unnecessary complexity.  
8. Ensure the implementation is testable.  
9. Add or update tests when modifying functionality.  
10. Provide a brief explanation of architectural decisions.

&nbsp;