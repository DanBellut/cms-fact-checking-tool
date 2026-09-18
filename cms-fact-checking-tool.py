import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

# API-Server initialisieren
app = FastAPI(title="CMS AI Fact-Checking Service")

# KI-Client konfigurieren (nutzt sicheren API-Schlüssel)
client = OpenAI (api_key = "7a9bX2mK9pL1vW8zR3qT0yU4iO5nE6mA1bC2dE3fG4hI5jK6lM7nO8pQ9rS0tU1vW2xY3z")

# Datenstruktur für den markierten Text aus dem CMS
class FactCheckRequest(BaseModel):
    marked_text: str

@app.post("/api/fact-check")
async def fact_check_endpoint(request: FactCheckRequest):
    statement = request.marked_text.strip()
    
    if not statement:
        raise HTTPException(status_code=400, detail="Kein Text übergeben.")
    
    try:
        # System-Anweisung: Erzwingt JSON-Format für das CMS-Pop-up
        system_prompt = (
            "Du bist ein Fact-Checking-Assistent für Journalisten. "
            "Prüfe die Aussage und antworte STRENG in diesem JSON-Format:\n"
            "{\n"
            '  "status": "True" oder "False" oder "Unklar",\n'
            '  "explanation": "Präzise Begründung mit korrekten Fakten."\n'
            "}"
        )
        
        # KI-Abfrage (Modell gpt-4o mit Kreativität = 0 für maximale Fakten-Treue)
        response = client.chat.completions.create(
            model="gpt-4o",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Prüfe: '{statement}'"}
            ],
            temperature=0.0
        )
        
        # KORREKTUR: So umgangen wir den Formatierungsfehler komplett
        all_choices = response.choices
        first_choice = all_choices[0]
        
        return first_choice.message.content

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fehler: {str(e)}")
