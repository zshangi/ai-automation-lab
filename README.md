# AI Automation Lab

A hands-on journey into AI application development and business automation.

This repository documents my transition from traditional software development to AI-powered application and automation development.

## Current Project

### Interactive AI Assistant

A simple Python application that communicates with an LLM through the OpenAI API.

The application:

- Loads API credentials securely from environment variables
- Sends user input to an LLM
- Displays the generated response
- Handles multiple user interactions
- Handles API errors gracefully

## Tech Stack

- Python 3.11
- OpenAI API
- OpenAI Python SDK
- python-dotenv

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/zshangi/ai-automation-lab.git
cd ai-automation-lab

2. Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Configure environment variables
OPENAI_API_KEY=your_api_key_here
5. Run the application
python3 main.py 
Roadmap

This repository will evolve from a simple AI application into a collection of production-oriented AI automation projects.

Planned topics include:

LLM APIs
Structured outputs
Tool calling
AI agents
RAG
Vector databases
n8n automation
API integrations
AI-powered business workflows
FastAPI
PostgreSQL
Docker
Production deployment
Learning Approach

The goal is not simply to learn AI concepts.

Each concept will be implemented through practical projects and documented through code, GitHub commits, and technical write-ups.
