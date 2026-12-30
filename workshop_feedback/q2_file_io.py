# Question 2
feedback_list = [
    "The Presenter Was Great But The Room Was Cold",
    "The Workshop Was Well Organized And Helpful",
    "Great Examples And Clear Explanations Throughout The Session",
]

with open("feedback.txt", "w", encoding="utf-8") as file:
    for item in feedback_list:
        file.write(item + "\n")

print("=== Initial Feedback List ===")
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

new_feedback = "I Learned A Lot From The Hands-On Activity"
with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write(new_feedback + "\n")

print("\n=== Updated Feedback List ===")
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
