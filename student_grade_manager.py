records = []
while True: 
    print("Student Grade Manager")
    print("""
         1. Add student 
         2. View students
         3. Find average
         4. Highest score
         5. Search student
         6. Exit """)
    option= int(input("Choose an option: "))
    
    if option == 1:
        names_to_store = int(input("Enter how many names you would like to store: "))
        for n in range(names_to_store): 
            name = input("Enter name: ")
            score = float(input("Enter score: "))
            records.append({"Name": name, 
                            "Score": score}) 
            
    elif option == 2:
        if not records:
            print("No students found.")
        else:
            for index, record in enumerate(records, start=1):
                print(f"{index}. {record['Name']}: {record['Score']:.2f}")
        
    elif option == 3:
        total = 0
        if not records:
            print("No students found.")
        else:
            for record in records:
                total = total + record["Score"]
            average = total / len(records)
        print(f"The average score is {average:.2f}")

    elif option == 4:
        if not records:
            print("No records found")
        else:
            largest = records[0]
            for record in records:
                if record["Score"] > largest["Score"]:
                    largest = record
            print(f"The highest score is {largest['Name']} with a score of {largest['Score']}")

    elif option == 5:
        if not records:
            print("No students found.")
        else:
            search_name = input("Enter name you are searching for: ")
            for record in records:
                if search_name == record["Name"]:
                    print(f"{record['Name']} : {record['Score']}")
                    break
            else:
                print("Student not found")
    
    elif option == 6:
        print(" Thank you for using Student grade tracker!")
        break

    else:
        print("Invalid option. Please choose 1,2,3,4,5 or 6. ")




