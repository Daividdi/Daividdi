<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=150&section=header&text=Daividdi%20Morais&fontColor=ffffff&fontSize=46&fontAlignY=40" alt="Daividdi Morais"/>
</p>

<p align="center">
  <b>Infrastructure, cybersecurity and AI</b> · IEEE Senior Member · MSc studies in Artificial Intelligence
</p>

<p align="center">
  <a href="https://dmorais.net">dmorais.net</a> · <a href="https://www.linkedin.com/in/daividdi/">LinkedIn</a>
</p>

I design and operate security for healthcare and regulated medical-device environments: identity, data protection, infrastructure, and the boundary between IT and operational technology. My current work is defensive AI for clinical settings, including de-identification, prompt-injection controls, and governance that keeps a clinician in the loop.

## Focus

- **Healthcare cybersecurity architecture.** Controls that protect clinical and operational systems and still hold up in an audit.
- **Defensive AI and clinical AI governance.** Guardrails for models that touch clinical text: remove identifiers before a model sees them, detect instruction smuggling, and require human review.
- **Enterprise infrastructure security.** Observability, identity, endpoint protection, and segmentation for environments that cannot stop.
- **Standards.** IEEE Senior Member, South Brazil Section, and taking part as an individual in the IEEE P2933.2 working group on TIPPSS for clinical trials and care.

## Selected work

### Clinical AI and defensive security

| Project | What it does |
| --- | --- |
| [clinical-ai-guardrails-mcp](https://github.com/Daividdi/clinical-ai-guardrails-mcp) | MCP server and library that de-identifies clinical notes and DICOM metadata (HIPAA Safe Harbor and LGPD identifiers, including CPF and CNS), checks for prompt injection and attempts to bypass clinician review, and writes a privacy-preserving audit record. Synthetic data only. |
| [soc-firewall-log-health-parser](https://github.com/Daividdi/soc-firewall-log-health-parser) | SecOps toolkit that checks whether firewall telemetry is actually arriving: detects silent log drops, blind spots after firmware upgrades or configuration changes, distributed IPsec/SSL-VPN scanner bursts, single-source brute force, high-severity IPS, malware and botnet events, and expiring security licenses. Outputs a Markdown brief and JSON for SIEM/SOAR. Synthetic data only. |
| [healthcare-ai-governance-kit](https://github.com/Daividdi/healthcare-ai-governance-kit) | Executable governance kit and release-gate validator for clinical AI systems. Scores a system manifest against 14 controls aligned with NIST AI RMF, ISO/IEC 42001, HIPAA, and LGPD, and returns go, conditional, or no-go, with hard blockers for missing clinician sign-off, PHI de-identification, audit trail, or kill-switch on high and critical-clinical systems. Includes system card, risk matrix, clinician review, and incident response templates. Synthetic data only. |
| [dicom-security-anonymizer](https://github.com/Daividdi/dicom-security-anonymizer) | DICOM security and privacy toolkit. Audits medical imaging files for preamble polyglots (CVE-2019-11687), PHI/PII in headers (HIPAA Safe Harbor, LGPD, DICOM PS3.15), private tags, and burned-in annotation risk, then sanitizes them deterministically: preamble zeroed, private tags removed, UIDs remapped, dates shifted, with a SHA-256 chain-of-custody receipt. Synthetic data only. |

### Data protection for learning content

| Project | What it does |
| --- | --- |
| [moodle-mod_pdfsecure](https://github.com/Daividdi/moodle-mod_pdfsecure) | Moodle activity that serves course PDFs with a per-user watermark written into the file, so a leaked copy can be traced to one account. The original upload is never served. |
| [moodle-local_videoguard](https://github.com/Daividdi/moodle-local_videoguard) | Serves interactive video as HLS with per-segment signed URLs, and adds a drifting per-viewer stamp over the player. |
| [moodle-search_solrfile](https://github.com/Daividdi/moodle-search_solrfile) | Moodle global search that shows the passage found inside an attached file, instead of only the activity description. |

### Learning platforms

These are real projects. They sit in their own category so they do not define the security profile.

| Project | What it does |
| --- | --- |
| [rahoot_ldap](https://github.com/Daividdi/rahoot_ldap) | Self-hosted live quiz platform, extended from Rahoot with 3D avatars, game modes, rankings, a manager dashboard, LDAP / Active Directory sign-in, and Docker deploy. |
| [moodle-mod_rahoot](https://github.com/Daividdi/moodle-mod_rahoot) | Moodle activity that embeds a self-paced quiz and syncs the result into the gradebook. |

## Hugging Face

Public demos and evaluation data for the clinical AI guardrails work. Synthetic data only.

| Resource | What it is |
| --- | --- |
| [Profile](https://huggingface.co/Daividdi) | Hugging Face profile for this work. |
| [Clinical AI Guardrails & Governance Demo](https://huggingface.co/spaces/Daividdi/clinical-ai-guardrails-demo) | Interactive Space with live HIPAA/LGPD de-identification, a prompt-injection guard, and a NIST AI RMF / ISO 42001 gate evaluator. |
| [clinical-ai-guardrails-eval](https://huggingface.co/datasets/Daividdi/clinical-ai-guardrails-eval) | Evaluation dataset of 130 synthetic English and Portuguese (Brazil) test cases for clinical PHI redaction, prompt injection, and governance readiness. |
| [Healthcare AI Security, Guardrails & Governance](https://huggingface.co/collections/Daividdi/healthcare-ai-security-guardrails-and-governance) | Curated collection of the demo, the dataset, and related public models and datasets. |
| [DICOM Security & Anonymizer Demo](https://huggingface.co/spaces/Daividdi/dicom-security-anonymizer-demo) | Interactive Space that audits synthetic DICOM files for preamble polyglots, PHI/PII, private tags, and burned-in annotation risk, then sanitizes them and re-audits the result. |

## Background

- Head of IT Infrastructure and Cybersecurity, LATAM, in medical-device manufacturing. About 20 years in infrastructure and cybersecurity.
- IEEE Senior Member.
- M.Sc. in Artificial Intelligence, Woolf University (in progress, enrolled December 2026).
- Postgraduate certificate in Leadership and Technology Management (2024).
- Technologist in Systems Analysis and Development (2012).

## Tools I work with

FortiGate, Sophos, Microsoft 365, Entra ID, Intune, Zabbix, Veeam, Proxmox, Kubernetes, Linux, Python.

Portuguese and English.
