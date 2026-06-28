from abc import ABC, abstractmethod

# 产品抽象
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "汪汪"

class Cat(Animal):
    def speak(self):
        return "喵喵"

# 工厂抽象
class Factory(ABC):
    @abstractmethod
    def create(self):
        pass

# 具体工厂
class DogFactory(Factory):
    def create(self):
        return Dog()

class CatFactory(Factory):
    def create(self):
        return Cat()

# 使用
dog_factory = DogFactory()
dog = dog_factory.create()
print(dog.speak())

cat_factory = CatFactory()
cat = cat_factory.create()
print(cat.speak())