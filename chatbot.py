# chatbot.py

def chatbot_response(question):

    question = question.lower()

    if "data scientist" in question:
        return "Learn Python, SQL, Statistics and Machine Learning. Build analytics projects and apply for internships."

    elif "machine learning" in question:
        return "Start with Python, mathematics, machine learning concepts and TensorFlow."

    elif "web developer" in question:
        return "Learn HTML, CSS, JavaScript and React. Build portfolio websites."

    else:
        return "Focus on learning skills, building projects and gaining internship experience."