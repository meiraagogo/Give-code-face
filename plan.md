
BEGIN

    DISPLAY "Enter your name"
    INPUT student_name

    TRY

        DISPLAY "Enter your Course 1 score"
        INPUT score1

        DISPLAY "Enter your Course 2 score"
        INPUT score2

        DISPLAY "Enter your Course 3 score"
        INPUT score3

        IF score1 is less than 0 OR greater than 100
           OR score2 is less than 0 OR greater than 100
           OR score3 is less than 0 OR greater than 100 THEN

            DISPLAY "Invalid input! Scores must be between 0 and 100."

        ELSE

            DEFINE FUNCTION get_grade(score)

                IF score >= 80 THEN
                    RETURN "A"

                ELSE IF score >= 70 THEN
                    RETURN "B"

                ELSE IF score >= 60 THEN
                    RETURN "C"

                ELSE IF score >= 50 THEN
                    RETURN "D"

                ELSE
                    RETURN "F"

                END IF

            END FUNCTION

            SET grade1 = get_grade(score1)
            SET grade2 = get_grade(score2)
            SET grade3 = get_grade(score3)

            IF score1 >= 50 THEN
                SET result1 = "Pass"
            ELSE
                SET result1 = "Fail"
            END IF

            IF score2 >= 50 THEN
                SET result2 = "Pass"
            ELSE
                SET result2 = "Fail"
            END IF

            IF score3 >= 50 THEN
                SET result3 = "Pass"
            ELSE
                SET result3 = "Fail"
            END IF

            SET average = (score1 + score2 + score3) / 3

            IF average >= 50 THEN
                SET overall_result = "Overall Pass"
            ELSE
                SET overall_result = "Overall Fail"
            END IF

            DISPLAY "GRADE REPORT"
            DISPLAY student_name

            DISPLAY score1, grade1, result1
            DISPLAY score2, grade2, result2
            DISPLAY score3, grade3, result3

            DISPLAY average
            DISPLAY overall_result

        END IF

    CATCH ValueError

        DISPLAY "Invalid input! Please enter numbers for all scores."

    END TRY

END
