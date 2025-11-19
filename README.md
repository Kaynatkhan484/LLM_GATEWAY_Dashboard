# LLM Gateway Dashboard

## Overview
LLM Gateway Dashboard is a full-stack web application that allows users to interact with multiple large language models (LLMs) via a unified interface. It provides real-time inference, caching, and rate-limiting to ensure smooth performance.

## Features
- Select from installed LLM models dynamically.
- Enter prompts and get responses in real-time.
- Caching to avoid repeated computation for the same prompt.
- Rate-limiting per IP to prevent abuse.
- Styled frontend with React, Tailwind CSS, and Framer Motion.

## Tech Stack
- **Backend:** FastAPI, Redis (for caching and rate limiting), Ollama CLI for LLM inference
- **Frontend:** React, Tailwind CSS, Framer Motion
- **Deployment:** Local setup (can be extended to cloud)

## Setup Instructions

### Backend
1. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the FastAPI server:

bash
Copy code
python main.py
Backend runs on: http://127.0.0.1:8000

Frontend
Navigate to frontend folder:

bash
Copy code
cd frontend
Install dependencies:

bash
Copy code
npm install
Run the frontend:

bash
Copy code
npm run dev
Frontend runs on: http://localhost:5173

Using the App
Open frontend URL in browser.
Select a model from the dropdown.
Enter your prompt in the textbox.
Click Run Inference.
View the model’s response below.

Example
Prompt: Seasons in India
Response:
India has a diverse climate with varying seasons...
