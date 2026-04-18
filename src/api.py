from fastapi import FastAPI, HTTPException
from src.weather import get_weather_for_day
from src.football import get_scores_for_team

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/weather/{day}")
def get_weather(day: int):
    result = get_weather_for_day(day, 'src/weather.dat')

    if result is None:
        raise HTTPException(status_code=404, detail="Day not found")

    return result


@app.get("/football/{team}")
def get_team(team: str):
    result = get_scores_for_team(team, 'src/football.dat')

    if result is None:
        raise HTTPException(status_code=404, detail="Team not found")

    return result