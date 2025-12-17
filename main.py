#Write a program to return the addition of numbers of two different lists. Then, display a list that is square of numbers of another list. 
# Use the map() function here to get the desired result.
list1 = [2, 4, 5, 7, 9]
list2 = [1, 3, 6, 8, 10]
def addition(x, y):
    return x + y
def square(x,y):
    return x**y
added_list = map(addition, list1, list2)
squared_list = map(square, list1, list2)
print(list(added_list))
print(list(squared_list))

    