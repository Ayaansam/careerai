from collections import Counter

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AssessmentForm
from .models import AssessmentHistory, ChatMessage
from .services import answer_career_question, build_guidance, predict_careers


def home(request):
    return render(request, "home.html")


@login_required
def assessment(request):
    form = AssessmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        scores = predict_careers(data)
        recommendation = next(iter(scores))
        strengths, weaknesses, roadmap = build_guidance(data, recommendation)
        result = AssessmentHistory.objects.create(
            user=request.user,
            assessment_data=data,
            recommendation=recommendation,
            scores=scores,
            strengths=strengths,
            weaknesses=weaknesses,
            roadmap=roadmap,
        )
        messages.success(request, "Your AI career report is ready.")
        return redirect("core:report", assessment_id=result.id)
    return render(request, "assessment.html", {"form": form})


@login_required
def report(request, assessment_id):
    result = get_object_or_404(AssessmentHistory, id=assessment_id, user=request.user)
    scores = [{"domain": key, "score": value} for key, value in result.scores.items()]
    return render(request, "report.html", {"result": result, "scores": scores})


@login_required
def history(request):
    return render(request, "history.html", {"assessments": request.user.assessments.all()})


@user_passes_test(lambda user: user.is_staff)
def analytics(request):
    assessments = AssessmentHistory.objects.select_related("user")
    distribution = Counter(assessments.values_list("recommendation", flat=True))
    top_domain = distribution.most_common(1)[0][0] if distribution else "No data yet"
    context = {
        "total_users": User.objects.count(),
        "total_assessments": assessments.count(),
        "top_domain": top_domain,
        "domain_labels": list(distribution.keys()),
        "domain_values": list(distribution.values()),
        "recent_assessments": assessments[:8],
    }
    return render(request, "analytics.html", context)


@login_required
def assistant(request):
    if request.method == "POST":
        question = request.POST.get("message", "").strip()
        if not question:
            return JsonResponse({"error": "Please enter a question."}, status=400)
        response = answer_career_question(question)
        ChatMessage.objects.create(user=request.user, message=question, response=response)
        return JsonResponse({"message": question, "response": response})
    return render(request, "assistant.html", {"chat_messages": request.user.chat_messages.all()})
