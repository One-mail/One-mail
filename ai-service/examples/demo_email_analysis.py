from app.schemas.email_analysis import EmailAnalysis

raw_response = """
{
    "category": "Hiring",
    "importance": "HIGH",
    "urgency": "HIGH",
    "type": "response_required",
    "isActionable": true,
    "responseRequired": true,
    "shortSummary": "Technical interview invitation.",
    "fullSummary": "You have been shortlisted for an internship interview scheduled for December 28 at 11 AM IST. Confirm availability before December 25.",
    "reasonForAttention": "Interview invitation requires confirmation before the deadline.",
    "actionRequired": "Confirm interview availability.",
    "senderContext": "Recruitment team",
    "deadline": {
        "dueAt": null,
        "confidence": "EXPLICIT",
        "verbatimText": "Before December 25, 2026"
    },
    "event": {
        "title": "Technical Interview",
        "start": "2026-12-28T11:00:00+05:30",
        "end": null,
        "location": null,
        "isAllDay": false
    },
    "actionItems": [
        {
            "text": "Confirm interview availability",
            "assignee": "Recipient",
            "dueDate": null
        }
    ]
}
"""

analysis = EmailAnalysis.model_validate_json(raw_response)

print("\nVALIDATED EMAIL ANALYSIS:")
print(analysis.model_dump_json(indent=2))

print("\nCATEGORY:", analysis.category)

print("IMPORTANCE:", analysis.importance)

print("EVENT:", analysis.event.title)

print("TOTAL ACTIONS:", len(analysis.actionItems))