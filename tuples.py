#                           Ordered             Indexed             Mutable         Allow Duplicates
# Lists                       Yes                 Yes                 Yes               Yes
# Tuples                      Yes                 Yes                  No               Yes



# appliances = ("fan", "fridge", "tv", "sound system", "AC", "cooker", "laptop")

# appliances[1] = "refrigerator"  # immutable

# print(appliances)


# appliances = "fan", "fridge", "tv", "sound system", "AC", "cooker", "laptop"
# print(type(appliances))

# appliances = "fan",
# print(type(appliances))

# appliances = ("fan",)
# print(type(appliances))

# appliances = "fan",
# print(type(appliances))

# coord1 = (8, 7)
# coord2 = (2, 3)

# print(len((7, 9, 1)))

# animals = ["rabbit", "hare", "horse"]
# print(type(animals))
# animals = tuple(animals)
# print(type(animals))

# word = "hello"
# print(tuple(word))


# tuple1 = ("a", "b" , "c")
# tuple2 = (1, 2, 3)
# print(tuple1 + tuple2)  # tuple concatenation

# tuple1 = ("a", "b" , "c")
# tuple2 = [1, 2, 3]
# print(tuple1 + tuple2)  # TypeError

# tuple1 = ("a", "b" , "c")
# print(tuple1 * 5)
# print(tuple1)

# print("hello" * 7)

# print((2, 3, 90, 1) * 6)
# print((2,) * 6)
# print((2) * 6)

# animals = ("rabbit", "hare", "horse")
# animals = "rabbit", "hare", "horse"
# white, brown, black = animals

# white, _, black = "rabbit", "hare", "horse"

# print(white)
# print(black)

# white, _, _ = "rabbit", "hare", "horse"

# print(white)


# white, *others = "rabbit", "hare", "horse"

# print(white)
# print(others)

# white, *_ = "rabbit", "hare", "horse"

# print(white)
# print(_)


# _, _, white, *_ = "lion", "monkey", "rabbit", "hare", "horse", "cheetah"

# print(_)


# 6. Given the tuple record:
# record = ("Jane", (32, "Manager"), ["HR", "Finance"])
# Unpack the tuple to extract the name, the tuple containing age and position, and the list of departments. Print the extracted age and the first department.


# record = ("Jane", (32, "Manager"), ["HR", "Finance"])
# name, age_pos, depts = record
# age, pos = age_pos
# dept1, dept2 = depts
# print(age)
# print(dept1)



# record = ("Jane", (32, "Manager"), ["HR", "Finance"])
# # name, (age, pos), (dept1, dept2) = record
# _, (age, _), (dept1, _) = record

# print(age)
# print(dept1)


record = (
    "STD-8821",
    ("John", (19, "Computer Science")),
    [("Math", 78), ("Physics", 85), ("Chemistry", 69)]
)

# stud_id, (name, (age, dept)), [(course1, grade_course_1), (course2, grade_course_2), (course3, grade_course_3)] = record
stud_id, (name, _), [_, (course2, grade_course_2), _] = record

print(name)
print(grade_course_2)


# John
# 85

trip = (
    "TRP-450",
    ("Peace Bus", ("Abuja", "Kaduna")),
    (
        ("Driver", ("Samuel", 45)),
        ("Conductor", ("Amina", 32))
    ),
    [12000, 13500, 15000]
)



trip_id, (vehicle, (origin, destination)), ((role1, (name_role1, age_role1)), (role2, (name_role2, age_role2)),), [ticket_price1, ticket_price2, ticket_price3] = trip

print(destination)
print(role2)
# kaduna
# Conductor
