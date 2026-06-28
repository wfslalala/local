class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property#将方法包装为属性
    def area(self):
        # 实时计算面积，不能赋值
        return self.width * self.height
    @area.setter
    def area(self, value):
        raise AttributeError("面积无法赋值")
    @area.deleter
    def area(self):
        raise AttributeError("面积无法删除")

r = Rectangle(3, 4)
print(r.area)  # 12
r.width = 5
print(r.area)  # 20
r.area = 100  # 报错，无setter
del r.area  # 删除属性