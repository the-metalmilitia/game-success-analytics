from contextlib import asynccontextmanager
from datetime import date, datetime
import json

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from gamesuccessinference import GameSuccessInference

inference = GameSuccessInference()

# def load_at_start():
#     global inference
#     inference = GameSuccessInference()


# @asynccontextmanager
# async def lifespan(app: FastAPI):
#      load_at_start()
#      yield
#      print("Shutting down...")



app = FastAPI(docs_url='/')

class CustomErrors(Exception):
    def __init__(self, status_code: int, message: str, code: str):
        self.status = status_code
        self.message = message
        self.code = code

@app.exception_handler(CustomErrors)
async def custom_error_handler(request: Request, exc: CustomErrors):
    return JSONResponse(
        status_code = exc.status,
        content = {"code": exc.code, "message": exc.message},
    )

class GameData(BaseModel):
    price: float = Field(ge=0)
    release_date: date
    genres: list[str]
    categories: list[str]
    tags: list[str]
    supported_languages: list[str]

    model_config = {
        'json_schema_extra': {
            'examples': [
                {
                    'price': 0.99,
                    'release_date': '2026-09-15',
                    'genres': ['Action', 'Indie'],
                    "categories": ["Single-player", "Steam Achievements"],
                    "tags": ["Action", "Indie", "Singleplayer"],
                    "supported_languages": ["English", "French"]
                }
            ]
        }
    }


@app.get("/")
def read_root():
    return {'message': 'Welcome to Game Success Analysis Simulation!'}

@app.post("/predict/")
async def post_game_data(data: GameData):
    print("CHECKING BUSINESS LOGIC...")

    if not data.genres:
        raise CustomErrors(400, "At least one genre is required", "BAD_REQUEST")

    if not data.categories:
        raise CustomErrors(400, "At least one category is required", "BAD_REQUEST")

    if not data.tags:
            raise CustomErrors(400, "At least one tag is required", "BAD_REQUEST")

    if not data.supported_languages:
            raise CustomErrors(400, "At least one supported language is required", "BAD_REQUEST")
    
    
    return predict_game_success(data.model_dump_json())

def predict_game_success(data: str):
    game_dict = json.loads(data)
    predictions = inference.predict(game_dict)
    return {'estimated_owners': round(float(predictions['commercial']), 2), 'predicted_wilson_score_pct': round(float(predictions['critical']*100), 2)}
