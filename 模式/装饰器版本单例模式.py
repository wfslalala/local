class Singleton:
    _instance = None
    _init_flag = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name):
        if not Singleton._init_flag:
            self.name = name
            Singleton._init_flag = True

s1 = Singleton("一号")
s2 = Singleton("二号")
print(s1.name)  # 一号，不会重复覆盖