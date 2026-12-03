#mPythonType:0
#mPythonType:0
#mPythonType:0
#This is a API for the chip use the display function,if use it at other chip will have error
#Davici Render Engine Ver 1.0.0-DF Edition

from mpython import *

def Char(s, x, y, c, TF) :
    display.DispChar(s, x, y, c, TF = False)
def Refresh(BackGroundColor) :
    display.show()
    display.fill(BackGroundColor)
def Show() :
    display.show()
def Fill(Color) :
    display.fill(Color)

class Normal :
    @classmethod
    def Pixel(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList) :
        for x in range(SpriteLenth) :
            for y in range(SpriteHieght) :
                if SpriteList[y][x] != -1 :
                    display.pixel(PX + x, PY + y, SpriteList[y][x])
    @classmethod
    def Rect(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList, RectLenth) :
        for x in range(SpriteLenth) :
            for y in range(SpriteHieght) :
                if SpriteList[y][x] != -1 :
                    display.fill_rect(PX + x * RectLenth, PY + y * RectLenth, RectLenth, RectLenth, SpriteList[y][x])
class ColorPlate :
    @classmethod
    def Pixel(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList, ColorList) :
        for x in range(SpriteLenth) :
            for y in range(SpriteHieght) :
                if SpriteList[y][x] != -1 :
                    display.pixel(PX + x, PY + y, ColorList[SpriteList[y][x]])
    
    @classmethod
    def Rect(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList, RectLenth, ColorList) :
        for x in range(SpriteLenth) :
            for y in range(SpriteHieght) :
                if SpriteList[y][x] != -1 :
                    display.fill_rect(PX + x * RectLenth, PY + y * RectLenth, RectLenth, RectLenth, ColorList[SpriteList[y][x]])