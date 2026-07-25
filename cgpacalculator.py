class sgpa:
    def __init__(self):
        self.name=""
        self.gpa=0.0
        self.total_credit_hours=0

    def calculate_GPA(self):
        self.name = input("Enter your semester name (e.g: Fall 2025, Spring 2026):- ")
        course = {}
        sum_of_credithours = 0

        n = int(input("enter how many courses you want to add:- "))
        for i in range(n):

            subject = input(f"Enter your subject {i + 1} name:- ")
            grade = input("Enter your grade:- ")
            credit_hours = int(input("Enter credit hour of course: "))

            if grade == "A+":
                grade_point = 4.0
            elif grade == "A":
                grade_point = 4.0
            elif grade == "A-":
                grade_point = 3.67
            elif grade == "B+":
                grade_point = 3.33
            elif grade == "B":
                grade_point = 3.0
            elif grade == "B-":
                grade_point = 2.67
            elif grade == "C+":
                grade_point = 2.33
            elif grade == "C":
                grade_point = 2.0
            elif grade == "C-":
                grade_point = 1.67
            elif grade == "D+":
                grade_point = 1.33
            elif grade == "D":
                grade_point = 1.0
            elif grade == "F":
                grade_point = 0.0
            else:
                print("You entered invalid grade..")
                grade_point = 0.0     

            sum_of_credithours = sum_of_credithours + credit_hours
            course[subject] = grade_point * credit_hours
        
        self.gpa = sum(course.values()) / sum_of_credithours
        self.total_credit_hours=sum_of_credithours
        print(f"Your SGPA of semester {self.name} is {self.gpa:.2f}")

class CGPA():

    def Calculate_GPA(self):
        total_points=0.0
        total_crd_hours=0
        no_of_semesters=int(input("Enter no. of semesters:-"))
        for i in range(no_of_semesters):
            gpa=float(input(f"Enter gpa of semester {i + 1}:-"))
            crd_hours=int(input(f"Enter Credit hours of semester {i + 1}:-"))
            total_points+=gpa*crd_hours
            total_crd_hours+=crd_hours

        cgpa=total_points/total_crd_hours
        print(f"\nYour overall CGPA of sememster {no_of_semesters} is {cgpa:.2f}")
            

    

    def calculate_GPA(self):
        total_points=0.0
        total_crd_hours=0
        semesters=[]
        
        no_of_semesters=int(input("Enter number of semesters:-"))
        for i in range(no_of_semesters):
            s=sgpa()
            s.calculate_GPA()
            semesters.append(s)

        for i in semesters:
            total_points+=i.gpa*i.total_credit_hours
            total_crd_hours+=i.total_credit_hours
        cgpa=total_points/total_crd_hours
        print(f"\nYour overall CGPA is {cgpa:.2f}")




c=CGPA()



    # def calculate_GPA(self):
    #      no_of_semester=int(input("Enter number of sememsters:-"))
    #      total_gpa=0.00
        
    #      for i in range(no_of_semester):
    #           gpa=float(input(f"Enter Sgpa of Semester {i + 1}:-"))
    #           total_gpa=total_gpa+gpa
    #           credits_hours=
 

   




s = sgpa()



while True:
    print("Enter 1 for SGPA Calculator:-")
    print("Enter 2 for CGPA calculator:-")

    choice = int(input("Enter your choice:- "))
    if choice == 1:
            s.calculate_GPA()
    elif choice == 2:
            print("Press 1 if you know sgpa of your sememsters..")
            print("Press 2 if you manually calculate sgpa of your sememsters..")
            Choice=int(input("Enter your choice:-"))
            if Choice == 1:
                c.Calculate_GPA()
            elif Choice == 2:
                c.calculate_GPA()
            else:
                print("Invalid Choice")
             
    elif choice == 3:
            print("Exiting......")
            break
    else:
            print("invalid Choice.....")  
      
    