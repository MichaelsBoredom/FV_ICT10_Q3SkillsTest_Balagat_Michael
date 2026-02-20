from pyscript import display, document

def create_account(e): # event handler function for the button click
    document.getElementById("output1").innerHTML = ' ' # this is to clear the output area before displaying new messages
    username = document.getElementById("input1").value # to get the value of the username input field
    password = document.getElementById("input2").value # as well as the password input field

    if len(username) < 7: # less than 7 characters long
        document.getElementById("output1").innerHTML = "Username must be at least 7 characters long."  # this is to check if the username is less than 7 characters long
    elif len(password) < 10: # less than 10
        document.getElementById("output1").innerHTML = "Password must be at least 10 characters long." # this is to check if the password is less than 10 characters long
    elif password.isdigit(): # using .isdigit() is a method that returns true if all the characters in the string are digits, otherwise it returns false. this is to check if the password contains only numbers.
        document.getElementById("output1").innerHTML = "Password must contain at least one letter." # this is to check if the password contains only numbers for the isdigit() method
    elif password.isalpha(): # using .isalpha() is a method that returns true if all the characters in the string are letters, otherwise it returns false. this is to check if the password contains only letters.
        document.getElementById("output1").innerHTML = "Password must contain at least one number." # this is to check if the password contains only letters for the isalpha() method
    else:
        document.getElementById("output1").innerHTML = " " # this is to clear the output area before displaying the success message
        display("Account created successfully", target="output1") # this is for to display tbe message (I will remember this line of code for future reference)