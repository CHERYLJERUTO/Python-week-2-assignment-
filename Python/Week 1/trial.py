# site_name = "Power learn project"
# print(site_name)

# # assigning new value to site_name
# site_name = " I love coding"
# print(site_name)

# a,b,c =  5, 6, "Hello world"
# print(a)
# print(b)
# print(c)

# num = 5
# Num = 6
# print(num)
# print(Num)

# languages = ["python" , "Dart" , "Web" , 24]
# # print(languages)
# print(languages[0])

# products = ("x-box" , "499.99" , "Habibi")
# print(products[2])

# Student_ids = {112, 114, 113}
# print(Student_ids)


# set_a = {1, 2, 3, 4, 5}
# set_b = {4, 5, 6, 7, 8}


# print("Union:", set_a.union(set_b))  
# print("Intersection:", set_a.intersection(set_b))  
# print("A - B:", set_a.difference(set_b))  
# print("Symmetric Difference:", set_a.symmetric_difference(set_b))  




# fruits = {"apple", "banana", "orange"}
# fruits.add("mango")         # Add element
# fruits.remove("banana")     # Remove element
# print("apple" in fruits)    # Check membership → True

# person = {"name": "Alice", "age": 25}
# person["age"] = 26          # Update value
# person["city"] = "Nairobi"  # Add new key–value pair
# print(person["name"])       # Access value → Alice
# print(person['age'])

# fruits = ["apple", "banana", "orange"]
# fruits.append("mango")  # Add element
# fruits[1] = "grape"     # Modify element
# print(fruits)           # ['apple', 'grape', 'orange', 'mango']



# name = input('what is your name?')
# color = input('what is your faorute colour?')

# #print(f'Hello, {name}! Your favourite color, {color}, is awesome')
# print(f"Hello, {name}! Your favorite color, {color}, is awesome!")

# def quiz():
#     questions = [
#         {
#             "question": "What is the output of print(2 ** 3)?",
#             "choices": ["A. 6", "B. 8", "C. 9", "D. 5"],
#             "answer": "B"
#         },
#         {
#             "question": "Which movie features the quote 'I'll be back'?",
#             "choices": ["A. Terminator", "B. Titanic", "C. Matrix", "D. Avatar"],
#             "answer": "A"
#         },
#         {
#             "question": "Which data type is immutable in Python?",
#             "choices": ["A. List", "B. Dictionary", "C. Tuple", "D. Set"],
#             "answer": "C"
#         }
#     ]
    
#     score = 0
    
#     for q in questions:
#         print("\n" + q["question"])
#         for choice in q["choices"]:
#             print(choice)
        
#         answer = input("Your answer (A/B/C/D): ").strip().upper()
        
#         if answer == q["answer"]:
#             print("✅ Correct!")
#             score += 1
#         else:
#             print(f"❌ Wrong! The correct answer was {q['answer']}.")
    
#     print(f"\n🎯 Your final score: {score}/{len(questions)}")


# Game loop
# while True:
#     quiz()
#     play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
#     if play_again != "yes":
#         print("Thanks for playing! 👋")
#         break

import random

def tell_joke():
    jokes = [
        "Why do Python programmers wear glasses? Because they can't C!",
        "Why did the Python data scientist get arrested? He was caught plotting something.",
        "How does a computer get drunk? It takes screenshots.",
        "Why did the function return early? Because it had a bad case of recursion!",
        "Why did the programmer quit his job? Because he didn't get arrays.",
        "Why do Java developers wear glasses? Because they don’t C#."
    ]
    
    joke = random.choice(jokes)
    print("\n🐍💡 Here's your joke:")
    print(joke)

tell_joke()

