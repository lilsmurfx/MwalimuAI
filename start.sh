#!/usr/bin/env bash
# Simple start script for Render: start backend then Streamlit
uvicorn backend.main:app --host 0.0.0.0 --port 8000 &
streamlit run streamlit_app/app.py --server.port 3000 --server.headless true --server.enableCORS false
