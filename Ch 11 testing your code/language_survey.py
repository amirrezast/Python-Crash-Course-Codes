from survey import AnonymousSurvey

# Asking people about first language they learn
question = "What was the first language you learned"
my_survey = AnonymousSurvey(question)

# Show question and store response
my_survey.show_question()
print("Enter 'q' any time to quite\n")

while True:
    response = input("Language: ")
    if response == "q":
        break
    my_survey.store_response(response)

my_survey.show_responses()
