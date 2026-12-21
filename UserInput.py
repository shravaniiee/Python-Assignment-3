value = input("Enter any value: ")

if value.isdigit():
    value = int(value)
    print("Data type:", type(value))
    print("Memory address:", id(value))
    print("Size in bytes:", value.__sizeof__())

else:
    if "." in value:
        value = float(value)
        print("Data type:", type(value))
        print("Memory address:", id(value))
        print("Size in bytes:", value.__sizeof__())

    else:
        value = str(value)
        print("Data type:", type(value))
        print("Memory address:", id(value))
        print("Size in bytes:", value.__sizeof__())
