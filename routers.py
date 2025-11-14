from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/config", tags=["config"])

class PreferencesResponse(BaseModel):
    mensagem: str

@router.get("/ola", response_model=PreferencesResponse)
async def ola_mundo():
    return PreferencesResponse(mensagem="Olá Mundo")
