import time

#while time in python

num = int(input('enter a number to start a countdown: '))

while num > 0:
 print(num)
 num -=1
 time.sleep(1)
 
 print('lift off!')