# Question 4
total_feedback = 0
great_count = 0

with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        cleaned_line = line.strip()
        if cleaned_line:
            total_feedback += 1
            if cleaned_line.lower().find("great") != -1:
                great_count += 1

summary_text = (
    "=== Workshop Feedback Summary ===\n"
    f"Total Feedback: {total_feedback}\n"
    f"Mentions of 'Great': {great_count}\n"
)

with open("summary.txt", "w", encoding="utf-8") as summary_file:
    summary_file.write(summary_text)

print("=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {great_count}")
