# AI PR Risk Analysis — MVP
This repository contains the free-tier version of the AI-powered PR-level risk analysis workflow.

## Components
- GitHub Action workflow for PR analysis
- FastAPI inference service
- Rule-based risk model
- Diff collection tool

## Usage
Run inference locally:
```
pip install -r api/requirements.txt
export AI_CICD_API_KEY=localdev
uvicorn api.inference:app --host 0.0.0.0 --port 8080
```