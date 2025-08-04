# Ruby on Rails Permit Demo

A Ruby on Rails application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Ruby 3.1.4+
- Rails 7.1.3+
- SQLite3
- Bundler

## Setup

1. **Navigate to the Ruby directory:**
   ```bash
   cd ruby
   ```

2. **Install dependencies:**
   ```bash
   bundle install
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Setup database:**
   ```bash
   rails db:create
   rails db:migrate
   ```

5. **Start the Rails server:**
   ```bash
   rails server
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

- `app/` - Application code
  - `controllers/` - Rails controllers
  - `models/` - ActiveRecord models
- `config/` - Configuration files
- `db/` - Database files
- `Gemfile` - Ruby dependencies

## Dependencies

- `rails` - Web framework
- `permit-sdk` - Official Permit.io Ruby SDK
- `dotenv-rails` - Environment variable management
- `sqlite3` - Database
- `puma` - Web server

## Available Commands

- `rails server` - Start development server
- `rails console` - Start Rails console
- `rails routes` - List all routes
- `rails db:migrate` - Run database migrations
