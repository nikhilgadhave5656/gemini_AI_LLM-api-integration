import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types
from rest_framework.views import APIView
from rest_framework.response import Response

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


class AskAIView(APIView):

    def post(self, request):
        prompt = request.data.get("prompt")

        if not prompt:
            return Response({
                "error": "Prompt is required"
            }, status=400)

        # Start timer
        start = time.time()

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(
                    thinking_level="minimal"
                ),
                max_output_tokens=200
            )
        )

        # End timer
        end = time.time()

        print("Gemini API time:", end - start, "seconds")

        return Response({
            "prompt": prompt,
            "answer": response.text,
            "response_time": round(end - start, 2)
        })