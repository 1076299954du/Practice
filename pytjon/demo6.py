from abc import ABC, abstractmethod


class AbstractClassExample(ABC):
    @abstractmethod
    def do_something(self):
        pass


class AnotherSubclass(AbstractClassExample):
    # 正确：实现了do_something方法
    def do_something(self):
        print("Doing something")


class AnotherSubclass2(AbstractClassExample):
    def do_something(self):
        super().do_something()  # 这会调用AbstractClassExample中的do_something方法
        print("Doing something")


# 这将抛出TypeError，因为AbstractClassExample不能被实例化

y = AnotherSubclass()
y.do_something()
