# CareerOS Product Requirements

## Product summary

CareerOS is an evidence-backed career management platform that connects a user's professional knowledge base with job opportunities, application preparation, outreach, and application tracking.

The initial experience targets individual users. The architecture must support workspaces and future organizational use without implementing organization administration in the first release.

## Core principles

- A career profile is the complete source of truth for a person's professional background.
- A resume is a role-specific presentation of selected, supported career facts.
- Extracted, AI-generated, user-edited, and verified information remain distinguishable.
- Claims must retain traceable evidence to source documents.
- The system assists and prepares; it does not submit applications or send outreach without user approval.
- External uploads and web content are untrusted.

## Modules

### Career Intelligence

Users upload PDF, DOCX, or TXT career documents. The system extracts structured career records, associates evidence, detects duplicates and conflicts, and enables review and verification.

Required data includes contact details, education, experience, projects, skills, achievements, certifications, publications, extracurricular activities, and professional links.

### Opportunity Intelligence

Users add opportunities from pasted text, URLs, documents, or manual entry. The system extracts job requirements and company context, retrieves relevant evidence, maps requirements to experience, and produces an explainable opportunity assessment.

The system must not depend on unauthorized scraping.

### Application Studio

The system creates role-specific resumes from a canonical career profile. Users review, edit, approve, and export documents in LaTeX, DOCX, and PDF formats. Resume versions are immutable snapshots.

### Application Management

Users track applications, statuses, events, notes, contacts, follow-up tasks, resume associations, and application history.

### Outreach Intelligence

The system prepares researched, personalized messages and tracks contacts and outreach status. Sending and consequential actions require explicit user approval.

## Success workflow

1. Upload professional background.
2. Review and verify career information.
3. Add an opportunity.
4. Research the company and job description.
5. Match requirements with career evidence.
6. Generate a tailored resume.
7. Review and approve suggestions.
8. Export LaTeX, DOCX, or PDF.
9. Save the application.
10. Track application progress.

## MVP boundaries

The MVP includes individual-user career intelligence, opportunity analysis, resume preparation, application tracking, and human-approved outreach assistance. It does not require autonomous applications, messaging, interview workflows, or complete organization administration.

