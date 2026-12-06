snack_box1= {"sandwich", "chips", "juices", "chips", "chocolates"}
snack_box2= {"sandwhich", "cookie", "chips", "apple", "sandwich"}
print("First Snack Box:", snack_box1)
print("Second Snack Box:", snack_box2)

snack_box1.add("banana")
print("Updated snack box:", snack_box1)

common_fruits=snack_box1.intersection(snack_box2)
print("Fruits common in both are:", common_fruits)

import array as arr
snack_count= arr.array("i",[4,6,3,5])
print("Snack counts array:", snack_count)

snack_count.insert(0,2)
snack_count.append(7)
print("Snack counts afetr adding items:", snack_count)

count_of_5= snack_count.count(5)
print("Number of times 5 appear:", count_of_5)

snack_count.reverse()
print("Reversed snack counts array:", snack_count)

print()
print("===SCHOOL SNACK COUNTER===") 
print("Snack box 1:", snack_box1)
print("Snack box 2:", snack_box2)
print("Shared snacks:", common_fruits)
print("Snacks count:", snack_count)