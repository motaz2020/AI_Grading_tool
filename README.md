# AI Grading Tool

AI-powered grading system for British IGCSE student answers extracted from PDF exam papers.

## Overview

This project automatically:

- Extracts text from PDF exam sheets
- Detects question and student answer
- Grades using AI
- Returns structured JSON response

## Architecture

PDF Upload  
→ Mistral OCR  
→ Answer Extraction  
→ Cohere Grading  
→ JSON Output

## Tech Stack

- FastAPI
- Mistral OCR
- Cohere LLM
- Python
- Pydantic

## Installation

```bash
git clone https://github.com/motaz2020/AI_Grading_tool.git
cd AI_Grading_tool

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
''''''''''''''''''''''''''''''''''''

create .env and add personal key values

uvicorn app.main:app --reload

open your browser and search for
http://127.0.0.1:8000/docs

then upload your pdf