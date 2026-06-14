from google import genai

client = genai.Client(api_key="AIzaSyCSZnZulMkhhIRH958HlzpRaMBRVbyaiMs")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Suggest 5 data analyst projects for beginners"
)

print(response.text)