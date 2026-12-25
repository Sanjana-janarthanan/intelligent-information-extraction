
import time

def task1():
    print("Task 1 started")

    time.sleep(3)

    print("Task 1 completed")


def task2():
    print("Task 2 started")
    print("Task 2 completed")


start = time.time()

task1()
task2()

end = time.time()

print("Total time:", end - start)
