class AnonymousSurvey:
    """Store anonymous answer for a research"""

    def __init__(self, question):
        """Store question and prepare to store responses"""
        self.question = question
        self.responses = []

    def show_question(self):
        """Show question"""
        print(self.question)

    def store_response(self, new_response):
        """Store a single response"""
        self.responses.append(new_response)

    def show_responses(self):
        """Show all responses"""
        print('\nSurvey results: ')
        for response in self.responses:
            print(f"-{response}")
