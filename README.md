# BriefReady – AI-Powered Project Clarity Platform

**Clarity Before Creativity.**

## 1. Project Overview

BriefReady is a project clarity platform designed to transform informal and unclear client requests into structured project requirements.

Clients often describe their project ideas in incomplete or unorganised language. This can lead to misunderstandings, missing requirements, scope confusion and unnecessary development delays.

BriefReady addresses this problem by analysing a client's project request, identifying confirmed requirements, highlighting ambiguities, detecting missing information and generating relevant clarification questions and a deliverables checklist.

The current prototype uses a rule-based analysis engine to demonstrate this workflow.

## 2. Key Features

- **Requirement Extraction:** Identifies key project requirements from user input.
- **Ambiguity Detection:** Highlights areas that require further clarification.
- **Missing Information Detection:** Identifies important project details that have not been provided.
- **Clarification Questions:** Generates relevant questions based on the available information.
- **Deliverables Checklist:** Creates a checklist of potential project deliverables.
- **Input Validation:** Handles empty and insufficient project requests.
- **Copy Project Brief:** Allows users to copy the generated project analysis.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | User interface and styling |
| JavaScript | Frontend interactions |
| Python | Backend logic |
| Flask | Web application framework |
| JSON | Communication between frontend and backend |

## 4. Project Structure

```text
BriefReady/
│
├── app.py
│
├── templates/
│   └── index.html
│
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.x
- A modern web browser
- Visual Studio Code (recommended)

### Step 1: Open the project folder

Open the BriefReady folder in Visual Studio Code.

### Step 2: Install Flask

Open the VS Code terminal and run:

```bash
python -m pip install flask
```

### Step 3: Start the application

Run the following command:

```bash
python app.py
```

### Step 4: Open BriefReady

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The BriefReady interface should now be available locally.

## 6. How to Use

1. Open BriefReady in your browser.
2. Enter a description of the project idea in the request box.
3. Click **Analyse My Request**.
4. Review the confirmed requirements.
5. Examine ambiguous requirements and missing information.
6. Review the generated clarification questions.
7. Use the deliverables checklist to understand the proposed project scope.
8. Click **Copy Project Brief** to copy the analysis.

## 7. Input Validation and Reliability

BriefReady includes basic validation to improve reliability:

- Empty requests are rejected with a helpful error message.
- Requests containing insufficient information are rejected.
- Different project descriptions can be analysed.
- Repeated requests produce consistent results under the same rules.
- The interface displays the analysis in organised sections.

## 8. Current Limitations

- The current analysis engine is rule-based and does not yet use a live LLM API.
- Requirement detection depends on predefined keywords and conditions.
- Some deliverables may be suggested even when they were not explicitly requested.
- Project information is not permanently stored.
- Advanced project-specific requirement validation is not yet implemented.

## 9. Future Improvements

1. **LLM Integration:** Integrate a validated Large Language Model API for more contextual and accurate requirement extraction.
2. **Project Management and Export:** Enable users to save, edit and export structured project briefs in PDF or other formats.
3. **Advanced Validation and Personalisation:** Introduce project-specific validation, improved scope detection and customisable deliverables.

## 10. Project Objective

BriefReady aims to improve communication between clients and developers by making project expectations clearer before development begins.

**BriefReady – Clarity Before Creativity.**