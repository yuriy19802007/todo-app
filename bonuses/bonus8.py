today = input("Enter today's date")
daily_mood = int(input("How do you rate your mood from 1 to 10?"))
thoughts = input("Lets your thoughts flow")

path_to_file = f"../journals/{today}.txt"
today_entry = f"{daily_mood}\n{thoughts}"

with open(path_to_file,"w+") as file:
    file.write(today_entry)



