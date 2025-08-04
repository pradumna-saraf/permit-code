# Java Spring Boot Permit Demo

A Spring Boot application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Java 17+
- Maven 3.6+
- IDE (IntelliJ IDEA, Eclipse, or VS Code)

## Setup

1. **Navigate to the Java directory:**
   ```bash
   cd java
   ```

2. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

3. **Build the project:**
   ```bash
   ./mvnw clean compile
   ```

4. **Run the application:**
   ```bash
   ./mvnw spring-boot:run
   ```

The application will be available at `http://localhost:8080`

## API Endpoints

- `POST /register` - Register a new user and assign Reader role
- `POST /posts` - Check if user can create posts

## Usage Examples

### Register a user:
```bash
curl -X POST http://localhost:8080/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Check post creation permission:
```bash
curl -X POST http://localhost:8080/posts \
  -H "Content-Type: application/json" \
  -d '{
    "user": "user@example.com"
  }'
```

## Project Structure

- `src/main/java/` - Java source code
- `src/main/resources/` - Configuration files
- `pom.xml` - Maven project configuration
- `mvnw` - Maven wrapper script

## Dependencies

- `spring-boot-starter-web` - Spring Boot web starter
- `permit-sdk-java` - Official Permit.io Java SDK
- `spring-boot-starter-test` - Testing dependencies

## Build JAR

To create an executable JAR:
```bash
./mvnw clean package
java -jar target/permitdemo-0.0.1-SNAPSHOT.jar
``` 