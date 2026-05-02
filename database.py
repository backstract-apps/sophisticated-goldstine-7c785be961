

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1fcbe7235785432aa2819a921022d7b3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3NDA4ODAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlOTljLWZlMDEtNzBlYS1hOWJhLTU3NTU4OGE3NWI0MCJdfSwicnciOnsibnMiOlsiMDE5ZGU5OWMtZmUwMS03MGVhLWE5YmEtNTc1NTg4YTc1YjQwIl19fSwicmlkIjoiNjE5OTdhZWMtOTcyZS00YWQwLTkxZTEtNjUwYTk4MzA4YjJhIn0.8yfS6PoanXbDZxYNudlnx0cpDywPKo5AdwetjtvcLqLzOC9Rz9aV_15Wcm5W1R9KMLp3aePF1Q-eCl5kqlrwCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

