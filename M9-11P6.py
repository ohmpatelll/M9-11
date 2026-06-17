# Problem 6 
# Prompts user to enter student last name and 3 exam scores.
# Which computes and returns both the total points and average exam score.

# Function
def compute_scores(exam1, exam2, exam3):
    total = exam1 + exam2 + exam3
    average = total / 3
    return total, average

response = input("Do you want to enter a student?: ")

while response == "Yes":
    last_name = input("Enter student last name: ")
    exam1 = float(input("Enter exam 1 score: "))
    exam2 = float(input("Enter exam 2 score: "))
    exam3 = float(input("Enter exam 3 score: "))
    total_points, average = compute_scores(exam1, exam2, exam3)

    # Display results
    print("Name:", last_name)
    print("Total Points:", total_points)
    print("Average Exam Score:", round(average, 2))
    print()
    response = input("Do you want to enter another student?: ")
