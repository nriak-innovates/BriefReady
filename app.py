
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json() or {}
    project_request = data.get("project_request", "").strip()

    if not project_request:
        return jsonify({
            "error": "Please enter your project request."
        }), 400

    if len(project_request) < 20:
        return jsonify({
            "error": "Please provide a little more detail."
        }), 400

    text = project_request.lower()

    confirmed = []
    ambiguous = []
    missing = []
    questions = []
    deliverables = []

    # 1. Identify project category

    is_mobile = any(word in text for word in [
        "mobile app", "mobile application", "android app",
        "ios app", "smartphone app", "android application",
        "ios application"
    ])

    is_education = any(word in text for word in [
        "student", "teacher", "course", "online class",
        "learning", "lesson", "education", "school"
    ])

    is_ecommerce = any(word in text for word in [
    "e-commerce",
    "ecommerce",
    "online shopping",
    "online ordering",
    "online order",
    "online orders",
    "place orders",
    "place an order",
    "buy products",
    "shopping cart",
    "checkout"
])

    is_website = "website" in text or "web application" in text

    # 2. Detect information already provided

    has_android = "android" in text
    has_ios = "ios" in text
    has_target = any(word in text for word in [
        "student", "students", "teacher", "teachers",
        "customer", "customers", "college", "school"
    ])

    has_design = any(word in text for word in [
        "design", "theme", "colour", "color",
        "blue", "white", "black", "modern", "minimal"
    ])

    has_budget = bool(re.search(
        r"(₹|rs\.?|inr)\s*\d+|\d[\d,]*\s*(rupees|rs\.?)",
        text
    ))

    has_deadline = any(word in text for word in [
        "month", "months", "week", "weeks",
        "deadline", "by january", "by february",
        "by march", "by april", "by may", "by june"
    ])

    has_email = "email" in text
    has_recorded = any(word in text for word in [
        "recorded", "pre-recorded"
    ])
    has_live = any(word in text for word in [
        "live class", "live classes", "live lecture",
        "live lectures"
    ])

    has_login = any(word in text for word in [
        "login", "log in", "sign in", "account"
    ])

    # 3. Confirmed requirements

    if is_mobile:
        confirmed.append("A mobile application is required.")

    if is_website:
        confirmed.append("A website or web application is required.")

    if has_android:
        confirmed.append("Android platform is specified.")

    if has_ios:
        confirmed.append("iOS platform is specified.")

    if is_education:

        if "student" in text:
            confirmed.append("Student-related functionality is required.")

        if any(word in text for word in ["register", "enrol", "enroll"]):
            confirmed.append("Student registration or course enrolment is requested.")

        if "course" in text:
            confirmed.append("Course-related functionality is required.")

        if "class" in text or "lecture" in text:
            confirmed.append("Online learning or classroom functionality is requested.")

        if "progress" in text:
            confirmed.append("Learning progress tracking is requested.")

        if "teacher" in text:
            confirmed.append("Teacher-related functionality is required.")

        if "upload" in text or "lesson" in text:
            confirmed.append("Lesson upload or management is requested.")

        if any(word in text for word in ["communicat", "message", "chat"]):
            confirmed.append("Communication functionality is requested.")

    if has_email:
        confirmed.append("Email-based functionality is specified.")

    if has_recorded:
        confirmed.append("Recorded lessons or lectures are specified.")

    if has_live:
        confirmed.append("Live classes or lectures are specified.")

    if has_design:
        confirmed.append("A design or visual preference has been provided.")

    if has_budget:
        confirmed.append("A project budget has been provided.")

    if has_deadline:
        confirmed.append("A project timeline has been provided.")

    if is_ecommerce:
        confirmed.append("E-commerce functionality is requested.")

    if "product" in text:
        confirmed.append("Product display is requested.")

    if "contact" in text:
        confirmed.append("A contact facility is requested.")

    if "order" in text:
        confirmed.append("An ordering feature is requested.")

    # 4. Ambiguous requirements

    if is_mobile and not (has_android or has_ios):
        ambiguous.append(
            "The target mobile platforms have not been specified."
        )

    if is_mobile and has_android and has_ios:
        confirmed.append("Both Android and iOS platforms are specified.")

    if is_education:
        ambiguous.append(
            "Detailed roles and permissions for students and teachers need clarification."
        )

    if "class" in text and not (has_recorded or has_live):
        ambiguous.append(
            "The online classroom format is not specified."
        )

    if "communicat" in text or "chat" in text:
        ambiguous.append(
            "The preferred communication method is not specified."
        )

    if "order" in text:
        ambiguous.append(
            "The ordering and payment process needs clarification."
        )

    # 5. Missing information

    if not has_target:
        missing.append("Target audience and user requirements")

    if not has_design:
        missing.append("Project design and branding preferences")

    if not has_budget:
        missing.append("Project budget")

    if not has_deadline:
        missing.append("Project deadline")

    if is_mobile and not (has_android or has_ios):
        missing.append("Target mobile platform")

    if is_mobile and not has_login:
        missing.append("User login and account management details")

    if is_education:
        missing.extend([
            "Course structure and management details",
            "Teacher and student permissions"
        ])

    if is_education and "class" in text:
        if not (has_recorded or has_live):
            missing.append("Online class format and scheduling details")

    if is_ecommerce:
        missing.extend([
            "Product details and pricing",
            "Payment method",
            "Delivery or pickup arrangements"
        ])

       # 6. Relevant clarification questions

    if not has_target:
        questions.append("Who are the primary users of this project?")

    if not has_design:
        questions.append("What design or theme would you prefer?")

    if not has_budget:
        questions.append("What is your expected project budget?")

    if not has_deadline:
        questions.append("When do you need the project completed?")

    if is_mobile and not (has_android or has_ios):
        questions.append(
            "Should the application support Android, iOS or both?"
        )

    if is_mobile and not has_login:
        questions.append(
            "Will users need to create accounts and log in?"
        )

    if is_education:

        if "course" in text and not any(
            word in text for word in [
                "browse", "view", "list", "enrol", "enroll", "register"
            ]
        ):
            questions.append(
                "How should students browse and enrol in courses?"
            )

        if "teacher" in text and not any(
            word in text for word in [
                "upload", "manage", "lesson", "lecture", "content"
            ]
        ):
            questions.append(
                "What tools should teachers have to manage lessons?"
            )

    if is_education and "class" in text:
        if not (has_recorded or has_live):
            questions.append(
                "Will classes be live, recorded or both?"
            )

    if is_ecommerce:
        questions.extend([
            "How should customers make payments?",
            "Will you offer home delivery, store pickup or both?"
        ])
    # 7. Deliverables checklist

    if is_mobile:
        deliverables.extend([
            "Mobile application interface",
            "Mobile-friendly navigation"
        ])

    if is_website:
        deliverables.extend([
            "Website homepage",
            "Responsive website layout"
        ])

    if is_education:
        deliverables.extend([
            "Student registration and enrolment module",
            "Course listing and management",
            "Online classroom module",
            "Learning progress dashboard",
            "Teacher lesson management",
            "Student-teacher communication module"
        ])

    if is_ecommerce:
        deliverables.extend([
            "Product listing section",
            "Product details and pricing",
            "Online ordering module",
            "Shopping cart and order management"
        ])
    if has_login:
        deliverables.append("User login and account management")

    if "contact" in text:
        deliverables.append("Contact section")

    if not deliverables:
        deliverables.append(
            "Project-specific interface and core functionality"
        )

    return jsonify({
        "message": "Project analysis completed!",
        "project_request": project_request,
        "confirmed_requirements": confirmed,
        "ambiguous_requirements": ambiguous,
        "missing_information": missing,
        "clarification_questions": questions,
        "deliverables_checklist": deliverables
    })


if __name__ == "__main__":
    app.run(debug=True)
