#1.1 #1-misol
numbers = [10, 20, 30, 40, 50]

print(f"List: {numbers}")

if 30 in numbers:
    print(f"Ro'yxatta bor")
else:
    print(f"Ro'yxatta yo'q")

#2-misol
roy = [10, 20, 30, 40, 50]
print(f"roy: {numbers}")

new_roy = roy.copy()
print(f"new_roy = {new_roy}")

#1.2
fruits = ['apple', 'banana', 'cherry']
print(f"roy: {fruits}")

fruits.append('kiwi')
print(f"roy: {fruits}")


fruits.remove('banana')
print(f"roy: {fruits}")

fruits.sort()
print(f"roy: {fruits}")


#1.3
scores = [85, 90, 78, 92, 88]
print(f"roy: {scores}")

yigindi = sum(roy)
print(f"roy: {yigindi}")

new_roy = scores.reverse()
print(f"new_roy = {scores}")


#1.4
items = [1, 2, 2, 3, 3, 4, 1]

items.sort()
print(items[0])
print(items[0])

len(items)
print(f"roy: {len(items)}")
