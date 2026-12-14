# Starting file for PROJECT 4
# Include your course number, student first and last name, and date in the comment header

# Manav Patel, 12/13/26, CS31, Human Mission to Mars
# Admin Password is: Mars2026

import csv
import random

file_name = "human_records.csv"

pods = ["A", "B", "C"]
pod_rooms = 8

# Characters for Password
lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*?"

notes = ["Claims to have seen a UFO once.", "Grows their own vegetables in the greenhouse.", 
         "Former Olympic swimmer.", "Can speak 5 Languages.", "Can play piano, guitar, and drums.",
         "Has a pet tarantula.", "Has a collection of rare coins.", "Is a certified scuba diver.",
         "Has a black belt in karate.", "Is a published author.", "Has a photographic memory.",
         "Used to be a professional Chef in Paris.", "Has a degree in Astrophysics.", "Has Mastered 3 diffent martial arts."]

# Password for admin is Mars2026
admin_password = "Mars2026"


# Function to genarate and assign a random id when a human is creaated
def id_generator(humans):
    # Generate a random ID between 1000 and 9999
    human_id = str(random.randint(1000, 9999))

    # Check to see if id is already assigned if so assign a diffrent one
    id_exists = True
    while id_exists == True:
        id_exists = False
        for i in humans:
            if i[0] == human_id:
                id_exists = True
        if id_exists == True:
            human_id = str(random.randint(1000, 9999))
    return human_id

# Function to genarate a random password 
def password_generator():
    password = []
    password.append(random.choice(lowercase))
    password.append(random.choice(uppercase))
    password.append(random.choice(numbers))
    password.append(random.choice(symbols))

    while len(password) < 8:
        password.append(random.choice(lowercase + uppercase + numbers + symbols))

    random.shuffle(password)
    return "".join(password)

# Function to assign a pod 
def assign_pod(humans):

    # Loop to check for the avaible pod room
    for i in pods:
        for spot in range(1, pod_rooms + 1):
            room = "Pod " + i + " - " + str(spot)
            room_taken = False

            for human in humans:
                if human[6] == room:
                    room_taken = True
            
            if room_taken == False:
                return room
    return ""

# Add a human useing inputs for first and last name, age and write it into the csv file
def add_human():
    humans = []

    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    # Check to see if the pods are full
    if len(humans) >= pod_rooms * len(pods):
        print("All pods are full. Cannot add more humans.")
        return

    print("\n-------- Add Human --------")

    # Get the name & age for the new human to be added
    first_name = ""
    while first_name == "":
        first_name = input("First Name: ").strip()
        if first_name.isalpha() == False:
            print("Invalid name. Please use letters only.")
            first_name = ""
    first_name = first_name.capitalize()

    last_name = ""
    while last_name == "":
        last_name = input("Last Name: ").strip()
        if last_name.isalpha() == False:
            print("Invalid name. Please use letters only.")
            last_name = ""
    last_name = last_name.capitalize()

    age = ""
    while age == "" or age == "0":
        age = input("Age: ").strip()
        if age.isdigit() == False:
            print("Invalid age. Please enter a valid number.")
            age = ""
        if age == "0":
            print("Invalid age. Please enter a valid number.")
            age = ""


    # Call the funtions for random id password and pod
    id = id_generator(humans)

    password = password_generator()

    pod = assign_pod(humans)

    # Email generator
    email = first_name.lower() + "." + last_name.lower() + id + "@marsmission.com"

    # Random Note
    note = random.choice(notes)


    # Save this information into the CSV file 
    humans.append([id, first_name, last_name, age, email, password, pod, note])

    file = open(file_name, "w", newline="")
    writer = csv.writer(file)
   

    for row in humans:
        writer.writerow(row)
    file.close()

    print("\nHuman added successfully!")
    print("Name:      " + first_name + " " + last_name)
    print("Age:       " + age)
    print("ID:        " + id)
    print("Email:     " + email)
    print("Password:  " + password)
    print("Pod:       " + pod)
    print("Note:      " + note)

# Function to create a list of the humans with: name Email, age, and pod num.
def list_humans():
    humans = []
    # get the information from the csv file
    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    # Display the list
    print("\n------------------                   List of Humans                    ------------------")
    print(f"{'Name':<25}{'Email':<45}{'Age':<7}{'Pod':<10}")
    print("-" * 90)

    for i in humans:
        full_name = i[1] + " " + i[2]
        print(f"{full_name:<25}{i[4]:<45}{i[3]:<7}{i[6]:<10}")
    print("-" * 90)
    print(f"Total Humans: {len(humans)}")

# Function to find human info acording to last name: Name, Pod and the note
def search():
    humans = []

    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()
   
    search_last_name = input("\nEnter the last name of the human to search for: ").strip().lower()

    found = 0
    print()

    # Loop to check if the last name exist
    for i in humans:
        if i[2].lower() == search_last_name:
            if found == 0:
                print("Starting search for humans with last name: " + "'"+search_last_name.capitalize()+"'...")
                print()
            

            print(i[2] + ", " + i[1] + " | Pod: " + i[6])

            print("Notes: " + i[7])
            found += 1
    
    if found == 0:
        print("No humans found with that last name.")
    else:
        print()
        print("Search completed successfully.")

# Function to display information about the pods: Number of people assigned to each pod and spaces left 
def living_pod_search():
    humans = []

    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    print("\n--------  Living Pod Report  --------")
    print(f"{'Pod':<15}{'Assigned':<12}{'Available':<12}")
    print("-" * 40)

    # Loop to check how many pods are assinged 
    for i in pods:
        assigned = 0
        for h in humans:
            if h[6].startswith("Pod " + i + ""):
                assigned += 1
        print(f"Pod {i:<12}{assigned:<12}{pod_rooms - assigned}")

# Function for admin report(can only run if correct password is entered): showing id number, first/last name, email and password
def admin_report():
    print()
    password = input("Enter admin password: ")

    if password != admin_password:
        print("Incorrect password. Access denied.")
        return

    humans = []
    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    print("\n------------------                               Admin Report                              -----------------")

    print(f"{'ID':<10}{'First':<25}{'Last':<20}{'Email':<45}{'Password':<20}")
    print("-" * 108)

    for i in humans:
        print(f"{i[0]:<10}{i[1]:<25}{i[2]:<20}{i[4]:<45}{i[5]:<20}")

# Function to delete a Human record from the csv file by ID# 
def delete():
    humans = []
    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    print("\n-------- Delete Human Record --------")

    for i in humans:
        print(f"{i[0]} - {i[1]} {i[2]}")

    delete_id = input("Enter the ID of the human to delete: ").strip().lower()

    #  For loop to find if the Id is assigned
    for i in humans:
        if i[0] == delete_id:
            confirm = input(f"Are you sure you want to delete {i[1]} {i[2]}? (Y/N): ").strip().upper()

            # If the user confirms remove the id and update the csv file
            if confirm == "Y":
                humans.remove(i)

                file = open(file_name, "w", newline="")
                writer = csv.writer(file)
                for row in humans:
                    writer.writerow(row)
                file.close()
                print(f"{i[1]} {i[2]} has been deleted.")
            else:
                print("Deletion cancelled.")
            return
    print("No human found with that ID.")

# Sample data 
sample_data = [["1241", "John", "Snow", "36","john.snow1241@marsmission.com", "D*3fagH1",  "Pod A - 1", "Claims to have seen a UFO once."],
            ["1821", "Mark", "Zuckerberg", "38", "mark.zuckerberg1821@marsmission.com", "L$5h!kP9",  "Pod A - 2", "Has a pet tarantula."],
            ["7642", "Neil", "Armstrong", "45", "neil.armstrong7642@marsmission.com", "M$6i!lQ0", "Pod A - 3", "Has a photographic memory."],
            ["4692", "Jose", "Garcia", "38", "jose.garcia4692@marsmission.com", "N$$7jmR1", "Pod A - 4", "Has a collection of rare coins."],
            ["9821", "Mary", "Johnson", "35", "mary.johnson9821@marsmission.com", "O$8k!nS2", "Pod A - 5", "Can play piano, guitar, and drums."],
            ["6152", "Linda", "Williams", "40", "linda.williams6152@marsmission.com", "P$9l!oT3", "Pod A - 6", "Is a published author."],
            ["2383", "James", "Brown", "41", "james.brown2383@marsmission.com", "Q$0m!pU4", "Pod A - 7", "Grows their own vegetables in the greenhouse."],
            ["8741", "Christopher", "Davis", "39", "christopher.davis8741@marsmission.com", "R$1n!qV5", "Pod A - 8", "Can speak 5 Languages."],
            ["5462", "Sarah", "Miller", "37", "sarah.miller5462@marsmission.com", "S$2o!rW6", "Pod B - 1", "Has a black belt in karate."],
            ["3214", "David", "Wilson", "43", "david.wilson3214@marsmission.com", "T$3pasX7", "Pod B - 2", "Used to be a professional Chef in Paris."],
            ["7821", "Jessica", "Moore", "36", "jessica.moore7821@marsmission.com", "U$wq!tY8", "Pod B - 3", "Has a degree in Astrophysics."]]

# Function for a random special mission: Pick 2-4 random people and a random planet             
def special_mission():
    humans = []
    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    # Check if there are enough people to start a mission
    if len(humans) < 2:
        print("Not enough humans to select for a special mission.")
        return

    team = random.randint(2, 4)

    # Randomly select the humans and make sure there are enough people avalile acording to the team size
    if team > len(humans):
        team = len(humans)
    team = random.sample(humans, team)
    planet = random.choice(["Venus", "Jupiter", "Saturn", "Neptune", "Pluto", "Kepler-36b", "Kepler-36c", "WASP-76b", "PSR B1257" ])

    print()
    print("****** Special Mission To " + planet.upper() + " ********")

    print("The following humans have been selected for this special mission:")

    for i in team:
        print(" - " + i[1] + " " + i[2] )

    file = open(file_name, "w", newline="")
    writer = csv.writer(file)
    for row in humans:
        writer.writerow(row)
    file.close()
    print("Special mission team has been selected.")

# Menu system
def menu():
    print()
    print("============================================================================")
    print("                     MARS MISSION - HUMAN MANAGEMENT SYSTEM                 ")
    print("============================================================================")
    print("1. Add a new Human")
    print("2. List all Humans")
    print("3. Search for a Human by Last Name")
    print("4. Living Pod Report")
    print("5. Administrator Report")
    print("6. Delete a Human Record")
    print("7. Special Mission Team Selection")
    print("8. Exit")


def main():
    file = open(file_name, "a", newline="")
    file.close()

    # Write the sample data if the csv file is empty
    file = open(file_name, "r", newline="")
    if file.read() == "":
        file.close()
        file = open(file_name, "w", newline="")
        writer = csv.writer(file)
        for row in sample_data:
            writer.writerow(row)
        file.close()

    choice = ""
    while choice != "8":
        menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            add_human()
        elif choice == "2":
            list_humans()
        elif choice == "3":
            search()
        elif choice == "4":
            living_pod_search()
        elif choice == "5":
            admin_report()
        elif choice == "6":
            delete()
        elif choice == "7":
            special_mission()
        elif choice == "8":
            print("Exiting the program. Goodbye!")
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main() 

