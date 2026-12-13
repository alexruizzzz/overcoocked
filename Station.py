import pyxel
from Chef import Chef

class Station:
    def __init__(self, station_x: int, station_y: int, station_type: str, sprite: list, base_sprite: list|None, colkey: int|None, item: bool):
        """
        
        """

        self.station_x = station_x
        self.station_y = station_y
        self.station_type = station_type
        self.sprite = sprite
        self.base_sprite = base_sprite
        self.colkey = colkey
        self.item = item

    @property
    def station_x(self) -> int:
        return self.__station_x
    @station_x.setter
    def station_x(self, station_x: int):
        if not isinstance(station_x, int):
            raise TypeError("Position must be an integer")
        else:
            self.__station_x = station_x

    @property 
    def station_y(self) -> int:
        return self.__station_y
    @station_y.setter
    def station_y(self, station_y: int):
        if not isinstance(station_y, int):
            raise TypeError("Position must be an integer")
        else:
            self.__station_y = station_y

    @property
    def station_type(self) -> str:
        return self.__station_type
    @station_type.setter
    def station_type(self, station_type: str):
        station_types =          ["ON", "EG", "CH", "T", "KB", "BL", "SV",
                                ".",  ",", "W",  "PS", "BN", "SK",
                                "TM", "PT", "PN", "PL", "RT"]
        if not isinstance(station_type, str):
            raise TypeError("station type must be a string")
        elif station_type not in station_types:
            raise ValueError("the station type must be one between" + str(station_types))
        else:
            self.__station_type = station_type

    @property
    def sprite(self) -> list:
        return self.__sprite
    @sprite.setter
    def sprite(self, sprite: list):
        if not isinstance(sprite, list):
            raise TypeError("sprite must be a list of integers")
        else:
            self.__sprite = sprite

    @property
    def base_sprite(self) -> list:
        return self.__base_sprite
    @base_sprite.setter
    def base_sprite(self, base_sprite: list|None):
        if not isinstance(base_sprite, list) and base_sprite is not None:
            raise TypeError("sprite must be a list of integers")
        else:
            self.__base_sprite = base_sprite

    @property 
    def colkey(self) -> int:
        return self.__colkey
    @colkey.setter
    def colkey(self, colkey: int|None):
        if not isinstance(colkey, int) and colkey is not None:
            raise TypeError("colkey must be a number")
        else:
            self.__colkey = colkey

    @property
    def item(self) -> bool:
        return self.__item
    @item.setter
    def item(self, item: bool):
        if not isinstance(item, bool):
            raise TypeError("item must be a bool")
        else:
            self.__item = item


    def draw(self):
        if self.__base_sprite is not None:
            pyxel.blt(self.station_x, self.station_y, *self.__base_sprite)
        if self.__colkey is not None:
            pyxel.blt(self.station_x, self.station_y, *self.__sprite, colkey=self.__colkey)
        else:
            pyxel.blt(self.station_x, self.station_y, *self.__sprite)
        if self.item == True and self.station_type != "PL":
            pyxel.blt(self.station_x, self.station_y, *(0, 0, 48, 16, 16), colkey = 11)

    def interaction(self, chef):
        """
        This method will be used to place and pick items from tables
        """

        if self.station_type in ("T", "PS") and chef.has_dish == True and self.item == False:
            self.item = True
            chef.has_dish = False
        elif self.station_type in ("T", "PS") and chef.has_dish == False and self.item == True:
            self.item = False
            chef.has_dish = True
        elif self.station_type == "PL":
            chef.has_dish = True

        if self.station_type == "PL":
            self.item = True

        if self.station_type == "PL":
            self.item = True
