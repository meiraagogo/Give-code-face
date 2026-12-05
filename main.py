student_name = input("Enter your name: ")

try:
    score1 = float(input("Enter your Course 1 score: "))
    score2 = float(input("Enter your Course 2 score: "))
    score3 = float(input("Enter your Course 3 score: "))
    
    if (score1 < 0 or score1 > 100 or
        score2 < 0 or score2 > 100 or
        score3 < 0 or score3 > 100):
        
        print("Invalid input! Scores must be between 0 and 100.")
        
    else:
        def get_grade(score):
            if score >= 80:
                return "A"
            elif score >= 70:
                return "B"
            elif score >= 60:
                return "C"
            elif score >= 50:
                return "D"
            else:
                return "F"

        
        grade1 = get_grade(score1)
        grade2 = get_grade(score2)
        grade3 = get_grade(score3)

        
        if score1 >= 50:
            result1 = "Pass"
        else:
            result1 = "Fail"

        if score2 >= 50:
            result2 = "Pass"
        else:
            result2 = "Fail"

        if score3 >= 50:
            result3 = "Pass"
        else:
            result3 = "Fail"

        
        average = (score1 + score2 + score3) / 3

        
        if average >= 50:
            overall_result = "Overall Pass"
        else:
            overall_result = "Overall Fail"

        
        print("\n----- GRADE REPORT -----")
        print("Student:", student_name)

        print("Course 1:", score1, "| Grade:", grade1,
              "| Result:", result1)
        print("Course 2:", score2, "| Grade:", grade2,
              "| Result:", result2)
        print("Course 3:", score3, "| Grade:", grade3,
              "| Result:", result3)

        print("Average:", round(average, 2))
        print("Final Verdict:", overall_result)

except ValueError:
    print("Invalid input! Please enter numbers for all scores.")
