import abc


def eat(self):
    raise NotImplementedError


def voice(self):
    raise NotImplementedError


class Animal():
    @abc.abstractmethod
    def eat(self):
        return

    @abc.abstractmethod
    def voice(self):
        return


class Dog(Animal):
    def voice(self):
        print('wow....')

    def eat(self):
        print("DOG eat ****")


class Bird(Animal):
    def voice(self):
        print('jiji....')


class Cow(Animal):
    def voice(self):
        print('Oh.....')


if __name__ == "__main__":
    d = Dog()
    d.voice()
    d.eat()
