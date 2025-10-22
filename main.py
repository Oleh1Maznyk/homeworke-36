from typing import List

from fastapi import FastAPI, Query, status, HTTPException
from pydantic import BaseModel, Field, field_validator
import uvicorn


app = FastAPI()


class Participant(BaseModel):
    id: int
    name: str
    email: str
    event: str
    age: int


    @field_validator("name")
    async def name_cannot_have_digits(cls, v):
        if any(char.isdigit() for char in v):
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Ім'я не повинно містити цифри")
        return v


    @field_validator("age")
    async def age_must_be_valid(cls, v):
        if not (12 <= v <=120):
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Введіть вік в діапазоні від 12 до 120")
        return v


    @field_validator("email")
    async def unique_in_db(email, v):
        if email in PARTICIPANT:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Такий Email вже існує")
        return v


PARTICIPANT: List[Participant] = []


@app.get("/participants/")
async def get_participants():
    return PARTICIPANT


@app.post("/participants/")
async def add_participants(prt: str):
    if prt not in PARTICIPANT:
        PARTICIPANT.append(prt)
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Такий учасниу вже є")


if __name__ == "__main__":
    uvicorn.run("main:app")
