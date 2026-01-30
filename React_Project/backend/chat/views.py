import os
import json
import uuid
import requests
from django.conf import settings
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ChatSession, ChatMessage
from .serializer import ChatSessionSerializer, ChatMessageSerializer

# Gemini API configuration
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"
GEMINI_API_KEY = getattr(settings, 'GEMINI_API_KEY', '')

class ChatAPI(APIView):
    """Main chat API endpoint for Recipe AI Boat"""
    
    def get(self, request):
        """Get all chat sessions for the user"""
        session_id = request.query_params.get('session_id')
        if session_id:
            try:
                session = ChatSession.objects.get(session_id=session_id)
                serializer = ChatSessionSerializer(session)
                return Response(serializer.data)
            except ChatSession.DoesNotExist:
                return Response({"error": "Session not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # Get all sessions
        sessions = ChatSession.objects.all()[:20]  # Limit to recent 20
        serializer = ChatSessionSerializer(sessions, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        """Send a message and get AI response"""
        user_message = request.data.get('message', '').strip()
        session_id = request.data.get('session_id')
        new_session = request.data.get('new_session', False)
        
        if not user_message:
            return Response({"error": "Message is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        # Get or create session
        if new_session or not session_id:
            session_id = str(uuid.uuid4())
            session = ChatSession.objects.create(
                session_id=session_id,
                title=user_message[:50] + ('...' if len(user_message) > 50 else '')
            )
        else:
            try:
                session = ChatSession.objects.get(session_id=session_id)
            except ChatSession.DoesNotExist:
                return Response({"error": "Session not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # Save user message
        user_msg = ChatMessage.objects.create(
            session=session,
            role='user',
            content=user_message
        )
        
        # Get AI response using Gemini
        ai_response = self.get_gemini_response(user_message, session)
        
        if ai_response is None:
            ai_response = "I'm sorry, I couldn't generate a response. Please try again."
        
        # Save AI response
        ai_msg = ChatMessage.objects.create(
            session=session,
            role='assistant',
            content=ai_response
        )
        
        # Update session timestamp
        session.save()
        
        return Response({
            "session_id": session.session_id,
            "user_message": ChatMessageSerializer(user_msg).data,
            "ai_message": ChatMessageSerializer(ai_msg).data,
            "session_title": session.title
        }, status=status.HTTP_200_OK)
    
    def get_gemini_response(self, user_message, session):
        """Get response from Gemini API"""
        if not GEMINI_API_KEY:
            # Return a mock response if no API key configured
            return self.get_mock_recipe_response(user_message)
        
        try:
            # Get conversation history for context
            recent_messages = ChatMessage.objects.filter(
                session=session
            ).order_by('-created_at')[:10]
            
            conversation_history = []
            for msg in reversed(recent_messages):
                if msg.role == 'user':
                    conversation_history.append({"role": "user", "parts": [{"text": msg.content}]})
                else:
                    conversation_history.append({"role": "model", "parts": [{"text": msg.content}]})
            
            # Build the system instruction for Gemini
            system_instruction = """You are Recipe AI Boat, an expert culinary AI assistant. Your role is to:
1. Help users with recipes, cooking tips, and meal planning
2. Provide detailed, helpful responses about food and cooking
3. Suggest ingredients, substitutions, and cooking techniques
4. Be friendly, knowledgeable, and enthusiastic about cooking
5. Format your responses clearly with headers, bullet points, and steps

If the user asks about recipes, provide complete details including:
- Ingredients list
- Step-by-step instructions
- Cooking time and servings
- Helpful tips and variations"""
            
            payload = {
                "contents": conversation_history,
                "system_instruction": {
                    "role": "user",
                    "parts": [{"text": system_instruction}]
                },
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 1000,
                    "topP": 0.95,
                    "topK": 40
                },
                "safetySettings": [
                    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"}
                ]
            }
            
            headers = {
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
                json=payload,
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'candidates' in data and len(data['candidates']) > 0:
                    candidate = data['candidates'][0]
                    if 'content' in candidate and 'parts' in candidate['content']:
                        return candidate['content']['parts'][0]['text']
                
                # Check for safety filters
                if 'promptFeedback' in data:
                    feedback = data['promptFeedback']
                    if 'blockReason' in feedback:
                        return "I couldn't generate a response due to content restrictions. Please try a different question about recipes or cooking."
            
            return self.get_mock_recipe_response(user_message)
            
        except Exception as e:
            print(f"Gemini API error: {e}")
            return self.get_mock_recipe_response(user_message)
    
    def get_mock_recipe_response(self, user_message):
        """Provide mock recipe responses for demo purposes"""
        user_message_lower = user_message.lower()
        
        # Food detection keywords - detect any food-related query
        food_keywords = [
            'dal', 'rice', 'biryani', 'pulao', 'pulav', 'pali', 'curry', 'sabzi',
            'chicken', 'paneer', 'panner', 'veg', 'vegetable', 'soup', 'salad', 'roti', 'chapati',
            'naan', 'paratha', 'dosa', 'idli', 'vada', 'upma', 'poha', 'halwa',
            'kheer', 'rasgulla', 'gulab', 'jamun', 'ice cream', 'cake', 'biscuit',
            'pasta', 'noodles', 'burger', 'pizza', 'sandwich', 'wrap', 'roll',
            'fish', 'mutton', 'egg', 'bacon', 'sausage', 'steak', 'kabob', 'kebab',
            'dal-rice', 'dal rice', 'rice dal', 'khichdi', 'khichadi',
            'butter chicken', 'chicken curry', 'paneer butter masala', 'panner butter masala', 'malai kofta',
            'sambar', 'rasam', 'dal makhani', 'dal tadka', 'mix veg', 'aloo gobi',
            'matar paneer', 'matar panner', 'palak paneer', 'palak panner', 'chole', 'chole bhature', 'poori', 'halwa',
            'matar', 'peas'
        ]
        
        # Check if the message contains any food-related keywords
        is_food_query = any(keyword in user_message_lower for keyword in food_keywords)
        
        # Recipe suggestion responses
        if any(word in user_message_lower for word in ['recipe', 'cook', 'make', 'prepare', 'dish', 'how to']):
            # Check for specific dish matches
            return self._get_specific_dish_response(user_message_lower)
        
        # If it's a food query, provide dish-specific response
        if is_food_query:
            return self._get_specific_dish_response(user_message_lower)
        
        # Check for greetings
        if any(word in user_message_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'hallo', 'hola']):
            return """👋 **Welcome to Recipe AI Boat!**

I'm your friendly AI cooking assistant. Here's what I can help you with:

🍳 **Recipe Recommendations** - Get personalized recipe ideas
🥗 **Ingredient Substitutions** - Find alternatives for missing ingredients
🔥 **Cooking Techniques** - Learn professional cooking methods
📅 **Meal Planning** - Plan your weekly meals
💡 **Kitchen Tips** - Get helpful cooking tips and tricks

**Quick Start Ideas:**
- "dal-rice recipe"
- "How to make biryani?"
- "Give me a healthy breakfast idea"

What would you like to cook today?"""
        
        # Check for healthy/diet queries
        if any(word in user_message_lower for word in ['healthy', 'diet', 'nutrition', 'calories', 'weight loss', 'low fat', 'dietary']):
            return """🥦 **Healthy Eating Tips**

Here are some great tips for nutritious meals:

1. **Fill Half Your Plate** with vegetables
2. **Choose Whole Grains** over refined grains
3. **Include Protein** in every meal
4. **Limit Added Sugars** and processed foods
5. **Stay Hydrated** with water

**Quick Healthy Meal Ideas:**
- Grilled chicken salad with quinoa
- Dal and rice with vegetables
- Baked salmon with roasted vegetables
- Overnight oats with fresh fruits

Would you like a specific healthy recipe?"""
        
        # Generic fallback - ask for clarification about food/cooking
        return f"""👨‍🍳 **I'd love to help you with cooking!**

I noticed you're asking about something. I can assist with:

🍛 **Indian Dishes** - Dal, Biryani, Pulao, Curries, and more
🍳 **International Cuisine** - Pasta, Noodles, Stir-fries
🥗 **Vegetarian Options** - Paneer, Veg dishes, Salads
🍰 **Desserts** - Halwa, Kheer, Sweets

**Just tell me what you'd like to cook!** For example:
- "dal-rice recipe"
- "How to make chicken curry?"
- "Give me a vegetarian pasta recipe"

What would you like to explore today?"""
    
    def _get_specific_dish_response(self, user_message):
        """Get response for specific dish queries"""
        
        # Dal and Rice combinations
        if any(word in user_message for word in ['dal-rice', 'dal rice', 'rice dal', 'dal and rice', 'dal chawal', 'dal rice combo']):
            return """## 🍛 Dal Rice (Dal Chawal)

**Description:** A classic Indian comfort meal with perfectly cooked lentils and aromatic basmati rice.

---

### 📊 Nutrition (per serving)
- **Calories:** 320 kcal
- **Protein:** 12g
- **Carbs:** 52g
- **Fat:** 8g

---

### 🛒 Ingredients

**For Dal:**
- 1 cup yellow lentils (toor dal or moong dal)
- 1 onion, chopped
- 2 tomatoes, chopped
- 2 green chilies
- 1 tsp turmeric
- 1 tsp cumin seeds
- 1 tsp mustard seeds
- 1 tsp red chili powder
- Salt to taste
- Fresh coriander leaves
- 2 tbsp oil/ghee
- 1/2 tsp garam masala

**For Rice:**
- 1 cup basmati rice
- 2 cups water
- Salt to taste
- 1 bay leaf
- 1 clove

---

### 👨‍🍳 Instructions

1. Wash rice and cook with water, salt, bay leaf, and clove
2. Cook until grains are separate
3. Wash dal and pressure cook with turmeric and salt (3-4 whistles)
4. Heat oil in a pan, add mustard seeds, cumin seeds
5. Add onions, green chilies, and sauté until golden
6. Add tomatoes, cook until soft
7. Add all spices and cooked dal
8. Simmer for 10-15 minutes
9. Garnish with coriander

---

**Serves:** 4 | **Prep Time:** 15 min | **Cook Time:** 30 min

*Tip: Add ghee on top for authentic taste!* 🥘"""
        
        # Dal Makhani
        if any(word in user_message for word in ['dal makhani', 'dal-makhani', 'creamy dal']):
            return """## 🍛 Dal Makhani

**Description:** Rich and creamy black lentil curry cooked overnight on slow fire, a Punjabi specialty!

---

### 📊 Nutrition (per serving)
- **Calories:** 380 kcal
- **Protein:** 14g
- **Carbs:** 48g
- **Fat:** 14g

---

### 🛒 Ingredients

- 1 cup whole black urad dal
- 1/4 cup red kidney beans (rajma)
- 1 large onion, finely chopped
- 4 tomatoes, pureed
- 4 tbsp butter
- 2 tbsp cream
- 1 tbsp ginger-garlic paste
- 1 tsp turmeric
- 2 tsp red chili powder
- 1 tsp garam masala
- Salt to taste
- Fresh coriander for garnish

---

### 👨‍🍳 Instructions

1. Soak urad dal and rajma overnight
2. Pressure cook with turmeric until very soft (5-6 whistles)
3. Heat butter in a pan, add cumin seeds
4. Sauté onions until golden brown
5. Add ginger-garlic paste, cook for 2 minutes
6. Add tomato puree, cook until oil separates
7. Add all spices and cooked dal
8. Simmer on low heat for 30-40 minutes
9. Stir in cream and butter
10. Garnish with coriander

---

**Serves:** 6 | **Prep Time:** 30 min (plus soaking) | **Cook Time:** 1 hour

*Serve with naan or rice!* 🍞"""
        
        # Chicken Curry
        if any(word in user_message for word in ['chicken curry', 'chicken', 'chicken dish']) and not any(word in user_message for word in ['butter', 'tandoori', 'grill', 'fried']):
            return """## 🍗 Chicken Curry

**Description:** Classic Indian chicken curry with tender pieces in a rich, spiced gravy.

---

### 📊 Nutrition (per serving)
- **Calories:** 280 kcal
- **Protein:** 32g
- **Carbs:** 8g
- **Fat:** 14g

---

### 🛒 Ingredients

- 500g chicken, pieces
- 2 onions, sliced
- 3 tomatoes, pureed
- 2 tbsp ginger-garlic paste
- 1 cup yogurt
- 2 tsp red chili powder
- 1 tsp turmeric
- 1 tsp garam masala
- 1 tsp coriander powder
- Salt to taste
- 3 tbsp oil
- Fresh coriander for garnish

---

### 👨‍🍳 Instructions

1. Marinate chicken with yogurt, turmeric, and salt for 30 minutes
2. Heat oil in a pan, add sliced onions and fry until golden
3. Add ginger-garlic paste, sauté for 2 minutes
4. Add tomato puree, cook until oil separates
5. Add all spices and marinated chicken
6. Cook on high heat for 5 minutes
7. Add 1 cup water, cover and simmer for 25-30 minutes
8. Garnish with fresh coriander

---

**Serves:** 4 | **Prep Time:** 40 min | **Cook Time:** 35 min

*Best served with roti or rice!* 🍛"""
        
        # Butter Chicken
        if any(word in user_message for word in ['butter chicken', 'murgh makhani']):
            return """## 🍗 Butter Chicken (Murgh Makhani)

**Description:** Rich and creamy tomato-based curry with tender chicken pieces, a North Indian favorite!

---

### 📊 Nutrition (per serving)
- **Calories:** 450 kcal
- **Protein:** 35g
- **Carbs:** 12g
- **Fat:** 28g

---

### 🛒 Ingredients

**For Marinade:**
- 500g chicken breast, cubed
- 1 cup yogurt
- 1 tbsp lemon juice
- 1 tsp red chili powder
- 1/2 tsp turmeric
- Salt to taste

**For Curry:**
- 4 tbsp butter
- 1 large onion, diced
- 2 tbsp ginger-garlic paste
- 4 tomatoes, pureed
- 1 cup heavy cream
- 1 tsp garam masala
- 1 tsp kasuri methi (dried fenugreek)
- Salt to taste
- Honey, optional

---

### 👨‍🍳 Instructions

1. Marinate chicken for 2+ hours
2. Grill or pan-fry marinated chicken until charred
3. Heat butter, sauté onion until soft
4. Add ginger-garlic paste, cook for 2 minutes
5. Add tomato puree, cook until oil separates
6. Add cream and spices
7. Add grilled chicken pieces
8. Simmer for 10 minutes
9. Finish with kasuri methi and honey

---

**Serves:** 4 | **Prep Time:** 2 hours | **Cook Time:** 30 min

*Served best with naan or jeera rice!* 🍞"""
        
        # Biryani
        if any(word in user_message for word in ['biryani', 'briyani', 'biriani']):
            return """## 🍚 Chicken Biryani

**Description:** Fragrant layered rice dish with spiced chicken, cooked in the traditional dum style!

---

### 📊 Nutrition (per serving)
- **Calories:** 380 kcal
- **Protein:** 25g
- **Carbs:** 45g
- **Fat:** 12g

---

### 🛒 Ingredients

**For Rice:**
- 2 cups basmati rice
- 4 cups water
- 1 bay leaf
- 4 cloves
- 4 green cardamom
- 1 cinnamon stick
- Salt to taste

**For Masala:**
- 500g chicken
- 2 onions, sliced
- 3 tomatoes, chopped
- 4 tbsp ginger-garlic paste
- 1 cup yogurt
- 2 tsp red chili powder
- 1 tsp turmeric
- 2 tsp biryani masala
- Fresh mint and coriander
- Saffron milk
- Ghee

---

### 👨‍🍳 Instructions

1. Partially cook rice (70%) with whole spices
2. Brown onions for garnish
3. Marinate chicken with yogurt and spices for 1 hour
4. Layer rice and chicken in pot
5. Add saffron milk, mint, coriander, and ghee
6. Seal pot with dough
7. Cook on dum (low heat) for 45 minutes
8. Mix gently before serving

---

**Serves:** 6 | **Prep Time:** 1.5 hours | **Cook Time:** 1 hour

*Serve with raita!* 🥒"""
        
        # Pulao / Pulaav
        if any(word in user_message for word in ['pulao', 'pulav', 'pali', 'pulaav', 'rice dish', 'rice recipe']):
            return """## 🍚 Vegetable Pulao

**Description:** Aromatic one-pot rice dish with mixed vegetables and Indian spices!

---

### 📊 Nutrition (per serving)
- **Calories:** 280 kcal
- **Protein:** 6g
- **Carbs:** 48g
- **Fat:** 8g

---

### 🛒 Ingredients

- 2 cups basmati rice
- 1 cup mixed vegetables (carrot, beans, peas, potato)
- 1 large onion, sliced
- 3 tbsp ginger-garlic paste
- 2 green chilies
- 1 cup yogurt
- 2 tsp red chili powder
- 1 tsp garam masala
- 1 tsp biryani masala
- Fresh mint and coriander
- 4 cups water
- 3 tbsp ghee
- Salt to taste

---

### 👨‍🍳 Instructions

1. Wash and soak rice for 30 minutes
2. Heat ghee, fry onions until golden
3. Add ginger-garlic paste and green chilies
4. Add vegetables and spices
5. Add yogurt, cook for 5 minutes
6. Add rice and water
7. Cook on high for 5 minutes, then low until done
8. Garnish with fried onions and mint

---

**Serves:** 4 | **Prep Time:** 45 min | **Cook Time:** 25 min

*Serve with raita or curry!* 🥗"""
        
        # Paneer dishes
        if any(word in user_message for word in ['paneer', 'panner']) and 'butter' in user_message:
            return """## 🧀 Paneer Butter Masala

**Description:** Creamy cottage cheese curry in a rich tomato-based gravy with butter!

---

### 📊 Nutrition (per serving)
- **Calories:** 380 kcal
- **Protein:** 15g
- **Carbs:** 14g
- **Fat:** 28g

---

### 🛒 Ingredients

- 250g paneer/panner, cubed
- 3 tomatoes, pureed
- 1 onion, chopped
- 4 tbsp butter
- 2 tbsp cream
- 1 tbsp ginger-garlic paste
- 1 tsp red chili powder
- 1/2 tsp turmeric
- 1 tsp garam masala
- 1 tsp kasuri methi
- Salt to taste
- Fresh coriander

---

### 👨‍🍳 Instructions

1. Sauté paneer/panner cubes in butter until golden
2. In another pan, heat butter
3. Sauté onion until soft
4. Add ginger-garlic paste, cook for 2 minutes
5. Add tomato puree, cook until oil separates
6. Add spices and cream
7. Add paneer/panner cubes
8. Simmer for 10 minutes
9. Finish with kasuri methi

---

**Serves:** 3 | **Prep Time:** 15 min | **Cook Time:** 25 min

*Best with naan or roti!* 🍞"""
        
        if any(word in user_message for word in ['paneer', 'panner']) and any(word in user_message for word in ['matar', 'peas']):
            return """## 🧀 Matar Paneer

**Description:** Cottage cheese with green peas curry in a spiced onion-tomato gravy!

---

### 📊 Nutrition (per serving)
- **Calories:** 320 kcal
- **Protein:** 16g
- **Carbs:** 18g
- **Fat:** 20g

---

### 🛒 Ingredients

- 250g paneer/panner, cubed
- 1 cup green peas (fresh or frozen)
- 2 onions, chopped
- 3 tomatoes, pureed
- 2 tbsp ginger-garlic paste
- 2 tsp red chili powder
- 1 tsp turmeric
- 1 tsp garam masala
- 1/2 cup yogurt
- Fresh coriander
- 3 tbsp oil
- Salt to taste

---

### 👨‍🍳 Instructions

1. Heat oil, add cumin seeds
2. Sauté onions until golden
3. Add ginger-garlic paste, cook for 2 minutes
4. Add tomato puree, cook until oil separates
5. Add spices and peas
6. Add a little water, cover and cook for 10 minutes
7. Add yogurt, stir well
8. Add paneer/panner cubes
9. Simmer for 5-7 minutes
10. Garnish with coriander

---

**Serves:** 4 | **Prep Time:** 15 min | **Cook Time:** 30 min

*Serve with roti, naan, or rice!* 🍛"""
        
        if any(word in user_message for word in ['paneer', 'panner']) and 'palak' in user_message:
            return """## 🧀 Palak Paneer

**Description:** Spinach curry with cottage cheese, a healthy and delicious North Indian dish!

---

### 📊 Nutrition (per serving)
- **Calories:** 280 kcal
- **Protein:** 14g
- **Carbs:** 12g
- **Fat:** 18g

---

### 🛒 Ingredients

- 250g paneer/panner, cubed
- 500g spinach leaves
- 2 onions, chopped
- 3 green chilies
- 1 tbsp ginger-garlic paste
- 1 tsp cumin seeds
- 1 tsp red chili powder
- 1/2 tsp turmeric
- 1 tsp garam masala
- 2 tbsp cream
- 3 tbsp oil/butter
- Salt to taste

---

### 👨‍🍳 Instructions

1. Blanch spinach and blend with green chilies
2. Heat oil, add cumin seeds
3. Sauté onion until golden
4. Add ginger-garlic paste
5. Add spinach puree and spices
6. Cook for 10 minutes
7. Add paneer/panner cubes and cream
8. Serve hot with roti

---

**Serves:** 4 | **Prep Time:** 20 min | **Cook Time:** 20 min

*Healthy and delicious!* 🥬"""
        
        if any(word in user_message for word in ['paneer', 'panner']):
            return """## 🧀 Kadai Paneer

**Description:** Dry curry with cottage cheese and bell peppers in a spicy onion-tomato masala!

---

### 📊 Nutrition (per serving)
- **Calories:** 300 kcal
- **Protein:** 14g
- **Carbs:** 15g
- **Fat:** 20g

---

### 🛒 Ingredients

- 250g paneer/panner, cubed
- 1 onion, cubed
- 1 capsicum, cubed
- 2 tomatoes, chopped
- 2 tbsp ginger-garlic paste
- 2 tsp red chili powder
- 1 tsp coriander powder
- 1 tsp garam masala
- 1 tsp kadai masala
- Fresh coriander
- 3 tbsp oil

---

### 👨‍🍳 Instructions

1. Fry paneer/panner cubes until golden
2. Heat oil, add cumin seeds
3. Sauté onion, capsicum until crisp-tender
4. Add ginger-garlic paste
5. Add tomatoes and spices
6. Add paneer/panner, toss for 5 minutes
7. Garnish with coriander

---

**Serves:** 3 | **Prep Time:** 15 min | **Cook Time:** 20 min

*Serve with paratha!* 🍞"""
        
        # Pasta
        if 'pasta' in user_message:
            return """## 🍝 Creamy Tomato Pasta

**Description:** Italian-style pasta in a rich tomato cream sauce with herbs and parmesan!

---

### 📊 Nutrition (per serving)
- **Calories:** 420 kcal
- **Protein:** 12g
- **Carbs:** 55g
- **Fat:** 16g

---

### 🛒 Ingredients

- 400g pasta of choice
- 4 cloves garlic, minced
- 3 tomatoes, pureed
- 2 tbsp tomato ketchup
- 1 cup heavy cream
- 1/2 cup parmesan cheese
- 1 tsp oregano
- 1 tsp red chili flakes
- Salt and pepper
- Fresh basil
- 3 tbsp olive oil

---

### 👨‍🍳 Instructions

1. Cook pasta in salted boiling water
2. Heat olive oil, sauté garlic until fragrant
3. Add tomato puree, cook for 5 minutes
4. Add ketchup, cream, and spices
5. Add cooked pasta, toss well
6. Top with parmesan and basil

---

**Serves:** 4 | **Cook Time:** 25 min

*Variation: Add grilled chicken or vegetables!*"""
        
        # Vegetarian/Veg dishes
        if any(word in user_message for word in ['vegetarian', 'veg', 'vegetable', 'sabzi']):
            if 'mix' in user_message or 'mixed' in user_message:
                return """## 🥗 Mix Vegetable Curry

**Description:** A healthy and colorful combination of seasonal vegetables in a spiced gravy!

---

### 📊 Nutrition (per serving)
- **Calories:** 180 kcal
- **Protein:** 5g
- **Carbs:** 25g
- **Fat:** 8g

---

### 🛒 Ingredients

- 1 cup mixed vegetables (carrot, beans, peas, potato, cauliflower)
- 1 onion, chopped
- 2 tomatoes, pureed
- 2 tbsp ginger-garlic paste
- 1 tsp cumin seeds
- 1 tsp turmeric
- 2 tsp red chili powder
- 1 tsp garam masala
- 1/2 cup yogurt
- Fresh coriander
- 3 tbsp oil

---

### 👨‍🍳 Instructions

1. Cut all vegetables into uniform pieces
2. Heat oil, add cumin seeds
3. Sauté onion until golden
4. Add ginger-garlic paste
5. Add vegetables and spices
6. Add yogurt, coat well
7. Add 1 cup water, cover and cook
8. Garnish with coriander

---

**Serves:** 4 | **Prep Time:** 20 min | **Cook Time:** 25 min

*Served with roti or rice!* 🍛"""
            
            elif 'aloo' in user_message and ('gobi' in user_message or 'potato' in user_message):
                return """## 🥔 Aloo Gobi

**Description:** Classic Indian dry curry with potatoes and cauliflower, seasoned with traditional spices!

---

### 📊 Nutrition (per serving)
- **Calories:** 220 kcal
- **Protein:** 5g
- **Carbs:** 32g
- **Fat:** 9g

---

### 🛒 Ingredients

- 2 potatoes, cubed
- 1 cauliflower, florets
- 1 onion, sliced
- 2 tomatoes, chopped
- 2 green chilies
- 1 tbsp ginger-garlic paste
- 1 tsp cumin seeds
- 1 tsp turmeric
- 2 tsp red chili powder
- 1 tsp coriander powder
- Fresh coriander
- 3 tbsp oil

---

### 👨‍🍳 Instructions

1. Heat oil, add cumin seeds
2. Sauté onion until golden
3. Add ginger-garlic paste
4. Add potatoes, cauliflower, and spices
5. Cover and cook on medium heat
6. Add tomatoes, cook until vegetables are tender
7. Garnish with coriander

---

**Serves:** 4 | **Prep Time:** 15 min | **Cook Time:** 25 min

*Serve with roti!* 🍞"""
            
            elif 'aloo' in user_message:
                return """## 🥔 Aloo Curry (Potato Curry)

**Description:** Simple and delicious potato curry in a tangy onion-tomato gravy!

---

### 📊 Nutrition (per serving)
- **Calories:** 240 kcal
- **Protein:** 5g
- **Carbs:** 35g
- **Fat:** 9g

---

### 🛒 Ingredients

- 4 potatoes, cubed
- 1 onion, chopped
- 3 tomatoes, pureed
- 2 tbsp ginger-garlic paste
- 1 tsp cumin seeds
- 1 tsp turmeric
- 2 tsp red chili powder
- 1 tsp garam masala
- Fresh coriander
- 3 tbsp oil

---

### 👨‍🍳 Instructions

1. Heat oil, add cumin seeds
2. Sauté onion until golden
3. Add ginger-garlic paste
4. Add potatoes and spices
5. Add tomato puree
6. Cover and cook until potatoes are soft
7. Garnish with coriander

---

**Serves:** 4 | **Prep Time:** 15 min | **Cook Time:** 25 min

*Serve with puri or rice!* 🍛"""
            
            else:
                return """## 🥗 Healthy Vegetable Stir Fry

**Description:** Quick and healthy stir-fried vegetables with soy sauce and Asian flavors!

---

### 📊 Nutrition (per serving)
- **Calories:** 150 kcal
- **Protein:** 4g
- **Carbs:** 18g
- **Fat:** 7g

---

### 🛒 Ingredients

- 2 cups mixed vegetables (broccoli, bell peppers, carrots, snap peas)
- 3 cloves garlic, minced
- 1 inch ginger, sliced
- 2 tbsp soy sauce
- 1 tbsp oyster sauce (optional)
- 1 tsp sesame oil
- 1 tsp red chili flakes
- Salt to taste
- 2 tbsp oil

---

### 👨‍🍳 Instructions

1. Cut vegetables into bite-sized pieces
2. Heat oil in a wok
3. Add garlic and ginger, stir for 30 seconds
4. Add vegetables, stir-fry on high heat
5. Add sauces and seasonings
6. Cook for 5-7 minutes until crisp-tender
7. Serve hot

---

**Serves:** 3 | **Prep Time:** 15 min | **Cook Time:** 10 min

*Serve with noodles or rice!* 🍜"""
        
        # Soups
        if 'soup' in user_message:
            return """## 🥣 Tomato Soup

**Description:** Warm and comforting homemade tomato soup with cream and herbs!

---

### 📊 Nutrition (per serving)
- **Calories:** 120 kcal
- **Protein:** 3g
- **Carbs:** 18g
- **Fat:** 5g

---

### 🛒 Ingredients

- 6 tomatoes, chopped
- 1 onion, chopped
- 4 cloves garlic
- 1 inch ginger
- 2 cups vegetable stock
- 1/2 cup cream
- 1 tsp sugar
- Salt and pepper
- Fresh basil
- Croutons for garnish

---

### 👨‍🍳 Instructions

1. Sauté onion, garlic, ginger
2. Add tomatoes, cook for 5 minutes
3. Add stock, simmer for 20 minutes
4. Blend until smooth
5. Return to heat, add cream
6. Season with sugar, salt, pepper
7. Serve with croutons

---

**Serves:** 4 | **Prep Time:** 10 min | **Cook Time:** 30 min

*Perfect for cold days!*"""
        
        # Chapati/Roti
        if any(word in user_message for word in ['chapati', 'roti', 'flatbread', 'bread']):
            return """## 🍞 Soft Chapati/Roti

**Description:** Classic Indian unleavened flatbread, perfect with any curry!

---

### 📊 Nutrition (per serving)
- **Calories:** 120 kcal
- **Protein:** 3g
- **Carbs:** 22g
- **Fat:** 2g

---

### 🛒 Ingredients

- 2 cups whole wheat flour
- 1 cup water (warm)
- 1/2 tsp salt
- 1 tbsp oil
- Extra flour for rolling
- Ghee for brushing

---

### 👨‍🍳 Instructions

1. Mix flour, salt, oil
2. Add water gradually, knead to soft dough
3. Rest for 15 minutes
4. Divide into balls
5. Roll each ball into thin circle
6. Cook on hot tawa until bubbles form
7. Flip and cook both sides
8. Brush with ghee

---

**Makes:** 8-10 rotis | **Prep Time:** 20 min | **Cook Time:** 15 min

*Serve with any curry!* 🥘"""
        
        # Default - ask for clarification or show dish suggestions
        # Check for broad categories and show 3 dish suggestions
        if 'chicken' in user_message:
            return """## 🍗 Chicken Dish Suggestions

Here are 3 delicious chicken recipes you can try:

---

### 1. 🍗 Chicken Curry
**Description:** Classic Indian chicken curry with tender pieces in a rich, spiced gravy.
- **Calories:** 280 kcal | **Prep:** 40 min | **Cook:** 35 min
- [View Full Recipe](#)

### 2. 🍗 Butter Chicken
**Description:** Rich and creamy tomato-based curry with tender chicken pieces.
- **Calories:** 450 kcal | **Prep:** 2 hours | **Cook:** 30 min
- [View Full Recipe](#)

### 3. 🍚 Chicken Biryani
**Description:** Fragrant layered rice dish with spiced chicken, cooked in dum style.
- **Calories:** 380 kcal | **Prep:** 1.5 hours | **Cook:** 1 hour
- [View Full Recipe](#)

---

Just ask for any specific recipe to get the full details with ingredients and instructions!"""
        
        if any(word in user_message for word in ['paneer', 'panner']):
            return """## 🧀 Paneer Dish Suggestions

Here are 3 delicious paneer recipes you can try:

---

### 1. 🧀 Paneer Butter Masala
**Description:** Creamy cottage cheese curry in a rich tomato-based gravy with butter.
- **Calories:** 380 kcal | **Prep:** 15 min | **Cook:** 25 min
- [View Full Recipe](#)

### 2. 🧀 Matar Paneer
**Description:** Cottage cheese with green peas curry in a spiced onion-tomato gravy.
- **Calories:** 320 kcal | **Prep:** 15 min | **Cook:** 30 min
- [View Full Recipe](#)

### 3. 🧀 Palak Paneer
**Description:** Spinach curry with cottage cheese, a healthy and delicious dish.
- **Calories:** 280 kcal | **Prep:** 20 min | **Cook:** 20 min
- [View Full Recipe](#)

---

Just ask for any specific recipe to get the full details with ingredients and instructions!"""
        
        if any(word in user_message for word in ['vegetarian', 'veg', 'vegetable', 'sabzi']):
            return """## 🥗 Vegetarian Dish Suggestions

Here are 3 delicious vegetarian recipes you can try:

---

### 1. 🥗 Mix Vegetable Curry
**Description:** A healthy and colorful combination of seasonal vegetables in a spiced gravy.
- **Calories:** 180 kcal | **Prep:** 20 min | **Cook:** 25 min
- [View Full Recipe](#)

### 2. 🥔 Aloo Gobi
**Description:** Classic Indian dry curry with potatoes and cauliflower.
- **Calories:** 220 kcal | **Prep:** 15 min | **Cook:** 25 min
- [View Full Recipe](#)

### 3. 🥗 Healthy Vegetable Stir Fry
**Description:** Quick and healthy stir-fried vegetables with soy sauce.
- **Calories:** 150 kcal | **Prep:** 15 min | **Cook:** 10 min
- [View Full Recipe](#)

---

Just ask for any specific recipe to get the full details with ingredients and instructions!"""
        
        if 'dal' in user_message or 'lentil' in user_message:
            return """## 🍛 Dal/Lentil Dish Suggestions

Here are 3 delicious dal recipes you can try:

---

### 1. 🍛 Dal Rice (Dal Chawal)
**Description:** Classic Indian comfort meal with perfectly cooked lentils and rice.
- **Calories:** 320 kcal | **Prep:** 15 min | **Cook:** 30 min
- [View Full Recipe](#)

### 2. 🍛 Dal Makhani
**Description:** Rich and creamy black lentil curry, a Punjabi specialty.
- **Calories:** 380 kcal | **Prep:** 30 min | **Cook:** 1 hour
- [View Full Recipe](#)

### 3. 🍚 Vegetable Pulao
**Description:** Aromatic one-pot rice dish with mixed vegetables and spices.
- **Calories:** 280 kcal | **Prep:** 45 min | **Cook:** 25 min
- [View Full Recipe](#)

---

Just ask for any specific recipe to get the full details with ingredients and instructions!"""
        
        if 'rice' in user_message:
            return """## 🍚 Rice Dish Suggestions

Here are 3 delicious rice recipes you can try:

---

### 1. 🍚 Chicken Biryani
**Description:** Fragrant layered rice dish with spiced chicken in dum style.
- **Calories:** 380 kcal | **Prep:** 1.5 hours | **Cook:** 1 hour
- [View Full Recipe](#)

### 2. 🍚 Vegetable Pulao
**Description:** Aromatic one-pot rice dish with mixed vegetables and Indian spices.
- **Calories:** 280 kcal | **Prep:** 45 min | **Cook:** 25 min
- [View Full Recipe](#)

### 3. 🍛 Dal Rice (Dal Chawal)
**Description:** Classic Indian comfort meal with lentils and basmati rice.
- **Calories:** 320 kcal | **Prep:** 15 min | **Cook:** 30 min
- [View Full Recipe](#)

---

Just ask for any specific recipe to get the full details with ingredients and instructions!"""
        
        return f"""👨‍🍳 **I'd love to help with that recipe!**

I can provide detailed recipes for many dishes. Could you be more specific?

**Popular categories:**
- 🍛 **Dal & Rice** - Dal Makhani, Dal Tadka, Khichdi
- 🍗 **Chicken** - Curry, Butter Chicken, Biryani
- 🧀 **Paneer** - Butter Masala, Kadai Paneer, Palak Paneer
- 🍚 **Rice** - Pulao, Biryani, Fried Rice
- 🍝 **Pasta** - Tomato, Creamy, Arrabbiata
- 🥗 **Vegetables** - Mixed Veg, Aloo Gobi

**Just tell me what you'd like to cook!**
"""


class DeleteSessionAPI(APIView):
    """Delete a chat session"""
    
    def delete(self, request, session_id):
        try:
            session = ChatSession.objects.get(session_id=session_id)
            session.delete()
            return Response({"message": "Session deleted successfully"}, status=status.HTTP_200_OK)
        except ChatSession.DoesNotExist:
            return Response({"error": "Session not found"}, status=status.HTTP_404_NOT_FOUND)

