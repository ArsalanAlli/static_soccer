import multiprocessing

def print_number(num):
    print("number: ",num)



if __name__ == '__main__':
    for i in range(1,10):
        p1 = multiprocessing.Process(target=print_number, args=(i, ))
        p1.start()
        # p1.join()
