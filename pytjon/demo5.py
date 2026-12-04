class Filter:
    def init(self):
        self.blocked = []

    def filter(self, sequence):
        return [x for x in sequence if x not in self.blocked]  # 列表推导式，从sequence中遍历，如果其中的元素没有在bluckde 列表中，则将其加到新建的这个列表中


class SPAMFilter(Filter):  # SPAMFilter是Filter的子类
    def init(self):  # 重写超类Filter的方法init

        self.blocked = ['SPAM']


f = Filter()
f.init()
f.filter([1, 2, 3, 4])
print(f.filter([1, 2, 3, 4]))

S = SPAMFilter()
print(S.init())
print(S.filter(['SPAM', 'SPAM', 'SPAM', 'SPAM', 'eggs', 'bacon', 'SPAM']))
