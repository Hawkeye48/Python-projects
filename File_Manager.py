#!/usr/bin/env python3

#This code can read and write to a file

while True:
    primary_answer = input("Would you like to open a file or make a new one? (open/new): ").strip().lower()

    if primary_answer == 'open':
        filename = input("Name the file you want to open: ").strip()
        try:
            with open(filename, 'r') as myfile:
                content = myfile.read()
                print("----- File Start -----")
                print(content)
                print("------ File End ------")
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
            create = input("Create this file? (yes/no): ").strip().lower()
            if create != 'yes':
                print("This program will now stop")
                break

        user_input = input("Do you want to write to this file? (yes/no): ").strip().lower()
        if user_input == 'yes':
            with open(filename, 'w') as myfile:
                text = input("Enter text to write: ")
                myfile.write(text)
            print("File written successfully")
        print("This program will now stop")
        break

    elif primary_answer == 'new':
        new_filename = input("Name your new file: ").strip()
        with open(new_filename, 'w') as myfile:
            text = input("Write something to your new file: ")
            myfile.write(text)
        print("File created and written successfully")
        print("This program will now stop")
        break