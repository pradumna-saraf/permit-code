# Permit.io Framework Demos

This repository contains Permit.io integration examples across multiple programming languages and frameworks.

## Available Frameworks

| Framework | Language | Port | Setup |
|-----------|----------|------|-------|
| [Django](./django/) | Python | 8000 | `cd django && pip install django permitio pydantic[email] python-dotenv && python manage.py runserver` |
| [.NET](./dotnet/) | C# | 8000 | `cd dotnet && dotnet run` |
| [Express.js](./express/) | Node.js | 8000 | `cd express && npm install && npm start` |
| [FastAPI](./fastapi/) | Python | 8000 | `cd fastapi && uv sync && uv run uvicorn main:app --reload` |
| [Flask](./flask/) | Python | 8000 | `cd flask && pip install flask permitio pydantic[email] && python app.py` |
| [Gin](./gin/) | Go | 8000 | `cd gin && go run main.go` |
| [Java Spring Boot](./java/) | Java | 8080 | `cd java && ./mvnw spring-boot:run` |
| [NestJS](./nest/) | TypeScript | 3000 | `cd nest && npm install && npm run start:dev` |
| [Next.js](./next/) | TypeScript | 3000 | `cd next && npm install && npm run dev` |
| [Ruby on Rails](./ruby/) | Ruby | 3000 | `cd ruby && bundle install && rails server` |

## Prerequisites

- **For all frameworks:** Get your Permit.io API key from [Permit.io Dashboard](https://app.permit.io)
- **Python frameworks:** Python 3.8+ and pip
- **Node.js frameworks:** Node.js 18+ and npm
- **Go framework:** Go 1.24.3+
- **Java framework:** Java 17+ and Maven
- **Ruby framework:** Ruby 3.1.4+ and Bundler
- **.NET framework:** .NET 8.0 SDK

## Quick Start

1. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional
   ```

2. **Choose a framework and follow its setup:**
   ```bash
   # Example: Django
   cd django
   pip install django permitio
   python manage.py runserver
   ```

3. **Test the API:**
   ```bash
   # Register a user
   curl -X POST http://localhost:8000/register \
     -H "Content-Type: application/json" \
     -d '{
       "email": "user@example.com",
       "first_name": "John",
       "last_name": "Doe"
     }'

   # Check permissions
   curl -X POST http://localhost:8000/posts \
     -H "Content-Type: application/json" \
     -d '{
       "user": "user@example.com"
     }'
   ```

## Common API Endpoints

All frameworks implement the same API endpoints:

- `POST /register` - Register user and assign Reader role
- `POST /posts` - Check if user can create posts

## Framework-Specific Details

Each framework directory contains:
- Complete setup instructions
- Framework-specific prerequisites
- Usage examples
- Project structure overview
- Dependencies list
- Framework-specific `.gitignore` file

## Repository Structure

Each framework directory includes:
- **README.md** - Complete setup and usage instructions
- **.gitignore** - Framework-specific ignore patterns
- **Source code** - Working Permit.io integration example
- **Dependency files** - Package managers and configuration

## Getting Help

- [Permit.io Documentation](https://docs.permit.io)
- [Permit.io Community](https://discord.gg/permit-io)
- Framework-specific documentation in each directory 