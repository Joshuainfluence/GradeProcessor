def student_grades():
    print("\n Students grade processor")

    grades_dict = {}
    
    while True:
        # gets student name
        name = input("Enter student name (or press Enter to finish): ").strip()

        # stop code when name is empty
        if name == "":
            break

        # gets student grade
        grade_str = input(f"Enter grade for {name}: ").strip()


        # check if grade is a whole number -- na inbuilt function
        if grade_str.isdigit():
            # convert grade to integer
            grade = int(grade_str)

            # stores grade as the value of the dictionary with key being the student name
            grades_dict[name] = grade
        else:
            print("Invalid grade. Please enter a whole number")

    # check dictionary length
    if len(grades_dict) == 0:
        print("No students given.")
        return None
    
    # default total value is 0
    total = 0
    # Loop through the dictionary to get total (sum of all grades)
    for grade in grades_dict.values():
        # incrementing
        total += grade

    # count how many grades
    count = len(grades_dict)
    # find average 
    average = total /count

    #  find top student
    top_student = max(grades_dict, key=grades_dict.get)
    # low_student = min(grades_dict, key=grades_dict.get)
    low_student = sorted([student for student, grade in grades_dict.items() if grade ==  min(grades_dict.values())])


    stats = (average, count)

    # output and return
    print("\n Grades summary")
    # get the name key and it's value in the dictionary
    for name, grade in grades_dict.items():
        print(f"{name}: {grade}")

    # print results
    print(f"Average grade: {average:.2f}")
    print(f"Number of studnets: {count}")
    print(f"Top students: {top_student}")
    print(f"Lowest student: {low_student}")

    print (grades_dict, stats)

student_grades()


