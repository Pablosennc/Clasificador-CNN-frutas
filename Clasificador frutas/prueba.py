import pyautogui
import time
# Obtiene y muestra la posición actual del cursor
try:
    while True:
        x, y = pyautogui.position()
        foto=pyautogui.screenshot().getpixel((x,y))
        print(f' posicion {x,y}, color {foto}' )
        time.sleep(0.5)
except KeyboardInterrupt:
    print('\n Detenido') 
