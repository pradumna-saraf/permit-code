# .NET Permit Demo

A .NET application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- .NET 8.0 SDK or later
- Visual Studio 2022 or VS Code

## Setup

1. **Navigate to the .NET directory:**
   ```bash
   cd dotnet
   ```

2. **Restore dependencies:**
   ```bash
   dotnet restore
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Build the project:**
   ```bash
   dotnet build
   ```

5. **Run the application:**
   ```bash
   dotnet run
   ```

The application will be available at `http://localhost:8000`

## API Endpoints

- `POST /register` - Register a new user and assign Reader role
- `POST /posts` - Check if user can create posts

## Usage Examples

### Register a user:
```bash
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Check post creation permission:
```bash
curl -X POST http://localhost:8000/posts \
  -H "Content-Type: application/json" \
  -d '{
    "user": "user@example.com"
  }'
```

## Project Structure

- `Program.cs` - Main application entry point and HTTP server
- `hello-permissions-dotnet.csproj` - Project file with dependencies
- `obj/` - Build artifacts

## Dependencies

- `PermitSDK` - Official Permit.io .NET SDK
- Built-in .NET HTTP listener for web server functionality 