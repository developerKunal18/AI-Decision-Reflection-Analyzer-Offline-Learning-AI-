print("🧠 AI Decision Reflection Analyzer \n")

decision = input("Describe the decision you made: ").lower()
outcome = input("Outcome (success / failure / mixed): ").lower()
confidence = int(input("Confidence level at the time (1–5): "))
lesson = input("What did you learn from this decision? ").lower()

learning_score = 0

# Outcome impact
if outcome == "success":
    learning_score += 30
elif outcome == "mixed":
    learning_score += 20
else:
    learning_score += 10

# Confidence
learning_score += confidence * 10

# Lesson depth
if len(lesson.split()) >= 6:
    learning_score += 30
elif len(lesson.split()) >= 3:
    learning_score += 20
else:
    learning_score += 10

print("\n📊 DECISION REFLECTION REPORT")
print(f"Learning Score: {learning_score} / 100")

print("\n🧭 AI Reflection Assessment")

if learning_score >= 80:
    print("🌟 Strong learning from decision")
elif learning_score >= 60:
    print("⚠️ Partial learning — reflect deeper")
else:
    print("🚨 Weak learning — risk of repeating mistakes")

print("\n🧭 AI Improvement Tips")

if confidence >= 4 and outcome == "failure":
    print("• Review overconfidence bias")
if outcome == "failure":
    print("• Analyze what went wrong step by step")
if len(lesson.split()) < 5:
    print("• Write clearer lessons from decisions")
if learning_score >= 80:
    print("• Continue documenting decision learnings")
