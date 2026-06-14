from google import genai


client = genai.Client(
    api_key="AIzaSyCSZnZulMkhhIRH958HlzpRaMBRVbyaiMs"
)

def get_ai_response(question, career):

    prompt = f"""
    You are an expert AI Career Mentor.

    Career Goal: {career}

    User Question:
    {question}

    Give practical career guidance.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text