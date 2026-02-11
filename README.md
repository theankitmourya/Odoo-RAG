# Odoo AI Assistant  
**OCR + Image/PDF Chatbot using FastAPI, RAG & LLMs**

An **Odoo 16 application** that allows users to **upload images or PDFs and ask questions about them directly from the Odoo UI**.  
The system performs **OCR**, stores content in a **vector database**, and answers queries using **LLMs** via a **FastAPI AI gateway**.

---

## Features

-  Upload **Images / PDFs** from Odoo UI  
-  OCR extraction from documents  
-  Vector search using **Qdrant**  
-  Chat with uploaded documents  
-  FastAPI backend for AI processing  
-  Secure internal communication between Odoo & FastAPI  
-  Fully Dockerized setup  

---

## Architecture

User (Odoo UI)
│
│ Upload Image / Ask Question
▼
Odoo AI Assistant (Custom Module)
│
│ Internal REST Call
▼
FastAPI AI Gateway
├── OCR (Image / PDF)
├── Embeddings
├── Qdrant (Vector DB)
├── Redis (optional cache)
└── LLM (Groq / OpenAI)

yaml
Copy code

---

## Folder Structure

odoo_ai_odoo_first_final/
│
├── ai_service/ # FastAPI backend
│ ├── main.py
│ ├── ingestion.py
│ ├── retrieval.py
│ ├── generation.py
│ ├── ocr.py
│ ├── reranking.py
│ ├── qdrant_client_singleton.py
│ ├── requirements.txt
│ └── .env
│
├── addons/
│ └── odoo_ai_assistant/ # Odoo custom module
│ ├── models/
│ │ ├── init.py
│ │ ├── ai_chat.py
│ │ └── attachment_hook.py
│ │
│ ├── views/
│ │ ├── ai_chat_menu.xml
│ │ └── ai_chat_view.xml
│ │
│ ├── init.py
│ └── manifest.py
│
├── docker-compose-odoo.yml # Odoo + PostgreSQL
├── docker-compose-ai.yml # FastAPI + Qdrant + Redis
└── README.md

yaml
Copy code

---

## Tech Stack

- **Odoo 16 (Community Edition)**
- **FastAPI**
- **Python**
- **OCR** (Tesseract / PaddleOCR)
- **Vector DB**: Qdrant
- **LLM**: Groq / OpenAI
- **Docker & Docker Compose**

---

## Prerequisites

- Docker  
- Docker Compose  
- Git  

---

##  How to Run the Project

###  Clone the Repository

```bash

#Configure Environment Variables
Create a .env file inside ai_service/:

env
Copy code
GROQ_API_KEY=your_groq_api_key_here
(Use OpenAI key if applicable)

#Start AI Backend (FastAPI + Qdrant + Redis)
bash
Copy code
docker compose -f docker-compose-ai.yml up -d
Services:

FastAPI → http://localhost:8000

Qdrant → http://localhost:6333

Redis → localhost:6379

#Start Odoo 16
bash
Copy code
docker compose -f docker-compose-odoo.yml up -d
Open in browser:

arduino
Copy code
http://localhost:8069
# Initial Odoo Setup
Create database

Login as Administrator

Enable Developer Mode

#Install the Module
Go to Apps

Click Update Apps List

Search Odoo AI Assistant

Click Install (or Upgrade)

# Use the AI Chatbot 
Click 9-dot App Switcher

Open AI

Click AI Chat

Upload image or PDF

Ask questions like:

kotlin
Copy code
What is written in this document?
#Example Use Case
Upload an invoice image

Ask:

What is the total amount on this invoice?

AI responds directly inside Odoo

# Security Notes
FastAPI endpoints are internal

Protected via custom headers

Not publicly exposed
```

