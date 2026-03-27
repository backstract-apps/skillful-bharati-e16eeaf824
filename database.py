

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3a82ee1c8ebc4943b95bfaf30c707a84-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ2MzM3MTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzMDY5LTYwMDEtN2EzOS1hN2I0LTFkZTllNjRiYWY3NiJdfSwicnciOnsibnMiOlsiMDE5ZDMwNjktNjAwMS03YTM5LWE3YjQtMWRlOWU2NGJhZjc2Il19fSwicmlkIjoiNTRjMjg4MDUtMzhmMC00ZThiLTgzZjgtNzNlOGNhYzgzOTJiIn0.wzvGgi49sQv_i_bPdNbg6mfLdXfnRaaW65R1RWKMxF50sda1du33eeQz5FUEmtS14VylhSWzCZk6woey93rDAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

