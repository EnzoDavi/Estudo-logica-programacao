import numpy as np

#return a number of value(starting with 0 and ending with the wrote-1) iqual to the number wrote
array = np.arange(8)
print(array)
#exclusive numpy's type(nd array)
print(type(array))

#####################################################################################################
#define the first, the last number and the step of the array(similar of range)
array2 = np.arange(-2,5,2)
print(array2)

#####################################################################################################
#convert a list to an array and change the data type(bytes needed to estorage the information)
l = np.array([1,2,3], dtype=np.int8)
print(l)
#convert a array to a list
array2 = array2.tolist()
print(array2)
print(type(array2))
#creat a file
array.tofile("array.txt", sep=",")

#####################################################################################################
#2D arrays
i = np.array([[1,2,3],[4,5,6]], dtype=np.int8)
print(i)
#or
array3 = np.array((np.arange(0,8,2), np.arange(1,8,2)))
print(array3)
print(type(array3))

#####################################################################################################
#array's shapes(you can how many shapes you want(x; x,y; x,y,z))
print(array3.reshape(4,2))

#make a 1 dimecional array
print(array.flatten())

######################################################################################################
#empty arrays
empty = np.zeros((2,2,2))
print(empty)
empty = np.ones((2,2,2))
print(empty)
#return randoms numbers in which slot
empty = np.empty((2,2))
print(empty)

#######################################################################################################
eye = np.eye(4)
print(eye)
eye = np.eye(4,k=-1)
print(eye)

######################################################################################################
#                    CHANGING THE VALUE OF THE ARRAYS

#change the value of a single kind of element in the array(work with all other operator(==,<,>,<=,>=,!=))
eye[eye == 0] = 2
print(eye)
#change the value of a line
eye[0] = 4
print(eye)
#change the value util some line
eye[:2] = 4
print(eye)
eye[2:] = 3
print(eye)
#change the value of a line
eye[:, 0] = 6
eye[:, -1] = 7
print(eye)

########################################################################################################
#organize which line in numerical order
print(np.sort(eye))
#organize the colluns in numerical order
print(np.sort(eye, axis=0))
#kinds of organize
print(np.sort(eye, axis=0, kind="mergesort"))

#########################################################################################################
#copy a array(a change made in one efect the other)
view = eye.view()
#copy a array(a change made in one DON'T effect the other)
copy = eye.copy()
##########################################################################################################
#change all the value of a arrray to the same number
copy.fill(9)
print(copy)

##########################################################################################################
#repeat
a = np.repeat(array,3)
print(a)
#unique
b = np.unique(a)
print(b)
#diagonaç
c = np.diagonal(array3)
print(c)

##########################################################################################################
#                                  OPERATIONS WITH ARRAYS
zero = np.ones((2,3,3))
#sum/multiple all the values of an array(inside parente usse "axis=0" to sum the collums and "axis=1" to sum the lines)
print(zero.sum())
print(zero.prod())
#higher and lower value
print(array.max())
print(array.min())
#index of the highest and lowest value
print(array.argmax())
print(array.argmin())

#sum array with the same shape
one = np.array([[1,2,3],[4,5,6],[7,8,9]])
two = np.array([[9,8,7],[6,5,4,],[3,2,1]])
print(one + two)
#sum arrays with same number of colums(is imposible sum arrays with different numbers of collums)
#is also impossible sum a array with more than 2 lines with some with a diferent number of lines
#can't sum a number with different number of dimetions
three = np.array([1,2,3])
print(one + three)

#sum/subtract/multiple/divide a array with a inter number
print(zero + 1)
print(zero - 1)
print(zero * 2)
print(zero / 2)