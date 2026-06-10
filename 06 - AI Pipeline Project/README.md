# AccuData AI Order Fulfillment Pipeline

Automated end-to-end Fiverr order processing using Claude AI agents + n8n.

## Pipeline Stages
1. Client Places Order on Fiverr → Gmail notification
2. n8n Trigger → parses order email
3. Intake Agent → extracts job spec
4. File Validation Agent → validates uploads
5. Task Routing Engine → routes to correct agent
6. AI Processing Agents → performs the work
7. QA Validation Agent → checks accuracy
8. Human QA Review → approve/reject
9. Final Delivery → sends to Fiverr

## Setup
See `pipeline_project_plan.docx` for full architecture and implementation guide.

## Requirements
- Python 3.11+
- n8n (self-hosted)
- Claude API key (claude-sonnet-4-6)
- Google Drive API credentials
- Gmail API credentials
