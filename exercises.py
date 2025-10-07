def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")
        

#print_greeting()


#Exercise 1: Vowel or Consonant

def check_letter():
    user_input = input("Enter a single letter (a-z or A-Z): ")

    if len(user_input) == 1 and user_input.isalpha():
        letter = user_input.lower()
        vowels = "aeiou"
        if letter in vowels:
            print(f"The letter {user_input} is a vowel.")
        else:
            print(f"The letter {user_input} is a consonant.")
    else:
        print("Invalid input. Please enter a single letter from a-z or A-Z.")

#check_letter ()

# Exercise 2: Old enough to vote?

def check_voting_eligibility():
    try:
        age_input = input("Please enter your age: ")
        age = int(age_input)

        if age < 0:
            print("Invalid age. Age cannot be negative.")
            return

        voting_age = 18

        if age >= voting_age:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote yet.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")

#check_voting_eligibility()

# Exercise 3: Calculate Dog Years

def calculate_dog_years():
    dog_age_input = input("Input a dog's age: ")
    dog_age = int(dog_age_input)

    if dog_age <= 2:
        dog_years = dog_age * 10
    else:
        dog_years = (2 * 10) + ((dog_age - 2) * 7)

    print(f"The dog's age in dog years is {dog_years}.")

#calculate_dog_years()

# Exercise 4: Weather Advice

def weather_advice ():
    cold_input = input ("enter if it is cold (yes/no) ")
    rain_input = input ("it is raining (yes/no) ")
    if cold_input =="yes" and rain_input == "yes":
        print ("Wear a waterproof coat.")
    elif cold_input == "yes" and rain_input == "no":
        print("Wear a warm coat.")
    elif cold_input == "no" and rain_input == "yes":
        print ("Carry an umbrella.")
    elif cold_input == "no" and rain_input == "no":
        print ("Wear light clothing.")
    else:
        print ("enter a valid yes/no input")
#weather_advice ()

# Exercise 5: What's the Season?

def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").capitalize()
    day_input = input("Enter the day of the month: ")

    if not day_input.isdigit():
        print("Invalid day. Please enter a number.")
        return

    day = int(day_input)

    valid_months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    if month not in valid_months:
        print("Invalid month. Please enter a 3-letter month (e.g., Jan, Feb, etc.).")
        return

    if (month == "Dec" and day >= 21) or month in ["Jan", "Feb"] or (month == "Mar" and day <= 19):
        season = "Winter"
    elif (month == "Mar" and day >= 20) or month in ["Apr", "May"] or (month == "Jun" and day <= 20):
        season = "Spring"
    elif (month == "Jun" and day >= 21) or month in ["Jul", "Aug"] or (month == "Sep" and day <= 21):
        season = "Summer"
    elif (month == "Sep" and day >= 22) or month in ["Oct", "Nov"] or (month == "Dec" and day <= 20):
        season = "Fall"
    else:
        print("Invalid date. Please enter a valid day for the month.")
        return

    print(f"{month} {day} is in {season}.")

#determine_season()

# Level up: Number Guessing Game


def guess_number():
    target = 42 

    for attempt in range(1, 6):
        guess_input = input("Guess a number between 1 and 100: ")
        guess = int(guess_input)

        if guess == target:
            print("Congratulations, you guessed correctly!")
            return
        elif guess < target:
            print("Your guess is too low.")
        elif guess > target:
            print("Your guess is too high.")

        if not attempt == 5:
            print(f"You have {5 - attempt} guesses left.")
        else:
            print("Last chance!")

    print("Sorry, you failed to guess the number in five attempts.")

guess_number()
