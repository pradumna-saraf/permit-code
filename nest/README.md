# NestJS Permit Demo

A NestJS application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Node.js 18+
- npm or yarn

## Setup

1. **Navigate to the NestJS directory:**
   ```bash
   cd nest
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Start the application:**
   ```bash
   npm run start:dev
   ```

The application will be available at `http://localhost:3000`

## API Endpoints

- `POST /register` - Register a new user and assign Reader role
- `POST /posts` - Check if user can create posts

## Usage Examples

### Register a user:
```bash
curl -X POST http://localhost:3000/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Check post creation permission:
```bash
curl -X POST http://localhost:3000/posts \
  -H "Content-Type: application/json" \
  -d '{
    "user": "user@example.com"
  }'
```

## Project Structure

- `src/` - Application source code
  - `app.controller.ts` - Main controller with routes
  - `app.service.ts` - Business logic
  - `permit/` - Permit.io integration
    - `permit.guard.ts` - Authorization guard
    - `permit.provider.ts` - Permit service provider
- `package.json` - Project dependencies and scripts

## Dependencies

- `@nestjs/common` - NestJS core framework
- `@nestjs/config` - Configuration management
- `permitio` - Official Permit.io Node.js SDK

## Available Scripts

- `npm run start` - Start in production mode
- `npm run start:dev` - Start in development mode with hot reload
- `npm run build` - Build the application
- `npm run test` - Run unit tests
