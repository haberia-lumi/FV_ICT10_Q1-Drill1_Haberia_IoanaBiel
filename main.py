from pyscript import display, document

#string variables
passed = "Passed"
failed = "Failed"

#getting inputed values
def adding_numbers(e):  
  grade1 = float(document.getElementById("score1").value)
  grade2 = float(document.getElementById("score2").value)
  
  #setting limit 
  if grade1 > 100 or grade2 > 100:
    document.getElementById("result").innerText = "❌ Error: Grades must not be greater than 100"

  #formula
  else:
    added = grade1 + grade2
    average = added / 2

    #display pass or fail
    passfail = passed if average >=75 else failed

    #display computed average
    document.getElementById("result").innerText = f"Average: {average}\n Status: {passfail}"


