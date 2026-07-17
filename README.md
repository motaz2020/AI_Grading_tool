# 🎓 AI Grading Tool

> AI-powered automated grading platform for British IGCSE exam papers, combining OCR, document understanding, and LLM-based evaluation to transform scanned PDF exams into structured, standards-compliant grading reports through a production-style FastAPI service.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688)
![Mistral OCR](https://img.shields.io/badge/Mistral-OCR-orange)
![Cohere](https://img.shields.io/badge/Cohere-Command_R+-purple)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

# Overview

AI Grading Tool is an intelligent document understanding system that automatically grades British IGCSE exam answers from scanned PDF papers.

The system performs OCR, extracts the question and student answer, evaluates the response using Large Language Models following IGCSE marking criteria, and returns a structured JSON response ready for downstream applications.

The project follows a modular Service–Provider architecture that cleanly separates business logic from AI model integrations, making it easy to extend or replace providers.

---

# Features

- AI-powered grading of IGCSE exam papers
- OCR for scanned PDF documents
- Automatic question detection
- Student answer extraction
- LLM-based grading
- Structured JSON responses
- FastAPI REST API
- Provider abstraction layer
- Pydantic validation
- Easy AI provider replacement
- Modular service architecture
- Interactive Swagger documentation

---

# System Architecture

```
              PDF Upload
                   │
                   ▼
        ┌──────────────────┐
        │   FastAPI API    │
        └────────┬─────────┘
                 ▼
        ┌──────────────────┐
        │   OCR Service    │
        └────────┬─────────┘
                 ▼
        ┌──────────────────┐
        │ Mistral OCR API  │
        └────────┬─────────┘
                 ▼
        Raw Markdown Text
                 │
                 ▼
        ┌──────────────────┐
        │Extraction Service│
        └────────┬─────────┘
                 ▼
 Question + Student Answer
                 │
                 ▼
        ┌──────────────────┐
        │ Grading Service  │
        └────────┬─────────┘
                 ▼
        Cohere Command R+
                 │
                 ▼
       Structured JSON Result
```

---

# Processing Pipeline

The grading workflow consists of **4 sequential AI stages**:

| Stage | Model | Output |
|--------|--------|--------|
| OCR | Mistral OCR | Markdown text |
| Extraction | Mistral Small | Question + Student Answer |
| Grading | Cohere Command R+ | Score + Feedback |
| Validation | Pydantic | Structured JSON |

---

# AI Models

| Task | Model |
|------|------|
| OCR | mistral-ocr-latest |
| Information Extraction | mistral-small-latest |
| AI Grading | command-r-plus-08-2024 |

---

# Response Schema

```json
{
  "score": 4,
  "max_score": 5,
  "feedback": "Well-structured answer with minor omissions.",
  "missing_points": [
    "Mentioned only one advantage",
    "Did not explain the biological process"
  ]
}
```

---

# API

## Health Check

```
GET /
```

Returns

```json
{
  "message":"AI Grading Tool Running"
}
```

---

## Grade Exam

```
POST /grade
```

Upload

```
multipart/form-data
```

Parameter

```
file: PDF
```

Returns

```json
{
  "score":3,
  "max_score":5,
  "feedback":"...",
  "missing_points":[]
}
```

---

# Quick Start

## Clone Repository

```bash
git clone https://github.com/motaz2020/AI_Grading_tool.git

cd AI_Grading_tool
```

---

## Create Virtual Environment

Linux/macOS

```bash
python -m venv venv
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create

```
.env
```

```env
MISTRAL_API_KEY=YOUR_KEY

COHERE_API_KEY=YOUR_KEY
```

---

## Run

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

Upload any IGCSE PDF and receive an AI-generated grading report.

---

# Project Structure

```
AI_Grading_tool/

├── app/
│   └── main.py
│
├── config/
│   └── settings.py
│
├── providers/
│   ├── mistral_provider.py
│   └── cohere_provider.py
│
├── services/
│   ├── ocr_service.py
│   ├── extraction_service.py
│   └── grading_service.py
│
├── schemas/
│   └── grading_schema.py
│
├── data/
│   └── Example2.pdf
│
├── requirements.txt
└── README.md
```

---

# Technology Stack

### Backend

- FastAPI
- Uvicorn

### AI Models

- Mistral OCR
- Mistral Small
- Cohere Command R+

### Validation

- Pydantic

### Configuration

- python-dotenv

---

# Design Highlights

- Service–Provider Architecture
- Provider-agnostic AI integrations
- Separation of business logic and model APIs
- Structured schema validation
- Modular and extensible codebase
- RESTful API design
- Production-ready project organization
LinkedIn:

https://www.linkedin.com/in/moataz-soliman/
