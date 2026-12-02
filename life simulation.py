import time
import sys
import numpy as np
import matplotlib.pyplot as plt
import random
current=np.zeros((40,40),int)
next=np.zeros((40,40),int)
def randomlife():
    lst=[]
    n=random.randint(100,500)
    l=[]
    for i in range(n):
        templst = []
        for j in range(2):

            templst.append((random.randint(0,39)))
        l.append(templst)
    return l
# z=[[30 ,31], [30 ,32], [31 ,30],[31 ,31],[32, 31]]
print(randomlife())
z=randomlife()
for r,c in z:
    current[r,c]=1
np.set_printoptions(threshold=sys.maxsize, linewidth=200)
#print(current)
def checkneighbour(r,c):
    lst=[1,-1]
    neighbours=[]
    for i in lst:
        neighbours.append(current[r+i,c])
        neighbours.append(current[r,c+i])
        neighbours.append(current[r+i,c+i])
        neighbours.append(current[r+i,c-i])
    return neighbours
def aliveneighbours(r,c):
    live=0
    for i in checkneighbour(r,c):
        if i==1:
            live+=1
    return live
def dead(r,c):
    next[r,c]=0
def alive(r,c):
    next[r,c]=1
def check():
    for i in range(1,39):
        for j in range(1,39):
            cell=current[i,j]
            if aliveneighbours(i,j)<2:
                dead(i,j)
            elif aliveneighbours(i,j) in [2,3] and current[i,j]==1:
                alive(i,j)
            elif aliveneighbours(i,j)>3:
                dead(i,j)
            if cell==0 and aliveneighbours(i,j)==3:
                alive(i,j)
# def showcurrent():
#     return plt.imshow(current)

plt.ion()
image=plt.imshow(current)

while True:
    check()
    current=next.copy()
    image.set_data(current)
    plt.pause(0.1)







