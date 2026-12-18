from django.db import models

# Create your models here.
class Animal:
    def __init__(self,name,habitat):
        self.__name = name
        self.__habitat = habitat
    def get_name(self):
        return self.__name
    def get_habitat(self):
        return self.__habitat
class Mammal(Animal):
    def __init__(self, name, habitat,fur_color):
        super().__init__(name, habitat)
        self.__fur_color=fur_color
    def get_fur_color(self):
        return self.__fur_color
class Bird(Animal):
    def __init__(self, name, habitat,wing_span):
        super().__init__(name, habitat)
        self.__wing_span=wing_span
    def get_wing_span(self):
        return self.__wing_span
MAMMALS=[
    Mammal("Лев","Саванна","Золотистый"),
    Mammal("Слон","Лес","Серый"),
    Mammal("Волк","Тундра","Серый")
]
BIRDS=[
    Bird("Орел","Горы",200),
    Bird("Попугай","Джунгли",80),
    Bird("Пингвин","Антарктида",100)
]
class Game:
    def __init__(self,name):
        self.__name = name
    def get_name(self):
        return self.__name
class TableGame(Game):
    def __init__(self,name,playercount,duration):
        super().__init__(name)
        self._playercount=playercount
        self._duration=duration
    def get_playercount(self):
        return self._playercount
    def get_duration(self):
        return self._duration
class VideoGame(Game):
    def __init__(self,name,platform,genre):
        super().__init__(name)
        self._platform=platform
        self._genre=genre
    def get_platform(self):
        return self._platform
    def get_genre(self):
        return self._genre
TABLEGAMES=[
    TableGame("Лев","2-4","10"),
    TableGame("ИграНастольная","6-10","50"),
    TableGame("Киви","2-4","30"),
]
VIDEOGAMES=[
    VideoGame("Игра1","windows",'шутер'),
    VideoGame("Орел","phone",'головоломка'),
    VideoGame("Жираф","windows",'симулятор'),
]
