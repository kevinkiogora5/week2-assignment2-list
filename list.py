# 1. Create an empty list
my_list = []

# 2. Append elements: 10, 20, 30, 40
my_list.append(10)  # Add 10 to the list
my_list.append(20)  # Add 20 to the list
my_list.append(30)  # Add 30 to the list
my_list.append(40)  # Add 40 to the list

# 3. Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)  # Insert 15 at position 1

# 4. Extend my_list with another list: [50, 60, 70]
my_list.extend([50, 60, 70])  # Add multiple items to the end of the list

# 5. Remove the last element from my_list
my_list.pop()  # Removes the last element (70 in this case)

# 6. Sort my_list in ascending order
my_list.sort()  # Arrange items from smallest to largest

# 7. Find and print the index of the value 30 in my_list
index_of_30 = my_list.index(30)  # Get the index of value 30
print("Index of 30:", index_of_30)

# Print the final list to verify the result
print("Final list:", my_list)
