# Starting file for PROJECT 4
# Include your course number, student first and last name, and date in the comment header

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
         "Former Olympic swimmer.", "Can speal 5 Languages.", "Can play the piano, guitar, and drums.",
         "Has a pet tarantula.", "Has a collection of rare coins.", "Is a certified scuba diver.",
         "Has a black belt in karate.", "Is a published author.", "Has a photographic memory."]




def id_generator(humans):
    # Generate a random ID between 1000 and 9999
    human_id = str(random.randint(1000, 9999))
    id_exists = True
    while id_exists == True:
        id_exists = False
        for i in humans:
            if i[0] == human_id:
                id_exists = True
        if id_exists == True:
            human_id = str(random.randint(1000, 9999))
    return human_id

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

def assign_pod(humans):
    for i in pods:
        for spot in range(1, pod_rooms + 1):
            room = "Pod " + i + str(spot)
            room_taken = False

            for human in humans:
                if human[6] == room:
                    room_taken = True
            
            if room_taken == False:
                return room
    return ""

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
    while age == "":
        age = input("Age: ").strip()
        if age.isdigit() == False:
            print("Invalid age. Please enter a valid number.")
            age = ""

    # ID generator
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

def list_humans():
    humans = []

    file = open(file_name, "r", newline="")
    for row in csv.reader(file):
        humans.append(row)
    file.close()

    print("\n-------- List of Humans --------")
    print(f"{"Name":<25}{"Email":<30}{"Age":<5}{"Pod":<10}")
    print("-" * 70)

    for i in humans:
        full_name = i[1] + " " + i[2]
        print(f"{full_name:<25}{i[4]:<30}{i[3]:<5}{i[6]:<10}")
    print("-" * 70)
    print(f"Total Humans: {len(humans)}")




    
def main():
    file = open(file_name, "a", newline="")
    file.close()

    choice = ""
    choice = input("\nWould you like to add a human? (Y/N): ").strip().upper()
    if choice == "1":
        add_human()
    else:
        print("Exiting program.")


if __name__ == "__main__":
    main() 

