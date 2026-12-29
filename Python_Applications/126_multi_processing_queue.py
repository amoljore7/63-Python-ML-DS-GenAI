# What it does: each process puts (number, square) in one Queue, and main takes them out.
# A Queue is First In, First Out. Each put() is one item, here a tuple.
#
#   put ->  (20,400)  (12,144)  (9,81)  (5,25)  -> get
#           last in                     first out
#
# Items are in the order the processes FINISH (put), not the order they were started.
#
# Output:
#   <multiprocessing.queues.Queue object at 0x...>   (only the object's address)
#   Result : 5 -> 25
#   Result : 9 -> 81
#   Result : 12 -> 144
#   Result : 20 -> 400

import multiprocessing

def square(number, queue):
    queue.put((number, number * number))     # one item, a tuple: (number, answer)

def main():
    queue = multiprocessing.Queue()
    numbers = [5, 9, 12, 20]
    processes = []

    for number in numbers:                   # 1. start all
        p = multiprocessing.Process(target=square, args=(number, queue))
        p.start()
        processes.append(p)

    print(queue)
    for i in range(len(numbers)):            # 2. get one result for each
        number, answer = queue.get()
        print('Result :', number, '->', answer)

    for p in processes:                      # 3. wait for all
        p.join()
    

if __name__ == '__main__':
    main()
