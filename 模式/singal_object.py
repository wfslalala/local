class Singleton:
    # 保存唯一实例
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name):
        self.name = name

# 测试
s1 = Singleton("一号")
s2 = Singleton("二号")

print(s1 is s2)  # True，同一个对象
print(s1.name)   # 二号，第二次初始化覆盖了属性