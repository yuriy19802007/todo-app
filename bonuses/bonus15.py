import json

with open("questions.json","r") as file:
    content = file.read()

data = json.loads(content)

print(data)

for question in data:
    print(question['question_text'])
    for i, alternatives in enumerate(question['alternatives']):
        print(f"{i+1}.{alternatives}")
    user_choice = int(input("Enter your answer: "))
    if user_choice == question['correct_answer']:
        print("Answer is correct")
    else:
        print("Answer is not correct")







