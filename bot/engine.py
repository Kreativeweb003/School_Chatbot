from difflib import get_close_matches
from .models import FAQ, Course

INTENTS = {
    "fees": ["fee", "cost", "price"],
    "admission": ["admission", "requirement", "apply"],
    "course": ["course", "program", "study"],
}


# 🔍 Detect general intent
def detect_intent(message):
    message = message.lower()

    for intent, keywords in INTENTS.items():
        for word in keywords:
            if word in message:
                return intent

    return "unknown"


# 🤖 Match FAQ using similarity
def match_faq(user_input):
    faqs = FAQ.objects.all()
    questions = [faq.question for faq in faqs]

    matches = get_close_matches(user_input, questions, n=1, cutoff=0.5)

    if matches:
        return FAQ.objects.get(question=matches[0])

    return None


# 🎓 Match Course using name similarity
def match_course(user_input):
    courses = Course.objects.all()
    course_names = [course.name.lower() for course in courses]

    matches = get_close_matches(user_input.lower(), course_names, n=1, cutoff=0.5)

    if matches:
        return courses.get(name__iexact=matches[0])

    return None


# 🚀 Main chatbot engine
def chatbot_engine(message):
    message = message.strip()

    # 1️⃣ FAQ matching (highest priority)
    faq = match_faq(message)
    if faq:
        return faq.answer

    # 2️⃣ 🎓 Course detection (NEW LOGIC)
    course = match_course(message)
    if course:
        return (
            f"📘 {course.name}\n\n"
            f"📅 Duration: {course.duration}\n\n"
            f"💰 Fees: {course.fees}\n\n"
            f"📋 Requirements: \n{course.requirements}\n\n"
            f"📝 Description: {course.description}"
        )

    # 3️⃣ Intent handling
    intent = detect_intent(message)

    if intent == "fees":
        return "Fees vary by course. Please specify a course."

    elif intent == "admission":
        return "Admission requires WAEC results and JAMB score."

    elif intent == "course":
        courses = Course.objects.all()
        return "Available courses: " + ", ".join([c.name for c in courses])

    # 4️⃣ Default fallback
    return "Sorry, I didn’t understand. Try asking about a course, admission, or fees."