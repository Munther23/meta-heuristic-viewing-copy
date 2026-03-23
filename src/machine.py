class Machine:
    def __init__(self, name : str, time : int):
        self.name = name
        self.time = time

class M1(Machine):
    def __init__(self, name: str, time: int):
        super().__init__(name, time)

class M2(Machine):
    def __init__(self, name: str, time: int):
        super().__init__(name, time)

class M3(Machine):
    def __init__(self, name: str, time: int):
        super().__init__(name, time)

class M4(Machine):
    def __init__(self, name: str, time: int):
        super().__init__(name, time)



