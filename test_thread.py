import threading

def tugas1():
    for i in range(5):
        print("Thread 1 berjalan")

def tugas2():
    for i in range(5):
        print("Thread 2 berjalan")

thread1 = threading.Thread(target=tugas1)
thread2 = threading.Thread(target=tugas2)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Semua thread selesai.")