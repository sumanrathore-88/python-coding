print("Welcome to Indixpert! Please register or signin.\n")


emails = []
usernames = []
passwords = []
addresses = []

for _ in range(2):
    print("\nMenu:\n1. Signup\n2. Login")
    choice = input("Enter choice (1/2): ")

    if choice == "1":
        print("\n--- Signup ---")
        username = input("Enter username: ")

        
        valid = True
        for ch in username:
            if not (ch >= "A" and ch <= "Z" or ch >= "a" and ch <= "z"):
                valid = False
        if not valid:
            print(" Invalid username. Only alphabets allowed.")
            continue

        email = input("Enter email: ")

        
        if email.find("@gmail.com") == -1 or email.find("00000") != -1 or email.find("aaaa") != -1:
            print(" Invalid email. Must be Gmail and not contain '00000' or 'aaaa'.")
            continue

        password = input("Enter password: ")
        confirm_password = input("Confirm password: ")


        if len(password) < 8:
            print(" Password too short.")
            continue

        upper_found = False
        for ch in password:
            if ch >= "A" and ch <= "Z":
                upper_found = True
        if not upper_found:
            print(" Password must contain at least one uppercase letter.")
            continue

        if password != confirm_password:
            print(" Passwords do not match.")
            continue

        address = input("Enter address: ")

        usernames.append(username)
        emails.append(email)
        passwords.append(password)
        addresses.append(address)

        print(" Registration successful!")

    elif choice == "2":
        print("\n--- Login ---")
        email = input("Enter email: ")
        password = input("Enter password: ")

        found = False
        for i in range(len(emails)):
            if emails[i] == email and passwords[i] == password:
                print(" Welcome", usernames[i], "! Login successful.")
                found = True
        if not found:
            print(" Invalid email or password.")

    else:
        print(" Invalid choice.")