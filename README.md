# Rizzlord AI 👑

Your personal AI wingman. Never send a dry text again! 

Rizzlord AI is a modern web application built with a **Streamlit** frontend and powered by **NVIDIA's Llama-4 Maverick** model. It expertly analyzes conversations to detect moods, filters out cringe, and crafts naturally confident text responses, along with clever, customized pickup lines.

## ✨ Features

- **💬 Text Chat Analysis & Response Strategy**: Paste a message from your crush, define both of your "vibes" (personalities), and let the AI detect the mood and generate a perfectly tailored, non-desperate response.
- **🛡️ Anti-Cringe Filter**: Every generated reply passes through an AI validation layer to rewrite anything that sounds unnatural or desperate before you see it.
- **💘 Clever Pickup Line Generator**: Need an icebreaker? Enter your crush's major, interest, or hobby (e.g., "C programming", "the gym") and automatically generate three witty, punny pickup lines to get their attention.
- **💻 Pro Dark Mode UI**: A beautiful, premium Glassmorphism gradient frontend aesthetic.

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/leninrockerzz/rizzlord-ai.git
   cd rizzlord-ai
   ```

2. **Install dependencies:**
   Make sure you have Python installed, then install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup (Optional):**
   The project connects to the NVIDIA API. You can set your own API key in a `.env` file at the root of the project:
   ```env
   NVIDIA_API_KEY=your_nvidia_api_key_here
   ```
   *(If not provided, the default backend fallback key will be used, though having your own is recommended).*

4. **Launch the Application:**
   Run the Streamlit frontend. It natively imports the backend service functions!
   ```bash
   streamlit run streamlit_app.py
   ```
   Head over to `http://localhost:8501` in your browser.

## 📁 Project Structure

* `main.py` - Original FastAPI server routes (for if/when you want to deploy as an API).
* `streamlit_app.py` - The beautiful, modular Streamlit frontend interface.
* `services/` - The core logic engine:
  * `llm.py` - Hooks into the NVIDIA Llama-4 API.
  * `rizz_generator.py` - The primary prompt engineering and rizz logic base.
  * `cringe_filter.py` - Safety net for making sure responses sound natural.
  * `mood_detector.py` - Analyzes incoming texts to interpret "Bored", "Interested", "Dry", or "Neutral" moods.
  * `vision.py` - OCR logic base using `EasyOCR`.

## 🛠️ Built With
* Python
* Streamlit
* FastAPI
* NVIDIA API (Llama-4)
