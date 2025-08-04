# Next.js Permit Demo

A Next.js application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Node.js 18+
- npm or yarn

## Setup

1. **Navigate to the Next.js directory:**
   ```bash
   cd next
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

4. **Start the development server:**
   ```bash
   npm run dev
   ```

The application will be available at `http://localhost:3000`

## Features

- Client-side Permit.io integration
- Middleware for route protection
- User registration and role assignment
- Permission checking for post creation

## Project Structure

- `src/` - Application source code
  - `middleware.ts` - Next.js middleware for route protection
- `public/` - Static assets
- `package.json` - Project dependencies and scripts

## Dependencies

- `next` - React framework
- `react` - UI library
- `permitio` - Official Permit.io Node.js SDK
- `tailwindcss` - CSS framework

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
