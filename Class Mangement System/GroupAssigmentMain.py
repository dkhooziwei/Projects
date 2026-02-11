def admin_menu():
    def check_csv_available(csv_name,columns): #file existence validation
        try:
            with open(csv_name,'r')as CheckAvailability:
                CheckAvailability.read()
        except FileNotFoundError:
            ask_create=input(f"File '{csv_name}' does not exist. Do you want to create the file now? (Y/N): ")
            if ask_create.upper()=="Y":
                with open(csv_name,'w')as new_csv:
                    new_csv.write(','.join(columns)+'\n')
            elif ask_create.upper()=="N":
                print(f"*You can try to find the '{csv_name}', or come back here to create the file.")
                return False
        return True


    def print_all(user_entry): #print all records
        for row in user_entry:
            print(', '.join(row))

    def print_specific_record(csv_table,user_entry):
        record_found=False
        headers=csv_table[0]  #First row headers
        for row in csv_table[1:]:
            if row[0]==user_entry:
                record={headers[i]:row[i]for i in range(len(headers))}
                print("; ".join([f"{key}: {value}"for key,value in record.items()]))#List comprehension
                record_found=True
                break
        if not record_found:
            print(f"Record '{user_entry}' not found.")
        return record_found

    def delete_record(recs,record_no,csv_name):
        del_request=input("Are you sure you want to delete the record? (Y/N):")
        if del_request.upper()=="Y":
            recs=[rec for rec in recs if rec[0]!=record_no]
            with open(csv_name,'w')as adm_Delete:
                for rec in recs:
                    adm_Delete.write(','.join(rec)+'\n')
            print(f"Record '{record_no}' deleted.")
        elif del_request.upper()=="N":
            return
        else:
            print("*Type 'Y' or 'N'\n")


    def adm_entry_uam_2_1(): #Uam add staff
        while True:
            try:
                staff_no=input("Enter Staff No (S000): ")
                staff_name=input("Enter staff name: ")
                phone_no=int(input("Enter Phone No.: "))
                occupation=input("Enter Occupation: ")
                credentials=input("Enter Credentials: ")
                salary=int(input("Enter Salary(RM): "))
            except ValueError:
                print("\n*Please fill in integer.\n")
                continue
            while True:
                uam_2_done=input("Are you sure of your inputs?(Y/N): ")
                if uam_2_done.upper()=="Y":
                    with open("Staff.csv", 'a')as adm_entry_UamAppend:
                        adm_entry_UamAppend.writelines(f"{staff_no},{staff_name},{phone_no},{occupation},{credentials},{salary}\n")
                    print(f"Record '{staff_no}' added.")
                    return
                elif uam_2_done.upper()=="N":
                    return
                else:
                    print("*Type 'Y' or 'N'\n")

    def modify_staff_record(staff_no):
        with open("Staff.csv","r")as StaffSpecAccess:#access specific column
            lines=StaffSpecAccess.readlines()
            headers=lines[0].strip().split(",")
            data=[]
            for line in lines[1:]:
                values=line.strip().split(",")
                row_dict={}
                for i in range(len(headers)):
                    row_dict[headers[i]]=values[i]
                data.append(row_dict)
        staff_new={"Staff No": "","Name": "","Phone No": "","Occupation": "","Credentials": "","Salary": ""}
        while True:
            staff_modify=input("\nWhat do you want to modify?\n"
                            "1. Staff No\t\t2. Name\t\t\t3. Phone No\n"
                            "4. Occupation\t5. Credentials\t6. Salary(RM)\n"
                            "Type 'exit' to save data.\n")
            try:
                if staff_modify.lower()=="exit":break
                elif staff_modify=="1":staff_new["Staff No"]=input("Enter new Staff No.(S000):")
                elif staff_modify=="2":staff_new["Name"]=input("Enter new Name:")
                elif staff_modify=="3":staff_new["Phone No"]=int(input("Enter new Phone No.:"))
                elif staff_modify=="4":staff_new["Occupation"]=input("Enter new Occupation:")
                elif staff_modify=="5":staff_new["Credentials"]=input("Enter new Credentials:")
                elif staff_modify=="6":staff_new["Salary"]=int(input("Enter new Salary(RM):"))
                else:print("*Please enter a valid number or 'exit'.\n")
            except ValueError:
                print("\n*Please fill in integer.\n")
        staff_detail_updated=False
        for staff in data:
            if staff["Staff No"]==staff_no:
                for key,value in staff_new.items():
                    if value:
                        staff[key]=value
                staff_detail_updated=True
                break
        if staff_detail_updated:
            with open("Staff.csv","w")as StaffSpecWrite:
                StaffSpecWrite.write(",".join(headers)+"\n")
                for staff in data:
                    StaffSpecWrite.write(",".join([staff[header]for header in headers])+"\n")
            print(f"\nDetails updated:\n"
                f"Staff No: {staff_new['Staff No']};\t Name: {staff_new['Name']};\t Phone No: {staff_new['Phone No']};\n"
                f"Occupation: {staff_new['Occupation']};\t Credentials: {staff_new['Credentials']};\t Salary(RM): {staff_new['Salary']}")


    def adm_entry_sam_2_1(): #Sam add student
        while True:
            try:
                tp_no=input("Enter TP No (TP000): ")
                student_name=input("Enter student name: ")
                phone_no=int(input("Enter Phone No.: "))
                course=input("Enter Course: ")
                grades=int(input("Enter Grades: "))
                attendance=int(input("Enter Attendance(%): "))
                paid_amount=int(input("Enter Paid Amount(RM): "))
            except ValueError:
                print("\n*Please fill in integer.\n")
                continue
            while True:
                sam_2_done=input("Are you sure of your inputs?(Y/N): ")
                if sam_2_done.upper()=="Y":
                    with open("Student.csv", 'a')as adm_entry_SamAppend:
                        adm_entry_SamAppend.writelines(f"{tp_no},{student_name},{phone_no},{course},{grades},{attendance},{paid_amount}\n")
                    print(f"Record '{tp_no}' added.")
                    return
                elif sam_2_done.upper()=="N":
                    return
                else:
                    print("*Type 'Y' or 'N'\n")

    def modify_student_record(student_no):
        with open("Student.csv","r")as StudentSpecAccess:#access specific column
            lines=StudentSpecAccess.readlines()
            headers=lines[0].strip().split(",")
            data=[]
            for line in lines[1:]:
                values=line.strip().split(",")
                row_dict={}
                for i in range(len(headers)):
                    row_dict[headers[i]]=values[i]
                data.append(row_dict)
        student_new={"TP No": "","Name": "","Phone No": "","Course": "","Grades": "","Attendance": "","Paid Amount(RM)": ""}
        while True:
            student_modify=input("\nWhat do you want to modify?\n"
                            "1. TP No\t\t2. Name\t\t3. Phone No\n"
                            "4. Course\t\t5. Grades\t6. Attendance(%)\t7. Paid Amount(RM)\n"
                            "Type 'exit' to save data.\n")
            try:
                if student_modify.lower()=="exit":break
                elif student_modify=="1":student_new["TP No"]=input("Enter new TP No (TP000):")
                elif student_modify=="2":student_new["Name"]=input("Enter new Name:")
                elif student_modify=="3":student_new["Phone No"]=int(input("Enter new Phone No.:"))
                elif student_modify=="4":student_new["Course"]=input("Enter new Course:")
                elif student_modify=="5":student_new["Grades"]=int(input("Enter new Grades:"))
                elif student_modify=="6":student_new["Attendance"]=int(input("Enter new Attendance(%):"))
                elif student_modify=="7":student_new["Paid Amount(RM)"]=int(input("Enter new Paid Amount(RM):"))
                else:print("*Please enter a valid number or 'exit'.\n")
            except ValueError:
                print("\n*Please fill in integer.\n")
        student_detail_updated=False
        for student in data:
            if student["TP No"]==student_no:
                for key,value in student_new.items():
                    if value:
                        student[key]=value
                student_detail_updated=True
                break
        if student_detail_updated:
            with open("Student.csv","w")as StudentSpecWrite:
                StudentSpecWrite.write(",".join(headers)+"\n")
                for student in data:
                    StudentSpecWrite.write(",".join([student[header]for header in headers])+"\n")
            print(f"\nDetails updated:\n"
                f"TP No: {student_new['TP No']};\t Name: {student_new['Name']};\t Phone No: {student_new['Phone No']};\n"
                f"Course: {student_new['Course']};\t Grades: {student_new['Grades']};\t Attendance(%): {student_new['Attendance']};\t Paid Amount(RM): {student_new['Paid Amount(RM)']}")


    def adm_entry_cm_2_1(): #Cm add Course
        while True:
            course_code=input("Enter Course Code (C000): ")
            course_name=input("Enter course name: ")
            course_instructor=input("Enter course instructor: ")
            while True:
                cm_2_done=input("Are you sure of your inputs?(Y/N): ")
                if cm_2_done.upper()=="Y":
                    with open("Course.csv", 'a')as adm_entry_CmAppend:
                        adm_entry_CmAppend.writelines(f"{course_code},{course_name},{course_instructor}\n")
                    print(f"Record '{course_code}' added.")
                    return
                elif cm_2_done.upper()=="N":
                    return
                else:
                    print("*Type 'Y' or 'N'\n")


    def modify_course_record(course_code):
        with open("Course.csv","r")as CourseSpecAccess:
            lines=CourseSpecAccess.readlines()
            headers=lines[0].strip().split(",")
            data=[]
            for line in lines[1:]:
                values=line.strip().split(",")
                row_dict={}
                for i in range(len(headers)):
                    row_dict[headers[i]]=values[i]
                data.append(row_dict)
        course_new={"Course Code":"","Course Name":"","Instructors":""}
        while True:
            course_modify=input("\nWhat do you want to modify?\n"
                                "1. Course Code\t\t2. Course Name\t\t3. Instructors\n"
                                "Type 'exit' to save data.\n")
            if course_modify.lower()=="exit":break
            elif course_modify=="1":course_new["Course Code"]=input("Enter new Course Code (C000): ")
            elif course_modify=="2":course_new["Course Name"]=input("Enter new Course Name: ")
            elif course_modify=="3":course_new["Instructors"]=input("Enter new Instructors: ")
            else:print("*Please enter a valid number or 'exit'.\n")
        course_detail_updated=False
        for course in data:
            if course["Course Code"]==course_code:
                for key,value in course_new.items():
                    if value:
                        course[key]=value
                course_detail_updated=True
                break
        if course_detail_updated:
            with open("Course.csv","w")as CourseSpecWrite:
                CourseSpecWrite.write(",".join(headers)+"\n")
                for course in data:
                    CourseSpecWrite.write(",".join([course[header]for header in headers])+"\n")
            print(f"\nDetails updated:\n"
                f"Course Code: {course_new['Course Code']};\t Course Name: {course_new['Course Name']};\t Instructors: {course_new['Instructors']}")


    def adm_entry_cs_2_1(): #Cs add Class
        while True:
            class_code=input("Enter class code (CL000): ")
            class_name=input("Enter class name: ")
            timeslot1=input("Enter course for slot (1/3): ")
            timeslot2=input("Enter course for slot (2/3): ")
            timeslot3=input("Enter course for slot (3/3): ")
            while True:
                cs_2_done=input("Are you sure of your inputs?(Y/N): ")
                if cs_2_done.upper()=="Y":
                    with open("Class.csv",'a')as adm_entry_CsAppend:
                        adm_entry_CsAppend.writelines(f"{class_code},{class_name},{timeslot1},{timeslot2},{timeslot3}\n")
                    print(f"Record '{class_code}' added.")
                    return
                elif cs_2_done.upper()=="N":
                    return
                else:
                    print("*Type 'Y' or 'N'\n")

    def modify_class_record(class_code):
        with open("Class.csv","r")as ClassSpecAccess:
            lines=ClassSpecAccess.readlines()
            headers=lines[0].strip().split(",")
            data=[]
            for line in lines[1:]:
                values=line.strip().split(",")
                row_dict={}
                for i in range(len(headers)):
                    row_dict[headers[i]]=values[i]
                data.append(row_dict)
        class_new={"Class Code": "","Class Name": "","Timeslot1": "","Timeslot2": "","Timeslot3": ""}
        while True:
            class_modify=input("\nWhat do you want to modify?\n"
                            "1. Class Code\t2. Class Name\n"
                            "3. Timeslot1\t4. Timeslot2\t5. Timeslot3\n"
                            "Type 'exit' to save data.\n")
            if class_modify.lower()=="exit":break
            elif class_modify=="1":class_new["Class Code"]=input("Enter new Class Code (CL000): ")
            elif class_modify=="2":class_new["Class Name"]=input("Enter new Class Name: ")
            elif class_modify=="3":class_new["Timeslot1"]=input("Enter new course for slot (1/3): ")
            elif class_modify=="4":class_new["Timeslot2"]=input("Enter new course for slot (2/3): ")
            elif class_modify=="5":class_new["Timeslot3"]=input("Enter new course for slot (3/3): ")
            else:print("*Please enter a valid number or 'exit'.\n")
        class_detail_updated=False
        for classroom in data:
            if classroom["Class Code"]==class_code:
                for key,value in class_new.items():
                    if value:
                        classroom[key]=value
                class_detail_updated=True
                break
        if class_detail_updated:
            with open("Class.csv","w")as ClassSpecWrite:
                ClassSpecWrite.write(",".join(headers)+"\n")
                for classroom in data:
                    ClassSpecWrite.write(",".join([classroom[header]for header in headers])+"\n")
            print(f"\nDetails updated:\n"
                f"Class Code: {class_new['Class Code']};\t Class Name: {class_new['Class Name']};\n"
                f"Timeslot1: {class_new['Timeslot1']};\t Timeslot2: {class_new['Timeslot2']};\t Timeslot3: {class_new['Timeslot3']}")


    def student_summary():
        student_info=[]
        total_grades=0
        total_attendance=0
        total_paid_amount=0
        count=0
        with open("Student.csv",'r')as StudentSummary:
            header=StudentSummary.readline().strip().split(',')
            tp_no=header.index('TP No')
            name=header.index('Name')
            grades=header.index('Grades')
            attendance=header.index('Attendance')
            paid_amount=header.index('Paid Amount(RM)')
            for line in StudentSummary:
                row=line.strip().split(',')
                student_info.append(f"TP No: {row[tp_no]}; Name: {row[name]}; "
                                    f"Grades: {row[grades]}; Attendance: {row[attendance]}; Paid Amount(RM): {row[paid_amount]}")
                total_grades+=int(row[grades])
                total_attendance+=int(row[attendance])
                total_paid_amount+=int(row[paid_amount])
                count+=1
        if count>0:
            avg_grades=total_grades/count
            avg_attendance=total_attendance/count
        else:# handle empty csv
            avg_grades=0
            avg_attendance=0
        return student_info,avg_grades,avg_attendance,total_paid_amount

    def staff_summary():
        staff_info=[]
        total_pay=0
        count=0
        with open("Staff.csv","r")as StaffSummary:
            header=StaffSummary.readline().strip().split(',')
            staff_no=header.index('Staff No')
            name=header.index('Name')
            occupation=header.index('Occupation')
            salary=header.index('Salary(RM)')
            for line in StaffSummary:
                row=line.strip().split(",")
                staff_info.append(f"Staff No: {row[staff_no]}; Name: {row[name]}; "
                                f"Occupation: {row[occupation]}; Salary(RM): {row[salary]}")
                total_pay+=int(row[salary])
                count+=1
        return staff_info,total_pay


    def administrator_password():
        admin="admin"
        password="bypass"
        while True:
            admin_account_entry=input("Enter Admin account: ")
            admin_pass_entry=input("Enter password: ")
            if admin==admin_account_entry and password==admin_pass_entry:
                break
            else:
                print("Invalid account name or password.")

    def administrator_menu():
        administrator_password() #make comment to bypass login
        print("Welcome, Administrator")
        while True:
            print("\nOptions available:\n"
                "01.  User account management\n"
                "02.  Student account management\n"
                "03.  Course management\n"
                "04.  Class Schedule\n"
                "05.  Report Generation\n"
                "exit. Logout\n")
            adm_entry=input("Fill in Your selection: ")

            if adm_entry=="01":
                while True:
                    if not check_csv_available("Staff.csv", ["StaffNo","Name","PhoneNo","Occupation","Credentials","Salary(RM)"]):
                        break
                    print("\n--User account management--\n"
                        "1. Find...\n"
                        "2. Modify records\n"
                        "0. To menu\n")
                    adm_entry_uam=input("Fill in Your selection: ")
                    if adm_entry_uam=="1":
                        while True:
                            adm_entry_uam_1=input("\nType 'all' to show all records or type the Staff No. to show specific record. Type exit when done.\n")
                            with open("Staff.csv",'r')as adm_entry_UamRead:
                                staff_recs=[rec.strip().split(',')for rec in adm_entry_UamRead]#list comprehension
                                if adm_entry_uam_1.lower()=="exit":
                                    break
                                elif adm_entry_uam_1.lower()=="all":
                                    print_all(staff_recs)
                                else:
                                    print_specific_record(staff_recs,adm_entry_uam_1)
                    elif adm_entry_uam=="2":
                        while True:
                            print("\n---Modify Records---\n"
                                "1. Add Staff\n"
                                "2. Modify Staff\n"
                                "3. Delete Staff\n"
                                "0. Exit to last page\n")
                            adm_entry_uam_2=input("Fill in Your selection: ")
                            with open("Staff.csv",'r')as adm_entry_UamMod:
                                staff_recs=[rec.strip().split(',')for rec in adm_entry_UamMod]#list comprehension
                                if adm_entry_uam_2=="1":
                                    adm_entry_uam_2_1() #Uam add staff
                                elif adm_entry_uam_2=="2":
                                    uam_staff_no=input("Enter staff No to modify: ")
                                    found_staff_record=print_specific_record(staff_recs,uam_staff_no)#check account existence
                                    if found_staff_record:
                                        modify_staff_record(uam_staff_no)
                                elif adm_entry_uam_2=="3":
                                    uam_staff_no=input("Enter staff No to delete: ")
                                    found_staff_record=print_specific_record(staff_recs, uam_staff_no)  # check account existence
                                    if found_staff_record:
                                        delete_record(staff_recs,uam_staff_no,"Staff.csv") # delete record
                                elif adm_entry_uam_2=="0":
                                    break
                                else:
                                    print("*Please fill in number.")
                    elif adm_entry_uam=="0":
                        break
                    else:
                        print("*Please fill in number.")


            elif adm_entry=="02":
                while True:
                    if not check_csv_available("Student.csv", ["TP No","Name","Phone No","Course","Grades","Attendance","Paid Amount(RM)"]):
                        break
                    print("\n--Student account management--\n"
                        "1. Find...\n"
                        "2. Modify records\n"
                        "0. To menu\n")
                    adm_entry_sam=input("Fill in Your selection: ")
                    if adm_entry_sam=="1":
                        while True:
                            adm_entry_sam_1=input("\nType 'all' to show all records or type the Student No. to show specific record. Type exit when done.\n")
                            with open("Student.csv",'r')as adm_entry_SamRead:
                                student_recs=[rec.strip().split(',')for rec in adm_entry_SamRead]#list comprehension
                                if adm_entry_sam_1.lower()=="exit":
                                    break
                                elif adm_entry_sam_1.lower()=="all":
                                    print_all(student_recs)
                                else:
                                    print_specific_record(student_recs,adm_entry_sam_1)
                    elif adm_entry_sam=="2":
                        while True:
                            print("\n---Modify Records---\n"
                                "1. Add Student\n"
                                "2. Modify Student\n"
                                "3. Delete Student\n"
                                "0. Exit to last page\n")
                            adm_entry_sam_2=input("Fill in Your selection: ")
                            with open("Student.csv",'r') as adm_entry_SamMod:
                                student_recs=[rec.strip().split(',') for rec in adm_entry_SamMod]  # list comprehension
                                if adm_entry_sam_2=="1":
                                    adm_entry_sam_2_1()  # Sam add student
                                elif adm_entry_sam_2=="2":
                                    sam_student_no=input("Enter student No to modify: ")
                                    found_student_record=print_specific_record(student_recs,sam_student_no)  # check account existence
                                    if found_student_record:
                                        modify_student_record(sam_student_no)
                                elif adm_entry_sam_2=="3":
                                    sam_student_no=input("Enter student No to delete: ")
                                    found_student_record=print_specific_record(student_recs,sam_student_no)  # check account existence
                                    if found_student_record:
                                        delete_record(student_recs,sam_student_no,"Student.csv")  # delete record
                                elif adm_entry_sam_2=="0":
                                    break
                                else:
                                    print("*Please fill in number.")
                    elif adm_entry_sam=="0":
                        break
                    else:
                        print("*Please fill in number.\n")


            elif adm_entry=="03":
                while True:
                    if not check_csv_available("Course.csv", ["Course Code","Course Name","Instructors"]):
                        break
                    print("\n--Course management--\n"
                        "1. Find...\n"
                        "2. Modify records\n"
                        "0. To menu\n")
                    adm_entry_cm=input("Fill in Your selection: ")
                    if adm_entry_cm=="1":
                        while True:
                            adm_entry_cm_1=input("\nType 'all' to show all records or type the Course Code to show specific record. Type exit when done.\n")
                            with open("Course.csv",'r')as adm_entry_CmRead:
                                course_recs=[rec.strip().split(',')for rec in adm_entry_CmRead]#list comprehension
                                if adm_entry_cm_1.lower()=="exit":
                                    break
                                elif adm_entry_cm_1.lower()=="all":
                                    print_all(course_recs)
                                else:
                                    print_specific_record(course_recs,adm_entry_cm_1)
                    elif adm_entry_cm=="2":
                        while True:
                            print("\n---Modify Records---\n"
                                "1. Add Course\n"
                                "2. Modify Course\n"
                                "3. Delete Course\n"
                                "0. Exit to last page\n")
                            adm_entry_cm_2=input("Fill in Your selection: ")
                            with open("Course.csv",'r') as adm_entry_CmMod:
                                course_recs=[rec.strip().split(',') for rec in adm_entry_CmMod]  # list comprehension
                                if adm_entry_cm_2=="1":
                                    adm_entry_cm_2_1()  # Cm add course
                                elif adm_entry_cm_2=="2":
                                    cm_course_code=input("Enter Course Code to modify: ")
                                    found_course_record=print_specific_record(course_recs,cm_course_code)  # check account existence
                                    if found_course_record:
                                        modify_course_record(cm_course_code)
                                elif adm_entry_cm_2=="3":
                                    cm_course_code=input("Enter Course Code to delete: ")
                                    found_course_record=print_specific_record(course_recs,cm_course_code)  # check account existence
                                    if found_course_record:
                                        delete_record(course_recs,cm_course_code,"Course.csv")  # delete record
                                elif adm_entry_cm_2=="0":
                                    break
                                else:
                                    print("*Please fill in number.")
                    elif adm_entry_cm=="0":
                        break
                    else:
                        print("*Please fill in number.\n")


            elif adm_entry=="04":
                while True:
                    if not check_csv_available("Class.csv", ["Class Code","Class Name","Timeslot1","Timeslot2","Timeslot3"]):
                        break
                    print("\n--Class Schedule--\n"
                        "1. Find...\n"
                        "2. Modify records\n"
                        "0. To menu\n")
                    adm_entry_cs=input("Fill in Your selection: ")
                    if adm_entry_cs=="1":
                        while True:
                            adm_entry_cs_1=input("\nType 'all' to show all classes or type the Class Code to show specific record. Type exit when done.\n")
                            with open("Class.csv",'r')as adm_entry_CsRead:
                                class_recs=[rec.strip().split(',')for rec in adm_entry_CsRead]
                                if adm_entry_cs_1.lower()=="exit":
                                    break
                                elif adm_entry_cs_1.lower()=="all":
                                    print_all(class_recs)
                                else:
                                    print_specific_record(class_recs,adm_entry_cs_1)
                    elif adm_entry_cs=="2":
                        while True:
                            print("\n---Modify Records---\n"
                                "1. Add Class\n"
                                "2. Modify Class\n"
                                "3. Delete Class\n"
                                "0. Exit to last page\n")
                            adm_entry_cs_2=input("Fill in Your selection: ")
                            with open("Class.csv",'r') as adm_entry_CsMod:
                                class_recs=[rec.strip().split(',')for rec in adm_entry_CsMod]
                                if adm_entry_cs_2=="1":
                                    adm_entry_cs_2_1()#cs add Class
                                elif adm_entry_cs_2=="2":
                                    cs_class_code=input("Enter Class Code to modify: ")
                                    found_class_record=print_specific_record(class_recs,cs_class_code)  # check account existence
                                    if found_class_record:
                                        modify_class_record(cs_class_code)
                                elif adm_entry_cs_2=="3":
                                    cs_class_code=input("Enter Class Code to delete: ")
                                    found_class_record=print_specific_record(class_recs,cs_class_code)  # check account existence
                                    if found_class_record:
                                        delete_record(class_recs,cs_class_code,"Class.csv")  # delete record
                                elif adm_entry_cs_2=="0":
                                    break
                    elif adm_entry_cs=="0":
                        break
                    else:
                        print("*Please fill in number.\n")


            elif adm_entry=="05":
                while True:
                    missing_csv=[]
                    for csv_file in ["Staff.csv","Student.csv"]:
                        try:
                            with open(csv_file,'r') as file:
                                file.read()
                        except FileNotFoundError:
                            missing_csv.append(csv_file)
                            print(f"*'{csv_file}' is not found, You can try to find the '{csv_file}', or go to the account management section to create the file.")
                    if missing_csv: #exit when file missing
                        break
                    print("\n--Report generation--\n"
                        "1. Students\n"
                        "2. Institution\n"
                        "0. Exit to last page\n")
                    adm_entry_rg=input("Fill in Your selection: ")
                    if adm_entry_rg=="1":
                        student_info,avg_grades,avg_attendance,total_paid_amount=student_summary()
                        if student_info is not None: #prevent print none values
                            for info in student_info:
                                print(info)
                            print(f"\nAverage Grades: {avg_grades}\tAverage Attendance: {avg_attendance}\tTotal Paid Amount(RM): {total_paid_amount}")
                    elif adm_entry_rg=="2":
                        staff_info,total_pay=staff_summary()
                        if staff_info is not None: #prevent print none values
                            for info in staff_info:
                                print(info)
                            print(f"\nTotal Pay(RM): {total_pay}")
                    elif adm_entry_rg=="0":
                        break
                    else:
                        print("*Please fill in number.\n")
            elif adm_entry.lower()=="exit":
                print("Logging out...")
                break
            else:
                print("*Please fill in number or type 'exit' to logout.")

    administrator_menu()

#####

def teacher_menu():
    def add_assignment(assignments, assignment_name, due_date):
        assignments.append({'name': assignment_name, 'due_date': due_date})


    def enroll_student(students, student_name):
        if student_name not in students:
            students.append(student_name)
        else:
            print(f"Student {student_name} is already enrolled.")


    def save_to_file(teacher_id, course_name, assignments, students, filename="courses.csv"):
        with open(filename, "a") as file:
            assignments_str = "|".join([f"{a['name']}:{a['due_date']}" for a in assignments])
            students_str = "|".join(students)
            file.write(f"{teacher_id},{course_name},{assignments_str},{students_str}\n")
        print("Course saved successfully!")


    def load_courses(filename="courses.csv"):
        courses = []
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) < 2:
                    continue

                teacher_id, course_name = parts[:2]
                assignments = []
                students = []

                if len(parts) > 2 and parts[2]:
                    assignments = [{"name": a.split(":")[0], "due_date": a.split(":")[1]}
                                for a in parts[2].split("|") if ":" in a]

                if len(parts) > 3 and parts[3]:
                    students = parts[3].split("|")



                courses.append({
                    "teacher_id": teacher_id,
                    "course_name": course_name,
                    "assignments": assignments,
                    "students": students
                })

        return courses


    def view_course_details(filename="courses.csv"):
        courses = load_courses(filename)
        course_name = input("Enter the course name to view details: ").strip()

        for course in courses:
            if course["course_name"].lower() == course_name.lower():
                print("\nCourse Details:")
                print(f"Course Name: {course['course_name']}")
                print(f"Teacher ID: {course['teacher_id']}")

                if course["assignments"]:
                    print("\nAssignments:")
                    for assignment in course["assignments"]:
                        print(f"- {assignment['name']} (Due: {assignment['due_date']})")
                else:
                    print("\nNo assignments added.")

                if course["students"]:
                    print("\nEnrolled Students:")
                    for student in course["students"]:
                        print(f"- {student}")
                else:
                    print("\nNo students enrolled.")
                return

        print("Course not found.")


    def update_course(filename="courses.csv"):
        courses = load_courses(filename)
        teacher_id = input("Enter your Teacher ID: ")
        teacher_courses = [c for c in courses if c["teacher_id"] == teacher_id]

        if not teacher_courses:
            print("No courses found for this Teacher ID.")
            return

        print("\nYour Courses:")
        for i, course in enumerate(teacher_courses, 1):
            print(f"{i}. {course['course_name']}")

        choice = input("Select a course number to update: ").strip()
        if not choice.isdigit() or not (1 <= int(choice) <= len(teacher_courses)):
            print("Invalid selection.")
            return

        selected_course = teacher_courses[int(choice) - 1]

        new_name = input("Enter new course name (or press Enter to keep current): ").strip()
        if new_name:
            selected_course["course_name"] = new_name

        with open(filename, "w") as file:
            for course in courses:
                assignments_str = "|".join([f"{a['name']}:{a['due_date']}" for a in course["assignments"]])
                students_str = "|".join(course["students"])
                file.write(f"{course['teacher_id']},{course['course_name']},{assignments_str},{students_str}\n")

        print("Course details updated successfully!")


    def enroll_student_in_course(filename="courses.csv"):
        courses = load_courses(filename)
        teacher_id = input("Enter your Teacher ID: ")
        teacher_courses = [c for c in courses if c["teacher_id"] == teacher_id]

        if not teacher_courses:
            print("No courses found for this Teacher ID.")
            return

        print("\nYour Courses:")
        for i, course in enumerate(teacher_courses, 1):
            print(f"{i}. {course['course_name']}")

        choice = input("Select a course number to modify: ").strip()
        if not choice.isdigit() or not (1 <= int(choice) <= len(teacher_courses)):
            print("Invalid selection.")
            return

        selected_course = teacher_courses[int(choice) - 1]

        student_id = input("Enter Student ID to enroll: ").strip()
        if student_id not in selected_course["students"]:
            selected_course["students"].append(student_id)
            print(f"Student {student_id} enrolled successfully.")
        else:
            print(f"Student {student_id} is already enrolled.")

        with open(filename, "w") as file:
            for course in courses:
                assignments_str = "|".join([f"{a['name']}:{a['due_date']}" for a in course["assignments"]])
                students_str = "|".join(course["students"])
                file.write(f"{course['teacher_id']},{course['course_name']},{assignments_str},{students_str}\n")

        print("Enrollment updated successfully!")


    def grade_assignment(filename="grades.csv"):
        student_id = input("Enter Student ID: ")
        course_name = input("Enter Course Name: ")
        assignment_grade = input("Enter Assignment Grade: ")
        exam_grade = input("Enter Exam Grade: ")
        feedback = input("Enter Feedback: ")

        with open(filename, "a") as file:
            file.write(f"{course_name},{student_id},{assignment_grade},{exam_grade},{feedback}\n")

        print("Grade and feedback saved successfully!")


    def mark_attendance(filename="attendance.csv"):
        date = input("Enter Date (YYYY-MM-DD): ")
        day = input("Enter Day (e.g., Monday, Tuesday): ")
        course_name = input("Enter Course Name: ")
        student_id = input("Enter Student ID: ")
        status = input("Enter Attendance (Present/Absent): ").strip().capitalize()

        with open(filename, "a") as file:
            file.write(f"{date},{day},{course_name},{student_id},{status}\n")

        print("Attendance recorded successfully!")


    def generate_report(grades_file="grades.csv", attendance_file="attendance.csv"):
        student_data = {}

        with open(grades_file, "r") as file:
            for line in file:
                course_name, student_id, assignment_grade, exam_grade, feedback = line.strip().split(",")
                student_data[student_id] = {
                    "course": course_name,
                    "assignment_grade": assignment_grade,
                    "exam_grade": exam_grade,
                    "feedback": feedback,
                    "attendance": []
                }

        with open(attendance_file, "r") as file:
            for line in file:
                date, day, course_name, student_id, status = line.strip().split(",")
                if student_id in student_data:
                    student_data[student_id]["attendance"].append(f"{status} on {day}, {date}")

        print("\nStudent Performance Report:")
        for student_id, data in student_data.items():
            print(f"\nStudent ID: {student_id}")
            print(f"Course: {data['course']}")
            print(f"Assignment Grade: {data['assignment_grade']}")
            print(f"Exam Grade: {data['exam_grade']}")
            print(f"Feedback: {data['feedback']}")
            print("Attendance:", ", ".join(data["attendance"]) if data["attendance"] else "No records available.")


    def main():
        while True:
            print("\nCourse Management System")
            print("1. Create Course")
            print("2. Update Course")
            print("3. View Course Details")
            print("4. Enroll Student")
            print("5. Grade Assignment")
            print("6. Mark Attendance")
            print("7. Report Generation")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                teacher_id = input("Enter teacher ID: ")
                course_name = input("Enter course name: ")
                add_assignment_choice = input("Do you want to add an assignment? (yes/no): ")
                assignments = []
                if add_assignment_choice.lower() == "yes":
                    assignment_name = input("Enter assignment name: ")
                    due_date = input("Enter due date (yyyy-mm-dd): ")
                    add_assignment(assignments, assignment_name, due_date)
                save_to_file(teacher_id, course_name, assignments, [])

            elif choice == "2":
                update_course()

            elif choice == "3":
                view_course_details()

            elif choice == "4":
                enroll_student_in_course()

            elif choice == "5":
                grade_assignment()

            elif choice == "6":
                mark_attendance()

            elif choice == "7":
                generate_report()

            elif choice == "8":
                print("Exiting...")
                break


    main()

###############################################STUDENT#####################################################################################
def student_menu():

    Student="A student.csv"
    materials="A materials.csv"


    def initialize_files():
        with open(Student, "w") as file:
            file.write("username,password,contact,emergency,courses,grades,feedback\n")
            file.write("Daniel,123456,123-456-7890,911,Python;Math,90;85,Good\n"
                    "Hoy,654321,011-213-6780,911,Python;Math,85;90,Good\n"
                    "Liew,678900,012-679-7890,911,Python;Math,70;80,Bad\n"
                    "Foo,345678,013-897-7860,911,Python;Math,100;100,Good\n")

        with open(materials, "w") as file:
            file.write("course,material\nPython,Python_lecture.pdf\nMath,Math_assignment.docx\n")

    initialize_files()

    def read_students():
        students = {}
        with open(Student, "r") as file:
            lines = file.readlines()

        for line in lines[1:]:
            parts = line.strip().split(",")
            username, password, contact, emergency, courses, grades, feedback = parts
            students[username] = {
                "password": password, "contact": contact, "emergency": emergency,
                "courses": courses.split(";"), "grades": grades.split(";"),
                "feedback": feedback.split(";")}
        return students

    def updateinfo(username):
        students=read_students()
        print("/////////////////////////////////Update Student Information///////////////////////////////////")

        new_contact=input("Enter The New Contact for rhe Student: ")
        new_emergency=input("Enter the new emergency for the Student: ")

        print("//////////////////////////////////////////////////////////////////////////////////////////////")

        students[username]["contact"]=new_contact
        students[username]["contact"]=new_emergency

        with open(Student,'w') as file:
            file.write("username,password,contact,emergency,courses,grades,feedback\n")
            for user ,info in students.items():
                file.write(f"{user},{info['password']},{info['contact']},{info['emergency']},{';'.join(info['courses'])},{';'.join(info['grades'])},{';'.join(info['feedback'])}\n")

            print("Update Successful ^-^")

    def enroll_course(username):
        students = read_students()  # 读取学生数据

        print("/////////////////////////////////Enroll New Course///////////////////////////////////")
        new_course = input("Enter The New Course Name: ").strip()
        print("//////////////////////////////////////////////////////////////////////////////////////")


        if username not in students:
            print("The user does not exist！")
            return

        if "courses" not in students[username]:
            students[username]["courses"] = []
        if "grades" not in students[username]:
            students[username]["grades"] = []


        if new_course in students[username]["courses"]:
            print(f" You have already registered{new_course} Course")
            return


        students[username]["courses"].append(new_course)
        students[username]["grades"].append("Unrated")


        with open(Student, "w") as file:
            file.write("username,password,contact,emergency,courses,grades,feedback\n")
            for user, info in students.items():
                file.write(f"{user},{info['password']},{info['contact']},{info['emergency']},{';'.join(info['courses'])},{';'.join(info['grades'])},{';'.join(info['feedback'])}\n")

        print(f"Successfully enroll in a new course: {new_course}")


    def check_Student_grades(username):
        students=read_students()
        course = students[username]["courses"]
        grade= students[username]["grades"]

        if not course:
            print("You haven't Registered for Any Courses Yet")
            return
        print(f"{username} Grades list: ")

        for i in range(len(course)):
            if grade=="Unrated":
                print("//////////////////////////////////////////////////////////////////////////////////////")

                print(f"{course}: Is No Rating ")

                print("//////////////////////////////////////////////////////////////////////////////////////")
            else:
                print("//////////////////////////////////////////////////////////////////////////////////////")

                print(f"{course}\n{grade} Mark")

    def view_materials():
        print("\nCourse Materials：")

        materials = {}
        file_path = "materials.csv"


        with open(file_path, "r") as file:
            lines = file.readlines()

        for i in range(1, len(lines)):
            line = lines[i].strip()

            if line == "":
                continue

            parts = line.split(",")

            course = parts[0].strip()
            material = parts[1].strip()

            if course not in materials:
                materials[course] = []

            materials[course].append(material)


        if len(materials) == 0:
            print("There are no course materials available at this time.")
            return


        for course in materials:
            print(f"\n course: {course}")
            index = 1
            for file in materials[course]:
                print(f"  {index}. {file}")
                index += 1

    def submit_feedback(username):
        students=read_students()
        print("////////////////////////////////Submit Feedback System////////////////////////////////")

        feedback=input("Enter What you Want to Submit the feedback(Good or Bad): ")

        print("//////////////////////////////////////////////////////////////////////////////////////")
        if feedback=="Good" and "Bad":
            print(f"Submit Successful:{feedback}")
        else:
            feedback not in ["Good","Bad"]
            print("Submit feedback error,Please enter Good And Bad only")
            print("------------------------------------------------------------------------------------")
            return

        students[username]["feedback"].append(feedback)

        with open(Student, 'w') as file:
            file.write("username,password,contact,emergency,courses,grades,feedback\n")
            for user, info in students.items():
                file.write(f"{user},{info['password']},{info['contact']},{info['emergency']},{';'.join(info['courses'])},{';'.join(info['grades'])},{';'.join(info['feedback'])}\n")

    def login():
        students=read_students()
        print("------------------Student Login System-----------------")

        Username=input("Enter the Username: ")

        Password=input("Enter the Password: ")

        print("-------------------------------------------------------")

        if Username in students and students[Username]["password"] == Password:
            print(f"Login Successful,Welcome {Username}")
            return Username

        else:
            print("Login is Failed (Because Username or Password error)")



    def Main_menu():

        username = login()

        if not username:
            print("Login unsuccessful. Please try again.")
            return

        while True:
            print("///////////////////////////////////////////////Student Management System///////////////////////////////////////////////////////")
            print("1= Update Student Information")
            print("  ")
            print("2= Enroll New Course")
            print("  ")
            print("3= Check Course Grade")
            print("  ")
            print("4= View Materials")
            print("  ")
            print("5= Submit feedback")
            print("  ")
            print("6= Exit")
            print("---------------------------------------------------------------------------------------------------------------------------")
            select=input("Enter 1-2-3-4-5-6:  ")
            print("---------------------------------------------------------------------------------------------------------------------------")

            if select == "1":
                updateinfo(username)
            elif select =="2":
                enroll_course(username)
            elif select =="3":
                check_Student_grades(username)
            elif select == "4":
                view_materials()
            elif select =="5":
                submit_feedback(username)
            elif select == "6":
                print("Exited")
                break
            else:
                print("Enter error, Please Enter 1-2-3-4-5-6")

    Main_menu()
##############################STAFF######################################################################################################
def staff_menu():

    def student_management():
        filename = 'A student.csv'

        def display_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for row in lines:
                        print(row.strip())
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def update_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")
                return

            updateStudentrec = []

            if lines:
                updateStudentrec.append(lines[0].strip())

            srecCode = input("Enter student name: ")
            newName = input("Enter new password (or leave blank to skip): ")
            newContact = input("Enter new contact (or leave blank to skip): ")
            newEmergency = input("Enter new emergency (or leave blank to skip): ")
            newCourses = input("Enroll/Drop courses (or leave blank to skip): ")
            newGrade = input("Edit grade (or leave blank to skip): ")
            newFeedback = input("Edit student feedback (or leave blank to skip): ")

            for row in lines[1:]:
                record = row.strip().split(',')
                code = record[0]
                if code == srecCode:
                    if newName:
                        record[1] = newName
                    if newContact:
                        record[2] = newContact
                    if newEmergency:
                        record[3] = newEmergency
                    if newCourses:
                        record[4] = newCourses
                    if newGrade:
                        record[5] = newGrade
                    if newFeedback:
                        record[6] = newFeedback

                updateStudentrec.append(','.join(record))

            with open(filename, 'w') as file:
                for line in updateStudentrec:
                    file.write(line + "\n")

            print("\nUpdated table:")
            display_table(filename)

        def add_row(filename):
            try:
                with open(filename, 'a') as file:
                    new_name = input("Enter new student name: ")
                    new_password = input("Enter new password: ")
                    new_contact = input("Enter new contact: ")
                    new_emergency = input("Enter new emergency contact: ")
                    new_courses = input("Enter enrolled courses: ")
                    new_grade = input("Enter grade: ")
                    new_feedback = input("Enter student feedback: ")

                    new_row = [new_name, new_password, new_contact, new_emergency, new_courses, new_grade, new_feedback]
                    file.write(','.join(new_row) + "\n")

                print("\nNew row added:")
                display_table(filename)
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def main():
            while True:
                print("\nSelect an option:")
                print("1. Display Table")
                print("2. Update Row")
                print("3. Add Row")
                print("4. Exit")

                choice = input("Enter your choice (1, 2, 3, or 4): ")

                if choice == '1':
                    print("\nCurrent table:")
                    display_table(filename)
                elif choice == '2':
                    update_table(filename)
                elif choice == '3':
                    add_row(filename)
                elif choice == '4':
                    print("Exiting program.")
                    break
                else:
                    print("Enter a valid input.")

        main()
    ###
    def timetable_management():
        filename = 'ttable2.csv'

        def display_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for row in lines:
                        print(row.strip())
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def update_table(filename):

            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")
                return

            updateStudentime = []

            stimeCode = input("Enter class code: ")
            newName = input("Enter new class name (or leave blank to skip): ")
            newData1 = input("Enter new timetable data1 (or leave blank to skip): ")
            newData2 = input("Enter new timetable data2 (or leave blank to skip): ")
            newData3 = input("Enter new timetable data3 (or leave blank to skip): ")
            newLCTR = input("Enter new LCTR (or leave blank to skip): ")

            updateStudentime.append(lines[0].strip())

            for i, row in enumerate(lines[1:], start=1):
                    record = row.strip().split(',')
                    code = record[0]
                    if code == stimeCode:
                        if newName:
                            record[1] = newName
                        if newData1:
                            record[2] = newData1
                        if newData2:
                            record[3] = newData2
                        if newData3:
                            record[4] = newData3
                        if newLCTR:
                            record[5] = newLCTR

                    updateStudentime.append(','.join(record))

            with open(filename, 'w') as file:
                for line in updateStudentime:
                    file.write(line + "\n")

            print("\nUpdated table:")
            display_table(filename)

        def add_row(filename):
            try:
                with open(filename, 'a') as file:
                    new_code = input("Enter new class code: ")
                    new_name = input("Enter new class name: ")
                    new_data1 = input("Enter new timetable data1: ")
                    new_data2 = input("Enter new timetable data2: ")
                    new_data3 = input("Enter new timetable data3: ")
                    new_lctr = input("Enter new LCTR: ")

                    new_row = [new_code, new_name, new_data1, new_data2, new_data3, new_lctr]
                    file.write(','.join(new_row) + "\n")

                print("\nNew row added:")
                display_table(filename)
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def main():
            while True:
                print("\nSelect an option:")
                print("1. Display Table")
                print("2. Update Row")
                print("3. Add Row")
                print("4. Exit")

                choice = input("Enter your choice (1, 2, 3, or 4): ")

                if choice == '1':
                    print("\nCurrent table:")
                    display_table(filename)
                elif choice == '2':
                    update_table(filename)
                elif choice == '3':
                    add_row(filename)
                elif choice == '4':
                    print("Exiting program.")
                    break
                else:
                    print("Enter a valid input.")

        main()
    ###

    def resource_allocation():
        filename = 'rsctable2.csv'

        def display_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for row in lines:
                        print(row.strip())
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def update_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")
                return

            updatersc = []

            if lines:
                updatersc.append(lines[0].strip())

            rscName = input("Enter class name: ")
            newData1 = input("Edit resource for class data1 (or leave blank to skip): ")
            newData2 = input("Edit resource for class data2 (or leave blank to skip): ")
            newData3 = input("Edit resource for class data3 (or leave blank to skip): ")

            for row in lines[1:]:
                record = row.strip().split(',')
                name = record[0]
                if name == rscName:
                    if newData1:
                        record[1] = newData1
                    if newData2:
                        record[2] = newData2
                    if newData3:
                        record[3] = newData3

                updatersc.append(','.join(record))

            with open(filename, 'w') as file:
                for line in updatersc:
                    file.write(line + "\n")

            print("\nUpdated table:")
            display_table(filename)

        def add_row(filename):
            try:
                with open(filename, 'a') as file:
                    new_name = input("Enter new class name: ")
                    new_data1 = input("Enter new resource data1: ")
                    new_data2 = input("Enter new resource data2: ")
                    new_data3 = input("Enter new resource data3: ")

                    new_row = [new_name, new_data1, new_data2, new_data3]
                    file.write(','.join(new_row) + "\n")

                print("\nNew row added:")
                display_table(filename)
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def main():
            while True:
                print("\nSelect an option:")
                print("1. Display Table")
                print("2. Update Row")
                print("3. Add Row")
                print("4. Exit")

                choice = input("Enter your choice (1, 2, 3, or 4): ")

                if choice == '1':
                    print("\nCurrent table:")
                    display_table(filename)
                elif choice == '2':
                    update_table(filename)
                elif choice == '3':
                    add_row(filename)
                elif choice == '4':
                    print("Exiting program.")
                    break
                else:
                    print("Enter a valid input.")

        main()
    ###

    def event_management():
        filename = 'eventt2.csv'

        def display_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for row in lines:
                        print(row.strip())
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def update_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")
                return

            updateevt = []

            if lines:
                updateevt.append(lines[0].strip())

            evtName = input("Enter curricular name: ")
            newData1 = input("Enter new location (or leave blank to skip): ")
            newData2 = input("Enter new time (or leave blank to skip): ")
            newData3 = input("Enter new event (or leave blank to skip): ")

            for row in lines[1:]:
                record = row.strip().split(',')
                name = record[0]
                if name == evtName:
                    if newData1:
                        record[1] = newData1
                    if newData2:
                        record[2] = newData2
                    if newData3:
                        record[3] = newData3

                updateevt.append(','.join(record))

            with open(filename, 'w') as file:
                for line in updateevt:
                    file.write(line + "\n")

            print("\nUpdated table:")
            display_table(filename)

        def add_row(filename):
            try:
                with open(filename, 'a') as file:
                    new_name = input("Enter new curricular name: ")
                    new_data1 = input("Enter new location: ")
                    new_data2 = input("Enter new time: ")
                    new_data3 = input("Enter new event: ")

                    new_row = [new_name, new_data1, new_data2, new_data3]
                    file.write(','.join(new_row) + "\n")

                print("\nNew row added:")
                display_table(filename)
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def main():
            while True:
                print("\nSelect an option:")
                print("1. Display Table")
                print("2. Update Row")
                print("3. Add Row")
                print("4. Exit")

                choice = input("Enter your choice (1, 2, 3, or 4): ")

                if choice == '1':
                    print("\nCurrent table:")
                    display_table(filename)
                elif choice == '2':
                    update_table(filename)
                elif choice == '3':
                    add_row(filename)
                elif choice == '4':
                    print("Exiting program.")
                    break
                else:
                    print("Enter a valid input.")

        main()
    ###

    def communications():
        filename = 'contacts.csv'

        def display_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    for row in lines:
                        print(row.strip())
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def update_table(filename):
            try:
                with open(filename, 'r') as file:
                    lines = file.readlines()
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")
                return

            updatecom = []

            if lines:
                updatecom.append(lines[0].strip())

            comid = input("Enter contact id: ")
            newData1 = input("Edit type (or leave blank to skip): ")
            newData2 = input("Edit name (or leave blank to skip): ")
            newData3 = input("Edit HPnum (or leave blank to skip): ")

            for row in lines[1:]:
                record = row.strip().split(',')
                name = record[0]
                if name == comid:
                    if newData1:
                        record[1] = newData1
                    if newData2:
                        record[2] = newData2
                    if newData3:
                        record[3] = newData3

                updatecom.append(','.join(record))

            with open(filename, 'w') as file:
                for line in updatecom:
                    file.write(line + "\n")

            print("\nUpdated table:")
            display_table(filename)

        def add_row(filename):
            try:
                with open(filename, 'a') as file:
                    new_name = input("Enter new id num: ")
                    new_data1 = input("Enter new recipient type: ")
                    new_data2 = input("Enter new recipient name: ")
                    new_data3 = input("Enter new hp number: ")

                    new_row = [new_name, new_data1, new_data2, new_data3]
                    file.write(','.join(new_row) + "\n")

                print("\nNew row added:")
                display_table(filename)
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found.")

        def main():
            while True:
                print("\nSelect an option:")
                print("1. Display Table")
                print("2. Update Row")
                print("3. Add Row")
                print("4. Exit")

                choice = input("Enter your choice (1, 2, 3, or 4): ")

                if choice == '1':
                    print("\nCurrent table:")
                    display_table(filename)
                elif choice == '2':
                    update_table(filename)
                elif choice == '3':
                    add_row(filename)
                elif choice == '4':
                    print("Exiting program.")
                    break
                else:
                    print("Enter a valid input.")

        main()
    ###

    def login():
        users = {"staff": "12345",}

        username = input("Username: ")
        password = input("Password: ")

        if username in users and users[username] == password:
            print("Login successful!")
            return True
        else:
            print("Login failed. Incorrect username or password.")
            return False

    ###

    def main():
        if not login():
            return
        while True:
            print("\nSelect an option:")
            print("1. Student Management")
            print("2. Timetable Management")
            print("3. Resource Allocation")
            print("4. Event Management")
            print("5. Communication")
            print("6. Exit")

            choice = input("Enter your choice (1, 2, 3, 4, 5, or 6): ")

            if choice == '1':
                student_management()
            elif choice == '2':
                timetable_management()
            elif choice == '3':
                resource_allocation()
            elif choice == '4':
                event_management()
            elif choice == '5':
                communications()
            elif choice == '6':
                print("Exiting program.")
                break
            else:
                print("Enter a valid input.")

    main()
########################################################################################################################################
print ("Menu")
print ("i. Admin")
print ("ii. Student")
print ("iii. Teacher")
print ("iv. Staff")

opt = int(input("Enter 1-4: "))
if opt == 1:
    admin_menu()
elif opt == 2:
    student_menu()
elif opt == 3:
    teacher_menu()
elif opt == 4:
    staff_menu()
else:
    print("Enter valid number")