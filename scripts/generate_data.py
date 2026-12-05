"""Generate the synthetic Northbeam internal knowledge base and tickets.

All content is fictional and synthetic: a made-up SaaS company ("Northbeam"),
made-up internal runbooks, playbooks, and policies, made-up team members.
No real data, no PII. Regenerating is deterministic (fixed content, sorted keys).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic"

KB = [
    # --- Sales playbook (DOC-01..08) --------------------------------------
    {
        "id": "DOC-01",
        "title": "Discount approval thresholds",
        "category": "sales-playbook",
        "text": "Discounts up to 10 percent can be approved by the account executive. "
                "Discounts of 11 to 20 percent need sales manager approval. "
                "Discounts over 20 percent need Deal Desk approval. "
                "All discounts over 30 percent need VP Sales approval.",
    },
    {
        "id": "DOC-02",
        "title": "Deal Desk process",
        "category": "sales-playbook",
        "text": "Submit deals with a discount over 20 percent to the Deal Desk in the CRM. "
                "The Deal Desk reviews submissions within 2 business days. "
                "Include the business case and the competitor quote in the submission.",
    },
    {
        "id": "DOC-03",
        "title": "Renewal playbook",
        "category": "sales-playbook",
        "text": "Start renewal outreach 90 days before the contract expiry date. "
                "Renewals under $25,000 can be processed by the account executive. "
                "Renewals over $25,000 need a renewal quote from the Deal Desk.",
    },
    {
        "id": "DOC-04",
        "title": "Trial extension policy",
        "category": "sales-playbook",
        "text": "Trials last 14 days. A one-time extension of 7 days can be granted by the "
                "account executive. Longer extensions need sales manager approval.",
    },
    {
        "id": "DOC-05",
        "title": "Quote approval",
        "category": "sales-playbook",
        "text": "Quotes must be approved before they are sent to the customer. "
                "Quotes under $10,000 need no approval. "
                "Quotes from $10,000 to $50,000 need sales manager approval. "
                "Quotes over $50,000 need Deal Desk approval.",
    },
    {
        "id": "DOC-06",
        "title": "Churn save playbook",
        "category": "sales-playbook",
        "text": "When a customer signals churn, offer a success plan review within 5 business days. "
                "A save discount of up to 15 percent can be approved by the account executive.",
    },
    {
        "id": "DOC-07",
        "title": "Partner referral process",
        "category": "sales-playbook",
        "text": "Partner referrals are logged in the CRM with the partner name and the referral date. "
                "The partner team reviews referrals every Monday.",
    },
    {
        "id": "DOC-08",
        "title": "Competitive positioning",
        "category": "sales-playbook",
        "text": "When a prospect mentions a competitor, share the public comparison page. "
                "Never share internal pricing or internal roadmap details with a prospect.",
    },
    # --- Marketing ops (DOC-09..16) ---------------------------------------
    {
        "id": "DOC-09",
        "title": "Campaign naming convention",
        "category": "marketing-ops",
        "text": "Campaign names use the format YYYY-MM-Channel-Audience, for example "
                "2026-03-Email-Enterprise. Keep campaign names short and consistent.",
    },
    {
        "id": "DOC-10",
        "title": "Lead scoring",
        "category": "marketing-ops",
        "text": "Leads score points for job title, company size, and engagement. "
                "A lead becomes marketing qualified at 70 points. "
                "A lead becomes sales qualified at 100 points.",
    },
    {
        "id": "DOC-11",
        "title": "Webinar checklist",
        "category": "marketing-ops",
        "text": "Webinars need a landing page 3 weeks before the date. "
                "The slide deck is due 5 business days before the webinar. "
                "The recording is published within 2 business days after the webinar.",
    },
    {
        "id": "DOC-12",
        "title": "Content review SLA",
        "category": "marketing-ops",
        "text": "Content reviews take 3 business days. "
                "Urgent reviews take 1 business day and must be flagged in the request.",
    },
    {
        "id": "DOC-13",
        "title": "Email deliverability",
        "category": "marketing-ops",
        "text": "Keep bounce rates below 2 percent. "
                "Suppress contacts who bounce twice. "
                "Never send to purchased lists.",
    },
    {
        "id": "DOC-14",
        "title": "UTM standards",
        "category": "marketing-ops",
        "text": "UTM links use source, medium, and campaign. "
                "The medium for paid search is cpc. "
                "The medium for email is email.",
    },
    {
        "id": "DOC-15",
        "title": "Event booth process",
        "category": "marketing-ops",
        "text": "Booth bookings need approval 60 days before the event. "
                "The booth kit ships 5 business days before the event.",
    },
    {
        "id": "DOC-16",
        "title": "Brand asset usage",
        "category": "marketing-ops",
        "text": "Use only the approved logo files from the brand folder. "
                "Do not stretch or recolor the logo.",
    },
    # --- Support runbook (DOC-17..24) -------------------------------------
    {
        "id": "DOC-17",
        "title": "Escalation tiers",
        "category": "support-runbook",
        "text": "Escalate to engineering when a known issue has no workaround, or when an "
                "issue affects 10 or more customers. "
                "Escalations are reviewed within 1 business day.",
    },
    {
        "id": "DOC-18",
        "title": "Severity definitions",
        "category": "support-runbook",
        "text": "SEV-1 means the service is down for all customers. "
                "SEV-2 means a major feature is broken. "
                "SEV-3 means a minor feature is degraded.",
    },
    {
        "id": "DOC-19",
        "title": "On-call handoff",
        "category": "support-runbook",
        "text": "The on-call handoff happens every Monday at 9am ET. "
                "The outgoing engineer posts a summary of open SEVs in the on-call channel.",
    },
    {
        "id": "DOC-20",
        "title": "Status page updates",
        "category": "support-runbook",
        "text": "Post a status page update within 30 minutes of a confirmed SEV-1. "
                "Update the status page every hour until the incident is resolved.",
    },
    {
        "id": "DOC-21",
        "title": "Known issue KI-301: CRM sync delays",
        "category": "support-runbook",
        "text": "Known issue KI-301: CRM sync delays up to 20 minutes. "
                "Workaround: refresh the record manually in the CRM. "
                "A fix is scheduled in release 6.2.",
    },
    {
        "id": "DOC-22",
        "title": "Known issue KI-307: SSO login loop on Safari",
        "category": "support-runbook",
        "text": "Known issue KI-307: SSO login loop on Safari. "
                "Workaround: use Chrome or clear cookies in Safari and try again. "
                "A fix is scheduled in release 6.3.",
    },
    {
        "id": "DOC-23",
        "title": "Customer data access",
        "category": "support-runbook",
        "text": "Access customer data only for an open ticket. "
                "Never copy customer data to a personal device. "
                "Log every access in the audit trail.",
    },
    {
        "id": "DOC-24",
        "title": "Knowledge base contribution",
        "category": "support-runbook",
        "text": "New runbook articles need a peer review before publishing. "
                "Publish updates within 2 business days of a process change.",
    },
    # --- Internal tools (DOC-25..32) --------------------------------------
    {
        "id": "DOC-25",
        "title": "CRM access request",
        "category": "internal-tools",
        "text": "CRM access is requested in the IT portal. "
                "Access is granted within 2 business days. "
                "Managers approve access for their own team members.",
    },
    {
        "id": "DOC-26",
        "title": "SSO reset",
        "category": "internal-tools",
        "text": "To reset SSO, go to the identity portal and choose Reset SSO. "
                "Test the connection before enforcing SSO for all users, or users may be locked out.",
    },
    {
        "id": "DOC-27",
        "title": "VPN setup",
        "category": "internal-tools",
        "text": "The VPN client is installed from the IT portal. "
                "VPN access requires a hardware security key. "
                "Contact IT if the VPN client fails to connect.",
    },
    {
        "id": "DOC-28",
        "title": "Expense policy",
        "category": "internal-tools",
        "text": "Expenses under $50 need no receipt. "
                "Expenses over $50 need a receipt. "
                "Submit expenses within 30 days of the purchase.",
    },
    {
        "id": "DOC-29",
        "title": "Travel booking",
        "category": "internal-tools",
        "text": "Book travel at least 14 days in advance. "
                "Flights over $600 need manager approval. "
                "Use the corporate travel portal for all bookings.",
    },
    {
        "id": "DOC-30",
        "title": "Hardware request",
        "category": "internal-tools",
        "text": "Laptop requests are fulfilled within 5 business days. "
                "Monitors and accessories are fulfilled within 3 business days.",
    },
    {
        "id": "DOC-31",
        "title": "Access review",
        "category": "internal-tools",
        "text": "Access reviews run quarterly. "
                "Managers must confirm or revoke each team member's access within 10 business days.",
    },
    {
        "id": "DOC-32",
        "title": "Sandbox provisioning",
        "category": "internal-tools",
        "text": "Sandbox environments are provisioned within 1 business day. "
                "Sandboxes expire after 30 days unless renewed.",
    },
    # --- Policy (DOC-33..40) -----------------------------------------------
    {
        "id": "DOC-33",
        "title": "Data classification",
        "category": "policy",
        "text": "Customer data is classified as Confidential. "
                "Internal documents are classified as Internal. "
                "Public marketing material is classified as Public.",
    },
    {
        "id": "DOC-34",
        "title": "AI usage policy",
        "category": "policy",
        "text": "AI tools may be used for drafting and summarizing. "
                "Never paste customer data or credentials into an external AI tool. "
                "All AI-generated external content needs human review.",
    },
    {
        "id": "DOC-35",
        "title": "Security incident reporting",
        "category": "policy",
        "text": "Report a suspected security incident to the security team within 1 hour. "
                "Do not investigate on your own. "
                "Preserve logs and do not delete evidence.",
    },
    {
        "id": "DOC-36",
        "title": "Record retention",
        "category": "policy",
        "text": "Support tickets are retained for 24 months after they are closed. "
                "Attachments are retained for 12 months. "
                "Deleted workspaces cannot be recovered after 30 days.",
    },
    {
        "id": "DOC-37",
        "title": "Procurement thresholds",
        "category": "policy",
        "text": "Purchases under $500 need no approval. "
                "Purchases from $500 to $5,000 need manager approval. "
                "Purchases over $5,000 need finance approval.",
    },
    {
        "id": "DOC-38",
        "title": "Remote work stipend",
        "category": "policy",
        "text": "The remote work stipend is $75 per month. "
                "It covers internet and home office costs. "
                "Submit the stipend request in the IT portal.",
    },
    {
        "id": "DOC-39",
        "title": "Confidentiality",
        "category": "policy",
        "text": "Do not share internal pricing, roadmap details, or unreleased product "
                "information outside the company.",
    },
    {
        "id": "DOC-40",
        "title": "Vendor review",
        "category": "policy",
        "text": "New vendors need a security review before any contract is signed. "
                "The security review takes 5 business days.",
    },
]

TICKETS = [
    {
        "id": "T-101",
        "requester": "Maya Chen",
        "team": "Support",
        "subject": "SSO login loop on Safari",
        "body": "Our support team cannot log in with SSO using Safari. The login page keeps looping back to itself.",
        "status": "Open",
        "priority": "High",
    },
    {
        "id": "T-102",
        "requester": "Jordan Lee",
        "team": "Sales",
        "subject": "Discount approval for 25 percent deal",
        "body": "We need a 25 percent discount approved for the Acme renewal. Please draft the approval request.",
        "status": "Open",
        "priority": "Normal",
    },
    {
        "id": "T-103",
        "requester": "Priya Nair",
        "team": "Support",
        "subject": "CRM sync delays",
        "body": "The CRM is taking 20 minutes to sync records. What is the workaround?",
        "status": "Open",
        "priority": "Normal",
    },
    {
        "id": "T-104",
        "requester": "Taylor Brooks",
        "team": "Marketing",
        "subject": "Campaign naming question",
        "body": "What is the campaign naming convention for the March email campaign?",
        "status": "Open",
        "priority": "Low",
    },
    {
        "id": "T-105",
        "requester": "Alex Rivera",
        "team": "Support",
        "subject": "How do I request CRM access?",
        "body": "I am a new support engineer and need CRM access. How do I request it?",
        "status": "New",
        "priority": "Low",
    },
    {
        "id": "T-106",
        "requester": "Casey Kim",
        "team": "Marketing",
        "subject": "Lead scoring thresholds",
        "body": "At how many points does a lead become marketing qualified and sales qualified?",
        "status": "Open",
        "priority": "Normal",
    },
    {
        "id": "T-107",
        "requester": "Sam Ortiz",
        "team": "Sales",
        "subject": "Trial extension request",
        "body": "A prospect wants a 21-day trial extension. Can we grant that?",
        "status": "Open",
        "priority": "High",
    },
    {
        "id": "T-108",
        "requester": "Riley Patel",
        "team": "Support",
        "subject": "Expense receipt question",
        "body": "Do I need a receipt for a $40 expense?",
        "status": "New",
        "priority": "Low",
    },
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "kb.json").write_text(json.dumps(KB, indent=2, sort_keys=True) + "\n")
    (OUT / "tickets.json").write_text(json.dumps(TICKETS, indent=2, sort_keys=True) + "\n")
    print(f"Wrote {len(KB)} KB docs and {len(TICKETS)} tickets to {OUT}")


if __name__ == "__main__":
    main()
