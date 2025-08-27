my_set = {1,2,3}
print(my_set)

my_set1 = {1.0,"Hello",(1,2,3)}
print(my_set1)

my_set2 = {1,2,3,4,3,2}
print(my_set2)

my_set3 = set([1,2,3,2])
print(my_set3,"\n")

num_set = set([0,1,3,4,5])
print("Original set:")
print(num_set)
num_set.pop()
print("After removing the first element from the set:")
print(num_set,"\n")

#activity 2
setx = {"green","blue"}
sety = {"blue","yellow"}
print(setx)
print(sety)
print("\nIntersection of two said sets:")
setz = setx.intersection(sety)
print(setz)

#activity 3
import array as arr

array_num = arr.array('i',[1,3,5,3,7,9,3])
print("Original array: "+str(array_num))

print("Number of occurences of the number 3 in the array: "+str(array_num.count(3)))

array_num.reverse()
print("Reverse the order of the items:")
print(str(array_num))
