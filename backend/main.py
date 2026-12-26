# import libs / pkgs
from fastapi import FastAPI
from dotenv import load_dotenv

# load .env before the imports below: graph.py reads GROQ_API_KEY when it is imported
load_dotenv()

#import database
from core.database.postgres import engine

# import middlewares
from middlewares.authenticate import api_authenticate_key

# import routes
from modules.ai_team.router import ai_agent_router

#load DB
engine()

app = FastAPI()

app.middleware("http")(api_authenticate_key)

app.include_router(
    ai_agent_router, tags=["Dev Team"]
)
