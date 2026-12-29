from phone import Phone
from calculator import Calculator
from watch import Watch
from Weatherstn import WeatherStation
ws=WeatherStation()
ph=Phone()
ws.add_ob(ph)
ws.update_temp(49.0)
cl=Calculator()
ws.add_ob(cl)
wt=Watch()
ws.add_ob(wt)
ws.update_temp(44.4)
ws.rem_ob(ph)
ws.update_temp(36.0)