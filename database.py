

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c7986ecd558847a990000a5d2bd73e37-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ1MzA2ODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyYTQ1LTUzMDEtNzAxMi05MDkxLTUwZjdiYTM3MTVlZSJdfSwicnciOnsibnMiOlsiMDE5ZDJhNDUtNTMwMS03MDEyLTkwOTEtNTBmN2JhMzcxNWVlIl19fSwicmlkIjoiNWNiYTNiNzgtMDk3My00NTgwLWE3MTUtMjgyZDFiZWNkNTUzIn0.KnVwf6sDGxvQaLMHCz-uolve_bwgFcR2OBWCZCoWaxwpEMrZWe0iBBcZwut6pbNmyQTeMGQqHvubWRtRjDEPAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

