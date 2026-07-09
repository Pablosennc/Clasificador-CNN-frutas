from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api, win32con

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    time.sleep(0.01)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
#1 (820,640)
#2 (930,635)
#3 (1027,633)
#4 (1123,624)
try:
    while True:
            casilla1=pyautogui.screenshot().getpixel((820,630))
            casilla2=pyautogui.screenshot().getpixel((930,630))
            casilla3=pyautogui.screenshot().getpixel((1027,630))
            casilla4=pyautogui.screenshot().getpixel((1123,630))
            
            if(casilla1==(0,0,0)):
                click(820,660)
                time.sleep(0.25)
            elif(casilla2==(0,0,0)):  
                click(930,660)
                time.sleep(0.25)
            elif(casilla3==(0,0,0)):
                click(1027,660)
                time.sleep(0.25)
            elif(casilla4==(0,0,0)):
               click(1123,660)
               time.sleep(0.25)
            
except KeyboardInterrupt:
    print('\n Detenido') 
