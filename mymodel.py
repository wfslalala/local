
# mymodule.py
__all__ = ['greet']
print("这行在导入时也会执行！")  # 直接执行


def greet(name):
    return f"你好，{name}！"


def add(a, b):
    return a + b


if __name__ == "__main__":
    # 测试代码
    print(greet("Test"))
    print(add(2, 3))
    # 当直接运行mymodule.py时，测试代码会执行；而当它被导入其他模块时，测试代码不会执行。
