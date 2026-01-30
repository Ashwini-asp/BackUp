# API Fix Plan

## Issues Identified
1. **Login API returns user data but no token** - Frontend expects `res.data.token` but backend returns user data without token
2. **Missing registration endpoint** - No way for users to register/create accounts
3. **Inconsistent response formats** - Some endpoints return different structures

## Tasks to Complete

### Phase 1: Backend Fixes
- [x] 1.1 Update LoginAPI to generate and return authentication token
- [x] 1.2 Create UserRegistrationAPI endpoint for user signup
- [x] 1.3 Update user/urls.py to add registration endpoint
- [ ] 1.4 Ensure consistent response formats across all endpoints

### Phase 2: Frontend Updates
- [x] 2.1 Update register.html to use new registration endpoint
- [ ] 2.2 Update login.html to handle new response format (if needed)

### Phase 3: Testing
- [ ] 3.1 Test login flow
- [ ] 3.2 Test registration flow
- [ ] 3.3 Verify all API endpoints work correctly

## Changes Made

### backend/user/views.py
- Added `import secrets` for token generation
- Created `UserRegistrationAPI` class for user signup
- Updated `LoginAPI` to return token in response

### backend/user/urls.py
- Added `UserRegistrationAPI` import
- Added registration endpoint path `path("register/", UserRegistrationAPI.as_view())`

### frontend/register.html
- Updated API endpoint from `/user/` to `/user/register/`

## Status: Backend Complete, Testing Pending
