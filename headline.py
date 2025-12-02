import random

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Sheikh Hasina",
    "A Dhaka Cat",
    "A Group Of Monkeys",
    "Prime Minister Yunus",
    "Auto Rickshaw Driver From Dhaka"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in a Daffodil bus",
    "a plate of singara",
    "inside the parliament",
    "at Daffodil Lake",
    "during Bangladesh match"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" Breaking news:{subject} {action} {place_or_thing}"
    print("\n" + headline)
    
    user_input = input("\nDo You Want Another Headline (yes or no)? ").lower()

    if user_input == "no":
        break

print("\nThank You For Using Fake News Operator")

