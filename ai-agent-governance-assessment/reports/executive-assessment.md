# AI Agent Security and Governance Assessment

**Client:** Ubuntu Assurance Group (fictional insurer)  
**Date:** 7 December 2026

## Summary
Two proposed AI agents were assessed. A real Azure authentication weakness was identified and remediated. Individual agent access remains unverified.

## Finding AI-GOV-001
Shared Key authentication allowed document listings across HR and Claims containers. This showed the potential for broad access, not a confirmed disclosure of file contents or agent access. Shared Key authentication was disabled and retested. The key-based request was blocked, while the lab user's Entra authentication still worked.

## Recommendations
- HR Assistant: conditional pilot recommendation; verify HR-only access and test responses first.
- Claims Assistant: on hold; verify restricted permissions and complete privacy review before governance approval.
- Maintain an agent register and review permissions every 90 days.

## Scope
The technical Azure tests are genuine. Agent inventory, client policies and council decisions are simulated. Foundry was blocked by sandbox policy; SharePoint was not licensed. No live Copilot or Purview audit was performed. ISO 27001, ISO 42001, NIST AI RMF and UK GDPR mappings are indicative, not certification.
