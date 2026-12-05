from stack_04_OOP import Stack


class LimitStack(Stack):
    def __init__(self, size):
        super().__init__()
        self.__size = size

    @property
    def size(self):
        return self.__size

    def push(self, val):
        if len(self.stack) < self.size:
            super().push(val)
        else:
            print('Stack overflow')

    def __str__(self):
        return f"{super().__str__()}.Элементов: {len(self.stack)} Предельный размер: {self.size}"


if __name__ == '__main__':
    lim_stack = LimitStack(5)
    for i in range(1, 7):
        lim_stack.push(i)

    print(lim_stack)

    for i in range(6):
        val = lim_stack.pop()
        if val:
            print(f'Извлечено {val}. {lim_stack}')
        else:
            break
