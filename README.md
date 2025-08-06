# Advanced-Multi-Agent-Workout-App


# 💪 Personal Fitness Tool

A smart and personalized fitness assistant that helps users calculate their required macros based on personal details and offers AI-powered guidance on fitness-related queries. Built using modern AI tools and web technologies, the tool ensures a smooth user experience with accurate, contextual responses and persistent memory.

![Website Screenshot](snippets/website/website_page-0001.jpg)
![Website Screenshot](snippets/website/website_page-0002.jpg)

---

## 🚀 Features

- 🔢 **Macro Calculator**  
  Get personalized macronutrient recommendations (Protein, Carbs, Fats, Calories) based on your:
  - Age
  - Height
  - Weight
  - Gender
  - Activity level
  - Fitness goals (e.g., gain muscle, lose fat, maintain)

- 🧠 **AI-Powered Fitness Assistant**  
  Ask any fitness-related question or give it specific notes about your preferences/goals, and receive responses tailored to you.

- 📝 **Contextual Notes Input**  
  Provide your own key points (injuries, dietary restrictions, preferences), and the AI will consider them in every response.

- 📊 **Persistent Memory with Astra Vector DB**  
  Your conversations and notes are stored intelligently to maintain context over time using Astra DB vector search.

---

## 🛠️ Tech Stack

| Tool/Library     | Purpose                                    |
|------------------|--------------------------------------------|
| **Python**        | Backend development                        |
| **Streamlit**     | Frontend interface                         |
| **Langflow**      | LLM workflow orchestration                 |
| **Astra Vector DB** | Vector-based memory for persistent context |
| **OpenAI API**    | Natural language responses (GPT models)    |
| *(Optional)*      | Replaceable with other LLM APIs (e.g., Claude, Mistral, etc.) |

---

## 🧑‍💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/personal-fitness-tool.git
cd personal-fitness-tool
```

### 2. Create and Activate Virtual Environment (Optional)

```bash
python -m venv venv
source venv/bin/activate  # For Unix
venv\Scripts\activate     # For Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory and add the following:

```env
OPENAI_API_KEY=your_openai_api_key
ASTRA_DB_API_KEY=your_astra_api_key
ASTRA_DB_ID=your_astra_db_id
```

*(You can also include credentials for other models if integrating alternatives to OpenAI.)*

### 5. Run the App

```bash
streamlit run app.py
```

---

## 🧪 Usage

1. Enter your personal details to get recommended macros.
2. Add any specific notes about your fitness journey.
3. Ask the assistant anything related to workouts, nutrition, supplements, and more.
4. Enjoy a customized, smart fitness experience!

---

![Website Screenshot](snippets/LangflowAskAI.PNG)
![Website Screenshot](snippets/AstroDB.PNG)

