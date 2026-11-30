from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import EmailInputSerializer
from .spam_utils import load_spam_words, spam_score, rewrite_content

@api_view(["POST"])
def check_email(request):
    serializer = EmailInputSerializer(data=request.data)
    if serializer.is_valid():
        subject = serializer.validated_data['subject']
        body = serializer.validated_data['body']
        content = f"{subject}\n{body}"

        spam_words = load_spam_words()
        score, found = spam_score(content, spam_words)
        rewritten = rewrite_content(content, found)

        return Response({
            "spam_score": score,
            "spam_words": found,
            "rewritten_email": rewritten
        })
    return Response(serializer.errors, status=400)
