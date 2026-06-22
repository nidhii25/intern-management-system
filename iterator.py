class ID_Iterator:

    def __init__(self, start=1):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        id = self.current
        self.current += 1
        return id