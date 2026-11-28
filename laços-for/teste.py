import os
os.system("cls" if os.name == "nt" else "clear")

for i in range(1, 11):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()