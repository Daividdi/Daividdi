<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=170&section=header&text=Daividdi%20Morais&fontColor=ffffff&fontSize=48&fontAlignY=40" alt="Daividdi Morais"/>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/daividdi/">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=19&pause=1400&color=36BCF7&center=true&vCenter=true&width=700&lines=Head+of+IT+Infrastructure+%26+Cybersecurity+%7C+LATAM;Observability+%C2%B7+DLP+%C2%B7+Identity+%C2%B7+IT%2FOT+security;IEEE+Senior+Member;Open-source+tools+for+secure+learning+and+collaboration" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/daividdi/"><img src="https://img.shields.io/badge/LinkedIn-daividdi-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:daividdi@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"></a>
  <img src="https://img.shields.io/badge/IEEE-Senior%20Member-00629B?style=flat-square&logo=ieee&logoColor=white" alt="IEEE Senior Member">
</p>

```text
daividdi@infra:~$ whoami
ROLE       : Head of IT Infrastructure & Cybersecurity, LATAM
SECTOR     : Medical device manufacturing (IT + OT/ICS)
FOCUS      : Observability · DLP · identity · vulnerability management · IT/OT security
BUILDS     : Open-source tools for learning platforms and corporate collaboration
EXPERIENCE : 20+ years
MISSION    : Keep regulated operations running, secure and auditable
```

## What I care about

- **Systems you can see into.** Monitoring, alerting and service-level objectives so problems show up before users report them.
- **Data protection that is honest about its limits.** Controls that make leaks attributable and hard, and documentation that says plainly what they cannot stop.
- **Security that survives real operations.** Controls that work on a factory floor and in an audit, not only on a slide.
- **Sharing what works.** I publish the tools I build and take part in IEEE standards work.

## What I build

### 🛡️ Data protection (DLP) for learning content

<table>
  <tr>
    <td width="50%">
      <a href="https://github.com/Daividdi/moodle-mod_pdfsecure"><b>📄 moodle-mod_pdfsecure</b></a><br>
      Serves course PDFs with a per-user watermark written into the file itself, so a leaked copy traces back to one account. The original upload is never served, and it fails closed if a PDF cannot be stamped.
    </td>
    <td width="50%">
      <a href="https://github.com/Daividdi/moodle-local_videoguard"><b>🎬 moodle-local_videoguard</b></a><br>
      Serves interactive video as HLS with per-segment signed URLs validated by nginx, so a copied address is useless. Adds a drifting per-viewer stamp over the player.
    </td>
  </tr>
</table>

### 🎮 Learning platform

<table>
  <tr>
    <td width="50%">
      <a href="https://github.com/Daividdi/rahoot_ldap"><b>🕹️ Rahoot (extended fork)</b></a><br>
      Kahoot-style live quiz platform, forked from Rahoot and extended far beyond it: 3D avatars (VRM, Three.js), Classic, Solo and Team vs Team modes, XP, levels and tier badges, weekly rankings, a manager analytics dashboard, SQLite history, LDAP / Active Directory sign-in and one-command Docker + nginx deploy.
    </td>
    <td width="50%">
      <a href="https://github.com/Daividdi/moodle-mod_rahoot"><b>🧩 moodle-mod_rahoot</b></a><br>
      Graded Moodle activity that embeds a self-paced Rahoot quiz. The grade is the share of correct answers, results are matched to the Moodle user by directory account and synced into the gradebook every five minutes.
    </td>
  </tr>
  <tr>
    <td colspan="2">
      <a href="https://github.com/Daividdi/moodle-search_solrfile"><b>🔎 moodle-search_solrfile</b></a><br>
      Global search that shows the passage found inside an attached file, instead of the activity description Moodle shows by default.
    </td>
  </tr>
</table>

### 🌐 Collaboration and cyber

<table>
  <tr>
    <td width="50%">
      <b>🛰️ HALO</b> <sub>(corporate social network · public fork planned)</sub><br>
      Corporate social network built in-house. Link coming once a public version exists.
    </td>
    <td width="50%">
      <a href="https://github.com/Daividdi/ARTEX-CC"><b>🛠️ ARTEX-CC</b></a> <sub>(fork · Go · AGPL-3.0)</sub><br>
      Autonomous pentest platform exposed as MCP tools for Claude Code.<br>
      <b>Next:</b> a guardrail layer for authorized engagements: scope enforcement, an audit trail of every tool call and an OT-safe mode.
    </td>
  </tr>
</table>

<sub>Offensive tooling is used only on systems I own or have explicit permission to test.</sub>

## Latest releases

<!-- RELEASES:START -->
- [moodle-mod_pdfsecure](https://github.com/Daividdi/moodle-mod_pdfsecure) · last update 2026-11-24
- [moodle-local_videoguard](https://github.com/Daividdi/moodle-local_videoguard) · last update 2026-08-10
- [moodle-search_solrfile](https://github.com/Daividdi/moodle-search_solrfile) · last update 2026-08-17
- [moodle-mod_rahoot](https://github.com/Daividdi/moodle-mod_rahoot) · last update 2026-09-28
- [rahoot_ldap](https://github.com/Daividdi/rahoot_ldap) · last update 2026-12-15
<!-- RELEASES:END -->

## In operations

- 📈 **Observability:** monitoring and alerting with Zabbix, and service-level objectives and SRE practices for cloud workloads
- 🖥️ **Infrastructure:** virtualization capacity planning on Proxmox, patch management with WSUS, network expansion between buildings over fiber
- 🔐 **Identity and endpoints:** Microsoft 365, Entra ID, Intune and Defender, plus firewall and endpoint protection
- 🏭 **OT/ICS:** security governance for the factory floor in a regulated medical device plant
- 🎓 **Platforms:** Moodle operation and deployment, with the plugins above running in production

## Career milestones

- 🏭 **Head of IT Infrastructure & Cybersecurity, LATAM** at a global medical device manufacturer (current)
- 🛡️ Responsible for security of the factory and planning center, and Brazil's regional security contact in the global security network
- 🎖️ **IEEE Senior Member**, South Brazil Section · active member of the **IEEE P2933.2** working group (TIPPSS for clinical trials and care)
- 🎓 **M.Sc. in Artificial Intelligence**, Woolf University (enrolled Dec 2026)
- 🎓 Postgraduate certificate in Leadership and Technology Management, Faculdade Conquer (2024)
- 🎓 Technologist in Systems Analysis and Development, FASM (2012)

## Learning pathways

- 🔐 **Security path:** CISSP domains, with [study resources](https://github.com/Daividdi/CISSP-Study-Resources) I keep on my profile
- 🐍 **Python** for security and operations automation
- 🤖 **Artificial Intelligence:** M.Sc. at Woolf University
- 📐 **Standards:** IEEE P2933.2, TIPPSS for clinical trials and care

## Stack

<img src="https://skillicons.dev/icons?i=linux,windows,azure,docker,kubernetes,nginx,php,python,ts,nodejs,nextjs,sqlite,threejs,powershell,bash,git&perline=16" alt="Tech stack"/>

<sub>Also: Zabbix · Proxmox · WSUS · Microsoft 365 · Entra ID · Intune · Defender · Moodle · Solr · HLS · ffmpeg</sub>

## Open to

Observability and SRE, data protection for learning platforms, IT/OT security for regulated manufacturing, and Kubernetes / cloud collaboration. Portuguese and English.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,100:0f2027&height=90&section=footer" alt=""/>
</p>
