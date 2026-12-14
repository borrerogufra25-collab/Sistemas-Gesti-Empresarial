class Droid:
    def __init__(self, name: str):
        self.hidden_name = name


@property
def name(self) -> str:
    print('inside the getter')
    return self.hidden_name


@name.setter
def name(self, name: str) -> None:
    print('inside the setter')
    self.hidden_name = name
