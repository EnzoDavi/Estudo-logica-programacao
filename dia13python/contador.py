from time import sleep
num = 10

while num>-1:
    print(num)
    num-=1
    sleep(1)

if num == -1:
    print("boom")