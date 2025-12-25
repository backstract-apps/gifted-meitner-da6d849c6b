

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d0d7a82125e84314849b7674d977ab82-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NTQxODQsInAiOnsicm9hIjp7Im5zIjpbImE4YzY5MmMzLTI0YjMtNGJlNi04MWE4LTYwZGIxZDkzN2I5YSJdfSwicnciOnsibnMiOlsiYThjNjkyYzMtMjRiMy00YmU2LTgxYTgtNjBkYjFkOTM3YjlhIl19fSwicmlkIjoiMTJlMDEzOTItNTY1YS00MzFlLTgwNGMtMDkyNDcyMDA2ODAwIn0.hAkYSMdtKVBPRzOu7bOfgGNStZqBONewYxdNt2Yd1_grLN6kEa6-g-Vllm-9SHnLHPtK5UQyG3X8tWYhJURfAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

