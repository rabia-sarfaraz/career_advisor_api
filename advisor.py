def generate_advice(question: str) -> str:
    q = question.lower()

    if "coding" in q or "programming" in q:
        return "You should explore Software Engineering or Data Science."
    elif "art" in q or "design" in q:
        return "Graphic Designing, Animation or UI/UX Design could be a good path."
    elif "business" in q or "management" in q:
        return "Try Marketing, Entrepreneurship, or MBA related careers."
    elif "medicine" in q or "doctor" in q:
        return "You should look into MBBS, Nursing or Pharmacy fields."
    else:
        return "Explore different fields, maybe take an aptitude test!"
