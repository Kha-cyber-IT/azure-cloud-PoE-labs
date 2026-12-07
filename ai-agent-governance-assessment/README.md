# AI Agent Security and Governance Assessment

A practical GRC case study for Ubuntu Assurance Group, a fictional insurance company.

## What I did
- Exported Azure and Microsoft Graph configuration data.
- Reviewed document access, identified a Shared Key risk and tested the fix.
- Created an AI agent register, risk register and governance council decision log.
- Completed risk, privacy and Responsible AI assessments using published UK Government, ICO and Microsoft templates.

## Findings

| Proposed agent | Risk | Recommendation |
| --- | --- | --- |
| HR Assistant | Low (2/9) | Conditional pilot, after access and response testing |
| Claims Assistant | High (6/9) | On hold until access and privacy requirements are met |

**AI-GOV-001:** One account key could list both HR and Claims files. I disabled Shared Key authentication and confirmed that key-based requests were blocked while Entra authentication still worked.

![Risk assessment before and after treatment](risk-summary.svg)

The separate 5×5 risk assessment recorded five risks. One high risk was reduced to low after treatment; four risks remain open.

## Project files
- [Executive assessment](reports/executive-assessment.md)
- [Technical evidence](evidence/)
- [Agent and risk registers](registers/)
- [Governance policy and lifecycle](policies/)
- [Assessment scripts](scripts/)
- [Formal GRC assessment summary](grc-assessments.md)

## Tools
Azure CLI, Microsoft Graph, Microsoft Entra ID, Azure Blob Storage, Python, Excel and Word.

**Scope:** Azure tests were real; AI agents, policies and approval decisions were simulated. Foundry was blocked by sandbox policy and SharePoint licensing was unavailable. Agent-specific access, Copilot Studio and Purview were not tested. No formal approvals or compliance certification are claimed.
