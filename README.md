# podcast-generation
AI pipeline that converts PDFs into podcast-style audio. Extracts text using PyMuPDF, cleans and restructures it with Gemini, turns it into a natural two-person conversation, enhances the flow, and generates high-quality speech using Eleven Labs TTS. Ideal for educational audio creation.

🚀 Features
✅ 1. Smart Text Cleaning

Removes bullets, numbering, page markers

Normalizes spacing and punctuation

Prepares raw text for high-quality conversation generation

✅ 2. AI-Generated Podcast Conversation

Converts cleaned text into a podcast-style discussion

Two professional male speakers

Natural, structured, easy-to-follow dialogue

No professor–student tone

No casual friend-like chatting

Perfect for audio generation or educational content

✅ 3. Supports Multiple LLMs

Works with Google Gemini API

Easy to extend to OpenAI, Claude, or others

✅ 4. Clean Code Architecture

clean_text() → preprocesses the document

generate_conversation() → creates podcast conversation

Easy to integrate into any pipeline

🧠 How It Works

Upload or extract raw text

Run clean_text() → removes noise and formats it

Send cleaned text to generate_conversation()

Gemini generates a structured back-and-forth podcast

Output can be converted to audio using any TTS system

🔧 Example Prompt Used for Conversation
Create a realistic, educational conversation 
between:
- Person 1: a professional male speaker
- Person 2: another professional male speaker

Base it entirely on the following text:
{cleaned_text}

The conversation should sound natural, easy to follow,
and educational — like a podcast discussion.

📁 Project Structure
project/
│
├── text_processing/
│   ├── text_extractor.py
│   ├── text_cleaner.py
│
├── conversation/
│   ├── conversation_generator.py
│   ├── conversation_enhancer.py
│
├── audio/
│   ├── audio_generator.py
│
├── app.py
└── README.md

📦 Installation
pip install -r requirements.txt

🔑 Environment Variables

Create a .env file:

GEMINI_API_KEY=your_key_here

▶️ Run the App
streamlit run app.py

🛠 Future Enhancements

Add voice-selection UI

Multi-speaker modulation (TTS)

Export podcast as MP3

Improve conversation flow with memory modeling

🤝 Contributing

Contributions, issues, and feature requests are welcome!
