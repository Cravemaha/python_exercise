# this_tuple = ("apple", "banana", "cherry")
# if "apple" in this_tuple:
#   print("Yes, 'apple' is in the fruits tuple")

# x = ("apple", "banana", "cherry")
# print(type(x))
# y = list(x)
# print(type(y))

# y[1] = "kiwi"
# x = tuple(y)


# print(type(x))
# print(x)
# this_list = ["apple", "banana", "apple", "cherry", "watermelon", "mango", "lichi" ]
# this_list[2]="blackcurrent"
# print(this_list)


# this_list = ["apple", "banana", "cherry"]
# i = 0
# while i < len(this_list):
#   print(this_list[i])
#   i = i + 1

echo "# python_exercise" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Cravemaha/python_exercise.git
git push -u origin main