tabla = 1

for x in range(1,11):
    print(f"the table of the number {x}")
    for y in range(1,11):
        print(f"{tabla} * {y} = {tabla * y}")
    tabla += 1