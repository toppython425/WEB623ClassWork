def enqueue(data):
    queue.append(data)


def dequeue():
    if not queue:
        print(f'Очередь пуста')
        return None
    return queue.pop(0)


def peek_first():
    if not queue:
        print(f'Очередь пуста')
    else:
        print(queue[0])


def peek_last():
    if not queue:
        print(f'Очередь пуста')
    else:
        print(queue[-1])


def size():
    print(len(queue))


if __name__ == '__main__':
    queue = []
    enqueue('data1')
    enqueue('data2')
    enqueue('data3')
    enqueue('data4')
    enqueue('data5')
    peek_first()
    peek_last()
    print(dequeue())
    print(dequeue())
    print(dequeue())
    print(dequeue())
    print(dequeue())
    print(dequeue())