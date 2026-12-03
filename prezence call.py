andrei = True
eliza = False

if andrei and eliza:
    print("Prezent. Now printing no. of classes.")
    for i in range(1, 6):
        print(i)
    print("Done.")
elif andrei == True and eliza == False:
    print("Only Andrei is prezent.")
    for i in range(1, 6, 2):
        print(i)
    print("Printed only Andrei's attending classes.")
elif eliza == True and andrei == False:
    print("Only Eliza is prezent.")
    for i in range(1, 6, 3):
        print(i)
    print("Printed only Eliza's attending classes.")
else:
    print("None of them are prezent.")
    print("+2 absences added")

print("Prezence call complete.")

# optimized as prezence2.py