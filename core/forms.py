from django import forms


BRANCHES = [
    ("Computer Science", "Computer Science"),
    ("Artificial Intelligence", "Artificial Intelligence"),
    ("Information Technology", "Information Technology"),
    ("Electronics", "Electronics"),
    ("Other", "Other"),
]

INTERESTS = [
    ("Artificial Intelligence", "Artificial Intelligence"),
    ("Data Science", "Data Science"),
    ("Web Development", "Web Development"),
    ("Cyber Security", "Cyber Security"),
    ("Cloud Computing", "Cloud Computing"),
]


class AssessmentForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField(min_value=16, max_value=40)
    branch = forms.ChoiceField(choices=BRANCHES)
    cgpa = forms.FloatField(min_value=0, max_value=10)
    math_strength = forms.IntegerField(min_value=1, max_value=10)
    favorite_subject = forms.CharField(max_length=100)
    python = forms.IntegerField(min_value=1, max_value=10)
    dsa = forms.IntegerField(min_value=1, max_value=10)
    machine_learning = forms.IntegerField(min_value=1, max_value=10)
    sql = forms.IntegerField(min_value=1, max_value=10)
    web_development = forms.IntegerField(min_value=1, max_value=10)
    communication = forms.IntegerField(min_value=1, max_value=10)
    leadership = forms.IntegerField(min_value=1, max_value=10)
    teamwork = forms.IntegerField(min_value=1, max_value=10)
    presentation = forms.IntegerField(min_value=1, max_value=10)
    problem_solving = forms.IntegerField(min_value=1, max_value=10)
    projects = forms.IntegerField(min_value=0, max_value=50)
    certifications = forms.IntegerField(min_value=0, max_value=50)
    hackathons = forms.IntegerField(min_value=0, max_value=50)
    internship_months = forms.IntegerField(min_value=0, max_value=48)
    interest = forms.ChoiceField(choices=INTERESTS)
