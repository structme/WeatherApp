from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# API anahtarını buraya yaz (weatherapi.com'dan al)
API_KEY = "API_KEY"

@app.get("/weather/{il}")
async def hava_durumu(il: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://api.weatherapi.com/v1/current.json",
            params={"key": API_KEY, "q": il, "lang": "tr"}
        )

    data = response.json()

    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="API anahtarı geçersiz.")
    if response.status_code == 400:
        raise HTTPException(status_code=404, detail=f"'{il}' ili bulunamadı.")
    if response.status_code != 200:
        raise HTTPException(status_code=500, detail=data.get("error", {}).get("message", "Bilinmeyen hata"))

    return {
        "il": data["location"]["name"],
        "durum": data["current"]["condition"]["text"],
        "sıcaklık": f"{data['current']['temp_c']}°C",
        "hissedilen": f"{data['current']['feelslike_c']}°C",
        "nem": f"%{data['current']['humidity']}",
        "rüzgar": f"{data['current']['wind_kph']} km/s"
    }