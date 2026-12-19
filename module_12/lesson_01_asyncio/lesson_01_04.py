"""
Event Loop
"""
import asyncio
from datetime import datetime


async def task1():
    print('Task1: start')
    await asyncio.sleep(3)
    print('Task1: end')

async def task2():
    print('Task2: start')
    await asyncio.sleep(1)
    print('Task2: end')

async def task3():
    print('Task3: start')
    await asyncio.sleep(2)
    print('Task3: end')


async def main():
    print(datetime.now())
    # Создаем таски из корутин
    t1 = asyncio.create_task(task1())
    t2 = asyncio.create_task(task2())
    t3 = asyncio.create_task(task3())

    # Ждём завершения всех задач
    await t1
    await t2
    await t3
    print(datetime.now())

if __name__ == '__main__':
    # запуск корутин
    asyncio.run(main())
