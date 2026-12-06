class Queue:
    def __init__(self, queue: list = None):
        if not queue:
            self.__queue = []
        else:
            self.__queue = queue

    @property
    def queue(self):
        return self.__queue

    def enqueue(self, data):
        self.queue.append(data)

    @staticmethod
    def is_empty(queue):
        if not queue:
            print(f'Очередь пуста')
            return True
        return False

    def dequeue(self):
        if Queue.is_empty(self.queue):
            return None
        return self.queue.pop(0)

    def peek_first(self):
        if not Queue.is_empty(self.queue):
            print(self.queue[0])

    def peek_last(self):
        if not Queue.is_empty(self.queue):
            print(self.queue[-1])

    def size(self):
        return len(self.queue)


if __name__ == '__main__':
    queue1 = Queue(['data0'])
    queue1.enqueue('data1')
    queue1.enqueue('data2')
    queue1.enqueue('data3')
    queue1.enqueue('data4')
    print(queue1.queue)
    print(queue1.size())
    queue1.peek_first()
    queue1.peek_last()
    print()
    for i in range(queue1.size()):
        print(queue1.dequeue())
