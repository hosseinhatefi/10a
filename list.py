my_list = [1,2,3,4]
my_list.insert(len(my_list),5)
print(my_list)



from itertools import chain
a = [1,2,3]
b = [4,5,6]
c = [7,8,9]
combain = chain(a,b,c)
print(list(combain))



from collections import deque
dq = deque ([1.2.3])
dq_2 = deque ([4,5,6])
dq.extend(dq_2)
print(dq)



my_list = [1,2,3,4]
my_list.append(5)
print(my_list)


my_list = [1,2,3,4]
my_list.extend([5,6,7,8])
print(my_list)



my_list = [1,2,3]
new_list = my_list.copy()
new_list.append(4)
print("orginal list:",my_list)
print("new list:", new_list)



my_list = [1,2,3,4]
my_list += [5,6]
print(my_list)

my_list = [1,2,3,4]
for item in(5,6,7,8)
my_list.append(item)
print(my_list)
