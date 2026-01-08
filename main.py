from pyscript import document, display

def solve_average(e):

    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    passed = 75

    result = (num1 + num2) / 2
    #This code solves for the average of the inputted quiz scores
    display(result, target="output1")


    if result >= passed:
        result= '✅ Passed'

    else:
        result ='❌ Failed'

    display(result, target="output2")
    #With this code, it will display "✅ Passed" if the "result" is greater than or equal to "passed" if not, it will display "❌ Failed" because it did not meet the "if" condition.

