# Chat System Fix Plan

## Issues Identified
1. **System Prompt Issue**: System prompt was incorrectly added to conversation history as a user message
2. **API Format**: Conversation history format needed correction for Gemini API
3. **AngularJS $sce Error**: HTML content was not being trusted properly, causing `$sce:unsafe` errors
4. **HTML Escaping Issue**: The angle brackets in the formatMessage function were not properly escaped
5. **Mock Response Logic Issue**: Food-related queries like "dal-rice" fall through to generic welcome message instead of providing actual recipes

## Tasks Completed
- [x] Analyze codebase and identify issues
- [x] Create fix plan
- [x] Fix conversation history format in get_gemini_response() - backend/chat/views.py
- [x] Add system_instruction to Gemini API payload
- [x] Verify Django backend check passes
- [x] Fix AngularJS $sce unsafe HTML error:
  - Added 'ngSanitize' module to Angular app
  - Added angular-sanitize.min.js script to chat.html
  - Added $sce service to ChatCtrl controller
  - Updated formatMessage() to use $sce.trustAsHtml()
  - Fixed HTML escaping to properly escape angle brackets using < and >
- [x] Complete rewrite of frontend/app.js with correct HTML entity escaping

## Current Task
- [x] Enhance mock recipe response logic for food-related queries (COMPLETED)
  - Add detection for Indian food terms (dal, rice, biryani, pulao, curry, etc.)
  - Add dish-specific responses for common Indian dishes
  - Improve fallback for food-related queries

## Changes Made:

### backend/chat/views.py:
1. Removed incorrect system prompt insertion into conversation history
2. Added `system_instruction` field to Gemini API payload
3. Fixed payload to use `conversation_history` directly

### frontend/app.js:
1. Added 'ngSanitize' to Angular module dependencies
2. Added $sce service to ChatCtrl controller
3. Updated formatMessage() to return $sce.trustAsHtml(formatted)
4. Fixed HTML escaping - now uses `<` and `>` for angle brackets
5. Removed orphan `6` character in RecipeCtrl controller

### frontend/chat.html:
1. Added angular-sanitize.min.js script

## To Test:
1. Start the Django server: `cd /home/labuser/Downloads/React_Project/backend && python manage.py runserver`
2. Open chat.html in a browser
3. Login and test sending a message to the chat bot
4. The $sce:unsafe error should be resolved and messages should display properly

## Notes:
- The bot uses mock responses when GEMINI_API_KEY is not configured
- To enable real AI responses, add your Gemini API key to settings.py
- The API key has been configured but needs to be replaced with a valid key from https://aistudio.google.com/app/apikey

