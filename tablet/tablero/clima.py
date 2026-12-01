#!/usr/bin/env python3
"""Pronóstico de Córdoba capital (Open-Meteo) en el formato del tablero. Imprime JSON."""
import json, urllib.request, datetime as dt
URL=("https://api.open-meteo.com/v1/forecast?latitude=-31.4135&longitude=-64.1811"
     "&current=temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,is_day"
     "&hourly=temperature_2m,weather_code,is_day&daily=weather_code,temperature_2m_max,temperature_2m_min"
     "&timezone=America%2FArgentina%2FCordoba&forecast_days=6")
D=json.load(urllib.request.urlopen(URL,timeout=20))
def icono(c,dia=1):
    if c in (0,1): return "sol" if dia else "luna"
    if c==2: return "parcial" if dia else "luna"
    if c in (95,96,99): return "tormenta"
    if 51<=c<=82: return "lluvia"
    return "nube"
DESC={0:"Despejado",1:"Mayormente despejado",2:"Parcialmente nublado",3:"Nublado",45:"Niebla",48:"Niebla",
 51:"Llovizna",53:"Llovizna",55:"Llovizna",61:"Lluvia débil",63:"Lluvia",65:"Lluvia fuerte",80:"Chaparrones",
 81:"Chaparrones",82:"Chaparrones fuertes",95:"Tormenta",96:"Tormenta con granizo",99:"Tormenta con granizo"}
def rumbo(g): return ["norte","noreste","este","sureste","sur","suroeste","oeste","noroeste"][round(g/45)%8]
c=D["current"]; d=D["daily"]; h=D["hourly"]
ahora=dt.datetime.fromisoformat(c["time"])
horas=[]
for t,temp,code,dia in zip(h["time"],h["temperature_2m"],h["weather_code"],h["is_day"]):
    tt=dt.datetime.fromisoformat(t)
    if tt>ahora and tt.hour%3==0 and len(horas)<6:
        horas.append({"h":f"{tt.hour:02d}","t":round(temp),"icono":icono(code,dia)})
DN=["lun.","mar.","miér.","juev.","vier.","sáb.","dom."]
dias=[{"d":DN[dt.date.fromisoformat(f).weekday()],"min":round(mn),"max":round(mx),"icono":icono(code)}
      for f,code,mx,mn in list(zip(d["time"],d["weather_code"],d["temperature_2m_max"],d["temperature_2m_min"]))[1:5]]
out={"actual":{"temp":round(c["temperature_2m"]),"desc":DESC.get(c["weather_code"],"Nublado"),
  "icono":icono(c["weather_code"],c["is_day"]),"max":round(d["temperature_2m_max"][0]),"min":round(d["temperature_2m_min"][0]),
  "viento":f"viento {rumbo(c['wind_direction_10m'])} {round(c['wind_speed_10m'])} km/h"},
  "horas":horas,"dias":dias,"actualizado":dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
print(json.dumps(out,ensure_ascii=False))
