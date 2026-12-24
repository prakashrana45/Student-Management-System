students = []

while True:
    print("/n====student management system====")
    print("1. add student")
    print("2. view all student")
    print("3. search student")
    print("4. update student marks")
    print("5. delete student")
    print("6. exit")

    choice = input("enter your choice :")

    #add student
    if choice == "1":

        name = input("enter student name :")
        roll = int(input("enetr roll number :"))
        marks = float(input("enter student marks :"))

        student = {
            "name" : name,
            "roll" : roll,
            "marks" : marks,
        }

        students.append(student)

        print("student added successfully!")

    # VIEW ALL STUDENTS

    elif choice == "2":

        if len(students) == 0:
         print("no student records found.")

        else :
         print("\n====ALL STUDENT====")

         for student in students:
   
             print("name:" , student["name"])
             print("roll number :" , student["roll"])
             print("marks :" , student["marks"])

             print("------------------------------")

    #search student

    elif choice == "3":
         roll = int(input("enter roll number to search: "))
         found = False

         for student in students:

            if student["roll"] == roll:
                 print("student found!")
                 print("name:", student["name"])
                 print("roll number:", student["roll"])
                 print("marks:", student["marks"])

                 found = True
                 break

            if found == False:
                 print("student not found.")

    # update student marks

    elif choice == "4":
        roll = int(input("enter roll number to update marks:"))

        found = False

        for student in students:

            if student["roll"] == roll:

                student["marks"] = marks

                print("student marks update successfully!")

                found = True
                break

        if found == False:

            print("student not found.")

    # delete student

    elif choice == "5":

        roll = int(input("enter roll number to delete:"))

        found = False

        for student in students:

            if student["roll"] == roll:

                students.remove(student)

                print("student dellted successfully!")

                found = True
                break

        if found == False:

            print("student not found.")

    # exit

    elif choice == "6":
        print("student management system closed.")

        break

    else:
        print("invalid choice! please enter 1 to 6.")

    