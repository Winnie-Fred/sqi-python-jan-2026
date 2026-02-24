# ---------------------------------------------------ARITHMETIC OPERATORS---------------------------------------------------

# num1 = "45"
# num2 = "8"

# print(num1 + num2)

# + - polymorphic - poly (many), morph - shape/form


# num1 = 45
# num2 = 8

# print(num1 + num2)

# print(45 + 8)

# operands - 45, 8, num1, num2

# + - operator

# print(90 - 12)

# print(6 * 7)

# value_of_one_note = 20

# no_of_notes = 4

# print(value_of_one_note * no_of_notes)


# amount_to_share = 1_000_000
# no_of_people_sharing = 4
# amount_each_person_gets = amount_to_share / no_of_people_sharing

# print(amount_each_person_gets)


# print(2 ** 6)

# print((7 ** 2) ** 3)

# print(49 ** (1/2))
# print(49 ** 0.5)

# print(49 ** (-1/2))

# amount_to_share = 1_000_000
# no_of_people_sharing = 6
# amount_each_person_gets = amount_to_share / no_of_people_sharing  # float division

# print(amount_each_person_gets)

# whole_amount = amount_to_share // no_of_people_sharing  # floor division
# print(whole_amount)

# remainder = amount_to_share % no_of_people_sharing  # modulus
# print(remainder)


# no_of_red_balls = 15
# no_of_boxes = 4
# no_of_balls_in_each_box = 15 // 4
# print(no_of_balls_in_each_box)
# no_of_balls_left = 15 % 4
# print(no_of_balls_left)


# time_in_mins = int(input("Enter the time in mins: "))
# # 4 hrs, 10 mins

# hr_part = time_in_mins // 60
# min_part = time_in_mins % 60


# print(f"{hr_part} hrs, {min_part} mins")

# print(5 % 2 == 0)
# print(8 % 2 == 0)

# ---------------------------------------------------ARITHMETIC OPERATORS---------------------------------------------------


# ---------------------------------------------------ASSIGNMENT OPERATORS---------------------------------------------------

# num = 2

# num = num + 4
# num += 4

# print(num)


# salary = 10_000
# expenses = 4_500
# salary -= expenses
# # salary = salary - expenses
# print(salary)


# salary = 10_000
# expenses = 4_500
# salary -= expenses
# salary = salary - expenses
# print(salary)


# salary = 10_000
# expenses = 4_500
# # print(salary -= expenses)  # wrong
# # print(salary = expenses)  # wrong


# ---------------------------------------------------ASSIGNMENT OPERATORS---------------------------------------------------


# ---------------------------------------------------COMPARISON OPERATORS---------------------------------------------------

# print(10 <= 9)
# print(10 == 9)
# print(10 != 9)


# ---------------------------------------------------COMPARISON OPERATORS---------------------------------------------------



# ---------------------------------------------------LOGICAL OPERATORS---------------------------------------------------

# print(True and False)
# print(True or False)
# print(True or False or True)
# print(True or False or False or False)
# print(False or False or False or False)
# print(True and True and True and True)
# print(False and False)

# print(not(False))
# print(not(True))
# print(not(not(True)))


# print(7 > 8 or 6 < 4)

# x = 16

# print(not(x < 5 and x < 10))

# ---------------------------------------------------LOGICAL OPERATORS---------------------------------------------------



# ---------------------------------------------------IDENTITY OPERATORS---------------------------------------------------


# print(7 == 7.0)
# print(7 is 7.0)

# interning


# num1 = 257
# num2 = 257
# print(num1 is num2)



# list1 = ["apples", "bananas", "cherries"]
# list2 = list1  # reference, not copy

# print(list1)
# print(list2)

# list1.append("devilfruit")

# print(list1)
# print(list2)

# print(list1 is list2)
# print(list1 is not list2)
# print(not(list1 is list2))
# print(id(list1) == id(list2))
# print(id(list1))
# print(id(list2))

# list1 = ["apples", "bananas", "cherries"]
# list2 = list1.copy()


# print(list1)
# print(list2)

# list1.append("devilfruit")

# print("list1", list1)
# print("list2", list2)

# print(list1 is list2)
# print(id(list1) == id(list2))
# print(id(list1))
# print(id(list2))


# ---------------------------------------------------IDENTITY OPERATORS---------------------------------------------------


# ---------------------------------------------------MEMBERSHIP OPERATORS---------------------------------------------------

# name = "Adil"
# print("A" in name)
# print("a" in name)

# sports = ["Football", "Table Tennis", "Volleyball", "Basketball"]

# print("Table Tennis" in sports)
# print("Tabletennis" in sports)


# sports = ["Football", "Table Tennis", "Volleyball", "Basketball"]
# print("Golf" not in sports)

# sports = ["Football", "Table Tennis", "Volleyball", "Basketball"]

# print("basketball" in sports)

# ---------------------------------------------------MEMBERSHIP OPERATORS---------------------------------------------------


# ---------------------------------------------------SHARING MONEY---------------------------------------------------


# winnie_share = 400_000
# adil_share = 250_000
# francis_share = 250_000
# pelumi_share = 100_000

# total_money = 1_000_000

# winnie_weight = (winnie_share/total_money) * 4
# print(winnie_weight)

# adil_share = (adil_share/total_money) * 4
# print(adil_share)

# francis_share = (francis_share/total_money) * 4
# print(francis_share)


# pelumi_share = (pelumi_share/total_money) * 4
# print(pelumi_share)



# shares = {"Winnie": 1.6, "Adil": 1.0, "Francis": 1.0, "Pelumi": 0.4}

# name = input("Enter your name to see your share: ")

# share = shares[name]

# amount = (share/len(shares)) * total_money

# print(f"You get ₦{amount}")




# ---------------------------------------------------SHARING MONEY---------------------------------------------------


# ---------------------------------------------------ASSIGNMENT---------------------------------------------------

# 1) Find total cost.
# Input: price_per_item = 19, quantity = 3
# Output: 57

# 2) Get average of two scores (show result as a number).
# Input: score1 = 78, score2 = 86
# Output: 82.0

# 3)How many full boxes are needed given items and box capacity.
# Input: items = 53, box_capacity = 6
# Output (full boxes): 8

# 4) How many items left over after filling full boxes.
# Input: items = 53, box_capacity = 6
# Output (leftover items): 5

# 5) Test evenness.
# Input: n = 42
# Output: True # (True if n is even, False if odd)

# 6) Compute the cube of a number.
# Input: x = 4
# Output: 64

# 7) Temperature conversion (Celsius to Fahrenheit).
# Input: celsius = 25
# Output: 77.0

# 8) Currency to smallest unit: convert dollars to cents.
# Input: dollars = 3.25
# Output: 325

# 9) Time conversion: given total seconds, compute minutes and remaining seconds.
# Input: total_seconds = 125
# Output: 2 minutes and 5 seconds

# 10) Check if a number is strictly between two others.
# Input: low = 10, x = 14, high = 20
# Output: True

# 11) Is the number divisible by both 3 and 5?
# Input: n = 30
# Output: True

# 12) Extract the last digit of a positive integer.
# Input: n = 12345
# Output: 5

# 13) Compare two integers and print if they are equal (True/False).
# Input: a = 42, b = 42
# Output: True

# 14) Compute the midpoint (average) between two integers.
# Input: p = 5, q = 8
# Output: 6.5

# 15) Compute cost per person: total_bill divided equally among people (show decimal if needed).
# Input: total_bill = 123.45, people = 4
# Output: 30.8625

# 16) Convert a price given in euros to another currency using a rate.
# Input: euros = 50, rate = 1.13
# Output: 56.5

# 17) Show the opposite of a given boolean value.
# Input: flag = False
# Output: True

# ---------------------------------------------------ASSIGNMENT---------------------------------------------------



# 12) Extract the last digit of a positive integer.
# Input: n = 12345
# Output: 5


# n = 12345
# print(str(n)[-1])

# n = 12345
# print(n % 10)