class MyStyle:
    def __init__(self, name):
        self.name = name
        self.__color = "red"  # 底层私有变量,无法直接读写

    # # ===== getter：读取 color =====
    # @property
    # def color(self):
    #     # 这里可以加读取前置逻辑
    #     print("执行读取私有颜色")
    #     return self.__color
    #
    # # ===== setter：修改 color =====
    # @color.setter
    # def color(self, new_color):
    #     # 赋值时自动执行校验
    #     allow = ["red", "blue", "black"]
    #     if new_color not in allow:
    #         raise ValueError("只允许 red/blue/black")
    #     print(f"修改颜色为：{new_color}")
    #     self.__color = new_color


# 使用，和普通变量一模一样，不用加()
obj = MyStyle("wfs")
#
# # 读：直接 .color，自动触发 @property 方法
print(obj.color)
#scsc
#
# # 改：直接 = 赋值，自动触发 @color.setter 方法
# obj.color = "blue"
# print(obj.color)