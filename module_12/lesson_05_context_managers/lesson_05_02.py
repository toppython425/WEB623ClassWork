class FileWriter:
    def __init__(self, filename, encoding='utf-8'):
        self.filename = filename
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, 'w', encoding=self.encoding)
        return self

    def write(self, text):
        self.file.write(text)

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f'Ошибка: {exc_val}')
        if self.file:
            self.file.close()
        return True


if __name__ == '__main__':
    with FileWriter('output1.txt') as writer:
        raise ValueError('Ошибка')
        writer.write('Hello World!\nПривет Мир!')
