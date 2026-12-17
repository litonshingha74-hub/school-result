def get_grade(marks):
    if marks >=80:
        return "A+", 5.00
    elif marks>=70:
        return "A",4.00
    elif marks>=60:
        return "A-",3.50
    elif marks>=50:
        return "B",3.00
    elif marks>=40:
        return "C",2.00
    elif marks>=33:
        return "D",1.00
    else:
        return"F",0.00
s = int(input("koto jon student?"))
while s<0:
    s = int(input("negative hota para na , abar din :"))
if s ==0:
        print("kono student ny")
else:
    total = 0
    highest = -1
    lowest =101
    highest_name =""
    lowest_name =""
    pass_count = 0
    fail_count = 0
    a_plus_count = 0
    results = []    

    for i in range(s):
        name= input(f"student {i+1} ar name: ")
        marks= int(input(f"{name} ar number (0-100): "))

        while marks < 0 or marks > 100:
            print("wrong number! 0 thaka 100 ar modda din")
            marks= int(input(f"{name} ar number (0-100): "))

        grade,gpa = get_grade(marks)
        results.append( (name,marks,grade,gpa) )
        total = total + marks
            
        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

        if grade == "F":
            fail_count = fail_count + 1
        else:
            pass_count = pass_count + 1

        if grade == "A+":
            a_plus_count = a_plus_count + 1

        print("\n" + "=" * 40)
        print(f"{'name':<10} {'marks':<8} {'grade':<8} {'GPA':<6}  ")
        print("-" * 40)
        for name, marks, grade, gpa in results:
            print(f"{name:<10}{marks:<8}{grade:<8}{gpa:<6.2f}")
        print("=" * 40)

        average = total / s
        print(f"class ar average number {average :.2f}")
        print(f"class highest marks {highest_name} {highest}")
        print(f"class lowest name {lowest_name} {lowest}")
        print(f"pass {pass_count} jon , fail {fail_count} jon")
        print(f"A+ payaca {a_plus_count} jon")







        

            




        

