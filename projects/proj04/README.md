# Test Number 1: Add a new human    
Inputs:
    First Name(str): Bobby  
    Last Name(str): Lee
    Age(str): 57
  Output:
    Human added successfully!
    Name:      Bobby Lee
    Age:       57
    ID:        7666
    Email:     bobby.lee7666@marsmission.com
    Password:  h9$S2Q!$
    Pod:       Pod B - 4
    Note:      Is a published author.
   
    
    
   #2
   Inputs:
     First name(str): 211 or (symbol)
  Output:
     Invalid name. Please use letters only.
     (Prompt) First Name

  #3
  Inputs:
    Age(str) = 0 or letter or symbol or negative number(-1,-2,-3,-4)
  Output:
    Invalid age. Please enter a valid number.
    (prompt) Age: 


# Test Number 2: Search for a human
  Inputs:
    Last Name(str): Snow

  Output:
    Snow, John | Pod: Pod A - 1
    Notes: Claims to have seen a UFO once.

  Input:
    Last Name(str): (Name that does not exist or letter and symbols) 

  Output:
    No humans found with that last name.

# Test Number 3: Admin Report

  Inputs:
    password(str): (wrong password)

  output:
    Incorrect password. Access denied.

  Inputs:
    password = Mars2026

  Output:
    Displays the report in columns:
      ID
      First Name
      Last Name
      Email
      Password
    
