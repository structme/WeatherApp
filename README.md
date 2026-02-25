# 🌤️ Türkiye Hava Durumu API

FastAPI ile yapılmış, Türkiye illeri için hava durumu sorgulayan basit bir REST API.

## Kullanılan Teknolojiler

- [FastAPI](https://fastapi.tiangolo.com/)
- [WeatherAPI](https://www.weatherapi.com/)

## Kurulum

```bash
pip install fastapi uvicorn httpx
```

`main.py` içindeki `API_KEY` değişkenine [weatherapi.com](https://www.weatherapi.com/) adresinden aldığın anahtarı yaz.

## Çalıştırma

```bash
uvicorn main:app --reload
```

## Kullanım

```
GET /weather/{il}
```

**Örnek:**
```
http://localhost:8000/weather/Ankara
```

**Yanıt:**
```json
{
  "il": "Ankara",
  "durum": "Parçalı bulutlu",
  "sıcaklık": "12.0°C",
  "hissedilen": "10.5°C",
  "nem": "%60",
  "rüzgar": "15.0 km/s"
}
```
