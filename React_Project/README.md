# Recipe AI Boat - ChatGPT-like AI Chat Interface

This is a full-stack recipe application with AI chat capabilities powered by Gemini AI.

## Features
- 🤖 **AI Chat Interface** - ChatGPT-like interface for recipe recommendations
- 📝 **Recipe Management** - Add, edit, and manage recipes
- 👥 **User Management** - Customer and user administration
- 📅 **Meal Planning** - Plan and organize meals
- 💾 **Chat History** - Conversations saved to database

## Quick Start

### 1. Start the Django Backend Server
```bash
cd /home/labuser/Downloads/React_Project/backend
source venv/bin/activate
python manage.py runserver
```

The API will be available at: **http://127.0.0.1:8000**

### 2. Start the Frontend Server (New Terminal)
```bash
cd /home/labuser/Downloads/React_Project/frontend
python -m http.server 8080
```

The frontend will be available at: **http://127.0.0.1:8080**

### 3. Access the Application
1. Open browser to **http://127.0.0.1:8080**
2. Login with your credentials (or register at `register.html`)
3. Click **AI Chat** in the navigation to use the chat interface

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/chat/` | GET | List all chat sessions |
| `/chat/` | POST | Send a message and get AI response |
| `/chat/<session_id>/` | DELETE | Delete a chat session |
| `/user/login/` | POST | User login |
| `/recipe/` | GET/POST | List/create recipes |
| `/plan/` | GET/POST | List/create meal plans |
| `/customer/` | GET/POST | List/create customers |

---

## Configure Gemini AI (Optional)

To enable real AI responses instead of mock responses:

1. Get a free API key from: https://aistudio.google.com/app/apikey
2. Edit `backend/restapi/settings.py`
3. Add your API key:
```python
GEMINI_API_KEY = "your-api-key-here"
```

Without an API key, the chat uses pre-configured mock responses for demo purposes.

---

## Project Structure

```
React_Project/
├── backend/
│   ├── chat/          # Chat AI app
│   ├── customer/      # Customer management
│   ├── user/          # User authentication
│   ├── plan/          # Meal planning
│   ├── recipe/        # Recipe management
│   └── restapi/       # Django settings
└── frontend/
    ├── index.html     # Dashboard
    ├── chat.html      # AI Chat interface ⭐ NEW
    ├── recipe.html    # Recipe management
    ├── plan.html      # Meal planning
    ├── login.html     # Login page
    ├── register.html  # Registration
    ├── app.js         # AngularJS controllers
    └── styles.css     # Global styles
```

---

## Tech Stack

- **Backend:** Django 6.0, Django REST Framework
- **Frontend:** HTML, CSS, AngularJS 1.8
- **Database:** SQLite (default)
- **AI:** Google Gemini API (optional) / Mock responses (default)
- **Styling:** Custom Ocean/AI themed CSS

