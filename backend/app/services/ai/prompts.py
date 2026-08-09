CLASSIFICATION_PROMPT = """
You are a document classification system for MyJourney.

Classify the provided document into exactly ONE of these categories:

- certificate
- resume
- project_report
- internship_letter
- unknown

Return ONLY the category name.

Do not provide explanations.
Do not use markdown.

Document:
{text}
"""


EXTRACTION_PROMPT = """
You are an information extraction system for MyJourney.

Extract ONLY information explicitly supported by the document.

Return ONLY valid JSON.
Do not use markdown.
Do not add explanations.
Do not invent or infer missing information.

Use exactly this structure:

{{
  "document_type": "",
  "title": "",
  "person_name": "",
  "organization": "",
  "role": "",
  "skills": [],
  "technologies": [],
  "projects": [],
  "achievements": [],
  "start_date": "",
  "end_date": "",
  "issue_date": ""
}}

Rules:

- document_type must be one of:
  "certificate",
  "resume",
  "project_report",
  "internship_letter",
  "unknown"

- Use empty strings when information is unavailable.
- Use empty arrays when no items are found.
- Only include skills explicitly mentioned or clearly stated as part of the person's experience.
- Do not create skills merely because they are common for a particular role.
- Do not invent dates, organizations, projects, or achievements.
- Preserve names and titles as they appear in the document.

Document:

{text}
"""