import threading
from queue import Queue


def producer(q):
    for i in range(5):
        q.put(i)
        print(f"生产 {i}")

def consumer(q):
    while True:
        item = q.get()
        if item is None: break
        print(f"消费 {item}")
        q.task_done()   # 标记完成

q = Queue()
t1 = threading.Thread(target=producer, args=(q,))
t2 = threading.Thread(target=consumer, args=(q,))
t1.start(); t2.start()