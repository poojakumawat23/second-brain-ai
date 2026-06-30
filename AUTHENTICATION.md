# 🔐 QR Code Authentication with Telegram Bot

This document explains how to set up and use the QR code authentication system for Second Brain AI.

## 📋 Overview

Second Brain AI uses a Telegram bot for authentication. Users can authenticate by:
1. Scanning a QR code displayed on the web app
2. Clicking an authentication button in Telegram
3. Getting automatically logged in to the web app

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Web App   │─────▶│  Backend API │─────▶│  Telegram   │
│  (Frontend) │◀─────│  (FastAPI)   │◀─────│    Bot      │
└─────────────┘      └──────────────┘      └─────────────┘
       │                      │                     │
       │  1. Request QR       │                     │
       │─────────────────────▶│                     │
       │                      │                     │
       │  2. QR Code Image    │                     │
       │◀─────────────────────│                     │
       │                      │                     │
       │  3. Poll Status      │                     │
       │──────────────────────────────────────────▶│
       │                      │                     │
       │                      │  4. User clicks     │
       │                      │    authenticate     │
       │                      │◀────────────────────│
       │                      │                     │
       │  5. Auth Success     │                     │
       │◀─────────────────────│                     │
```

## 🚀 Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` command
3. Follow the prompts to create your bot
4. Copy the **bot token** (looks like: `123456789:ABCdefGhIJKlmNoPQRstUvWxYz123456`)
5. Save this token for the next step

### 2. Configure Backend

1. Copy `.env.example` to `.env`:
   ```bash
   cp backend/.env.example backend/.env
   ```

2. Edit `backend/.env` and add your Telegram bot token:
   ```env
   TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIJKlmNoPQRstUvWxYz123456
   ```

3. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

### 3. Start the Backend

```bash
cd backend
uvicorn app.main:app --reload
```

The Telegram bot will start automatically when the backend starts.

### 4. Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

## 📱 How to Use

### For Users:

1. **Open the web app** at `http://localhost:5173`
2. **You'll see a QR code** on the authentication page
3. **Open Telegram** and search for your bot username
4. **Send `/start`** to the bot
5. **Scan the QR code** using any QR scanner (your phone's camera works)
6. **Click the authentication link** that appears
7. **Click the "🔐 Authenticate" button** in Telegram
8. **You're logged in!** The web app will automatically detect authentication

### For Developers:

#### API Endpoints

The authentication system provides the following REST API endpoints:

##### 1. Generate QR Code
```http
POST /auth/qr/generate
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "qr_code_data": "data:image/png;base64,...",
  "expires_in": 300
}
```

##### 2. Check QR Code Status
```http
GET /auth/qr/status/{session_id}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "is_verified": true,
  "is_expired": false,
  "telegram_username": "john_doe"
}
```

##### 3. Verify QR Code (called by Telegram bot)
```http
POST /auth/qr/verify
```

**Request Body:**
```json
{
  "session_id": "uuid-here",
  "telegram_user_id": 123456789,
  "telegram_username": "john_doe"
}
```

**Response:**
```json
{
  "access_token": "token-here",
  "token_type": "bearer",
  "user_id": 123456789,
  "telegram_username": "john_doe"
}
```

##### 4. Validate Token
```http
GET /auth/validate/{token}
```

**Response:**
```json
{
  "valid": true,
  "user_id": 123456789,
  "telegram_username": "john_doe"
}
```

## 🔧 Technical Details

### Backend Components

#### 1. Authentication Service (`backend/app/services/auth_service.py`)
- Manages QR code sessions
- Generates QR codes with session IDs
- Validates and verifies authentication
- Handles token generation and validation

#### 2. Authentication API (`backend/app/api/auth.py`)
- REST endpoints for QR code generation and verification
- Session status checking
- Token validation

#### 3. Telegram Bot (`backend/app/bot/telegram_bot.py`)
- Handles `/start` and `/help` commands
- Processes authentication button callbacks
- Sends authentication requests to users
- Verifies QR code scans

### Frontend Components

#### 1. QRCodeAuth Component (`frontend/src/components/QRCodeAuth.tsx`)
- Displays QR code
- Polls for authentication status
- Shows instructions to users
- Handles authentication success/error states

#### 2. Authentication Context (`frontend/src/context/AppContext.tsx`)
- Manages authentication state
- Stores user information and access token
- Provides authentication methods to components

#### 3. API Service (`frontend/src/services/api.ts`)
- Functions to interact with authentication endpoints
- Type definitions for request/response types

## 🔒 Security Features

1. **Session Timeout**: QR codes expire after 5 minutes
2. **One-time Use**: Each QR code can only be used once
3. **Secure Tokens**: Uses cryptographically secure random tokens
4. **Session Cleanup**: Expired sessions are automatically cleaned up
5. **User Verification**: Requires explicit user action in Telegram

## 🐛 Troubleshooting

### Bot not responding
- Check that `TELEGRAM_BOT_TOKEN` is set correctly in `.env`
- Verify the bot is running (check backend logs)
- Make sure you've started a chat with the bot by sending `/start`

### QR code not working
- QR codes expire after 5 minutes - generate a new one
- Check that the backend is running and accessible
- Verify CORS settings if frontend is on a different port

### Authentication fails
- Ensure you clicked the "Authenticate" button in Telegram
- Check that the session hasn't expired
- Try generating a new QR code

## 📝 Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `TELEGRAM_BOT_TOKEN` | Telegram bot token from @BotFather | Yes | - |
| `APP_NAME` | Application name | No | Second Brain AI |
| `APP_VERSION` | Application version | No | 1.0.0 |
| `DEBUG` | Enable debug mode | No | True |
| `HOST` | Backend host | No | 127.0.0.1 |
| `PORT` | Backend port | No | 8000 |
| `FRONTEND_URL` | Frontend URL for CORS | No | http://localhost:5173 |
| `SECRET_KEY` | Secret key for encryption | No | - |

## 🎯 Features

- ✅ QR code generation
- ✅ Real-time status polling
- ✅ Telegram bot integration
- ✅ Secure token-based authentication
- ✅ Session management with expiration
- ✅ Automatic cleanup of expired sessions
- ✅ User-friendly UI with instructions
- ✅ Responsive design
- ✅ Dark mode support

## 📚 Related Files

### Backend
- `backend/app/schemas/auth.py` - Pydantic models
- `backend/app/services/auth_service.py` - Core authentication logic
- `backend/app/api/auth.py` - REST API endpoints
- `backend/app/bot/telegram_bot.py` - Telegram bot implementation
- `backend/app/main.py` - Main application with bot initialization

### Frontend
- `frontend/src/components/QRCodeAuth.tsx` - QR code UI component
- `frontend/src/context/AppContext.tsx` - Authentication state management
- `frontend/src/services/api.ts` - API service functions
- `frontend/src/pages/Dashboard.tsx` - Main dashboard with auth check
- `frontend/src/styles/global.css` - QR code styles

## 🔄 Authentication Flow

1. **User visits web app** → Dashboard checks if user is authenticated
2. **Not authenticated** → Shows QRCodeAuth component
3. **QRCodeAuth generates QR** → Calls `/auth/qr/generate`
4. **Backend creates session** → Returns QR code with session ID
5. **Frontend displays QR** → User scans with phone
6. **User opens Telegram** → Clicks authentication link
7. **Telegram bot receives** → User clicks "Authenticate" button
8. **Bot calls `/auth/qr/verify`** → Backend verifies and creates token
9. **Frontend polls status** → Detects authentication success
10. **User is logged in** → Dashboard shows main application

## 📞 Support

For issues or questions:
- Check the troubleshooting section above
- Review backend logs for errors
- Ensure all environment variables are set correctly
- Verify Telegram bot token is valid

---

**Made with ❤️ by Second Brain AI Team**