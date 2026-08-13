file = open("student.txt", "w")

while True:
    try:
        n = int(input("Enter number of students : "))

        if 1 <= n <= 25:
            break
        else:
            print("Error: Number of students should be between 1 and 25.")

    except ValueError:
        print("Error: Please enter a valid integer.")


for i in range(n):
    print("\nEnter Details of Student", i + 1)

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    gpa = input("Enter GPA: ")
    sid = input("Enter ID: ")

    file.write(name + "," + age + "," + gpa + "," + sid + "\n")

file.close()

file = open("student.txt", "a")

print("\nEnter New Student Details")

name = input("Enter Name: ")
age = input("Enter Age: ")
gpa = input("Enter GPA: ")
sid = input("Enter ID: ")

file.write(name + "," + age + "," + gpa + "," + sid + "\n")

file.close()

try:
    file = open("student.txt", "r")

    data = file.readlines()

    if len(data) == 0:
        print("File is empty.")

    else:
        print("\n--------------- Student Records ---------------")

        for line in data:
            try:
                name, age, gpa, sid = line.strip().split(",")

                print("Name :", name)
                print("Age  :", age)
                print("GPA  :", gpa)
                print("ID   :", sid)
                print("--------------------------------")

            except ValueError:
                print("Invalid data format.")

    file.close()

except FileNotFoundError:
    print("File not found.")