from chef import Chef

class Station:
    def __init__(self, station_x: int, station_y: int, station_type: str, have_item: bool):
        """
        
        """
        self.station_x = station_x
        self.station_y = station_y
        self.station_type = station_type
        self.have_item = have_item

    station_types = ["onion", "tomato", "chorizo", "blender", "egg", "serve", "pass", "sink", "bin", "pan", "plates", "return",
                     "floor", "wall", "table"]

    @property
    def station_x(self) -> int:
        return self.__station_x
    @station_x.setter
    def station_x(self, station_x: int):
        if not isinstance(station_x):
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
        station_types = ["onion", "tomato", "chorizo", "blender", "egg", "serve", "pass", "sink", "bin", "pan", "plates", "return",
                             "floor", "wall", "table"]
        if not isinstance(station_type, str):
            raise TypeError("station type must be a string")
        elif station_type not in self.station_types:
            raise ValueError("the station type must be one between" + str(station_types))
        else:
            self.__station_type = station_type

    @property
    def have_item(self) -> bool:
        return self.__have_item
    def have_item(self, have_item: bool):
        if not isinstance(have_item, bool):
            raise TypeError("have_item must be True or False")#aqui las estaciones
