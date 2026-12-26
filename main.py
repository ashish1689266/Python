# nested loops
# for i in range(6, 11, 1):
#     for j in range(1, 11, 1):
#         print(i , " x ", j, " = ", i*j)
#     print()



# num = 6
# while num < 16:
#     multiplier = 1
#     while multiplier < 11:
#         print(num , " x ", multiplier, " = ", num*multiplier)
#         multiplier += 1
#     num += 1
#     print()


# for num in range(2, 11, 2):
#     multiplier = 1
#     while multiplier < 11:
#         print(num * multiplier)
#         multiplier += 1
#     print()


# num = 1
# while num < 20:
#     for multiplier in range(1, 11, 1):
#         print(num * multiplier)
#     num += 2
#     print()


print("Starting the program")
while True:
    conti = input("Do you wish to continue (y/n)")
    num_start = int(input("Enter a starting number to print table: "))
    num_end = int(input("Enter an ending number: "))
    if conti == "y":
        for i in range(num_start, num_end+1, 1):
            multiplier = 1
            while multiplier < 11:
                print(i * multiplier)
                multiplier += 1
            print()
    else:
        break
