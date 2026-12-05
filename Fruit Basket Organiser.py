basket1= {"apple", "mango", "grapes", "banana", "apple"}
basket2= {"banana", "mango","kiwi", "watermelon"}
print("First basket:", basket1)
print("Second basket:", basket2)

print("")
basket1.add("orange")
print("Basket 1 after updating it:", basket1)

print("")
common_fruits= basket1.intersection(basket2)
print("Fruits which are common in both baskets:", common_fruits)

print("")
import array as arr
fruit_counts= arr.array("i",(5,3,2,4))
print("Fruits count array:", fruit_counts)

print("")
fruit_counts.insert(0,1)
fruit_counts.append(6)
print("Fruit counts after adding array:", fruit_counts)

print("")
count_of_4= fruit_counts.count(4)
print("Number of times 4 appear:", count_of_4)

fruit_counts.reverse()
print("Reversed fruit count array:", fruit_counts)

print("")
print("===CLASS FRUIT BASKET ORGANISERS===")
print("Basket 1:", basket1)
print("Basket 2:", basket2)
print("Shared fruits:", common_fruits)
print("Fruits count:", fruit_counts)
print("=====================")