<p align="center">
  <a href="https://vhocheng.github.io/"><picture>
    <source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/qianjiang-compact-still.webp" />
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/print/qianjiang-still.webp" />
    <source media="(max-width: 720px)" srcset="assets/print/qianjiang-compact.webp" />
    <img src="assets/print/qianjiang.webp" width="100%" alt="Weihao Cheng (程炜豪) · Hangzhou, China · Power systems and intelligent agents" />
  </picture></a>
</p>

<p align="center">
  <a href="https://vhocheng.github.io/">Home</a> &nbsp;·&nbsp;
  <a href="https://scholar.google.com/citations?user=Hi_tqZgAAAAJ" aria-label="Google Scholar">Scholar</a> &nbsp;·&nbsp;
  <a href="https://orcid.org/0009-0009-1891-4760">ORCID</a> &nbsp;·&nbsp;
  <a href="mailto:weihao_cheng@hdu.edu.cn">Email</a>
</p>

👋 I’m **Weihao Cheng (程炜豪)**, an undergraduate at [Hangzhou Dianzi University](https://www.hdu.edu.cn/), Class of&nbsp;2028.

I study **cascading failures** in power grids. In one of my simulations, opening a second line after the first one tripped let the grid serve *more* demand.

My work on **smart grids** combines power system analysis and big data analytics. I build AI agents that check restoration plans with AC power flow and use large language models to explain the trade-offs to grid operators.

I also work on biomedical signal and image processing for **smart healthcare**. I use [4D flow MRI](https://vhocheng.github.io/#paper-velosubspace) to map how blood flow changes over a heartbeat.

## Open-source projects

<p align="center">
  <a href="https://github.com/VhoCheng/corrective-switching-cascade-bounds"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/cascade-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/cascade-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/cascade-compact.svg" /><img src="assets/print/cascade.svg" width="100%" alt="Cascade Risk Bounds — Compare unserved load under different switching actions and uncertain relay settings." /></picture></a> <br />
  <a href="https://github.com/VhoCheng/PhysChronoGrid-Agent"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/agent-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/agent-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/agent-compact.svg" /><img src="assets/print/agent.svg" width="100%" alt="PhysChronoGrid-Agent — Check restoration plans with AC power flow and draft operator notes." /></picture></a> <br />
  <a href="https://github.com/VhoCheng/DRAD-CF-MPC"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/defense-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/defense-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/defense-compact.svg" /><img src="assets/print/defense.svg" width="100%" alt="DRAD-CF-MPC — Compare how different defenses protect power service from malware." /></picture></a> <br />
  <a href="https://github.com/VhoCheng/GridChart"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/charts-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/charts-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/charts-compact.svg" /><img src="assets/print/charts.svg" width="100%" alt="GridChart — Check whether voltage and current plots could come from one meter." /></picture></a>
</p>

<details>
<summary><b>IEEE 57</b> · What if line 3 trips?</summary>

<p align="center">
  <a href="https://github.com/VhoCheng/paired-cascade-certification"><picture><source media="(max-width: 720px)" srcset="assets/print/ieee57-compact.svg" /><img src="assets/print/ieee57.svg" width="100%" alt="Line 3 trips on the IEEE 57-bus system. Should we open line 32? In this simulation, doing so reduced mean unserved load by 55.91 MW across seven equally weighted scenarios. See the Python code." /></picture></a>
</p>

Once line 3 trips, could opening line 32 reduce the amount of load left unserved? Both choices passed the initial AC power flow check. I compared them in a DC cascade model with demand and scheduled generation each reduced by 2%. All seven scenarios used the same relay settings and carried equal weight.

The largest difference came when line 15 tripped next. Keeping line 32 closed left **256.32 MW** of demand unserved. Opening it first brought that loss to approximately zero. With no further outage, both choices served the full load. The **55.91 MW** average reduction applies to this operating point and these settings.

[Seven paired outcomes](https://github.com/VhoCheng/paired-cascade-certification/blob/main/data/ieee57-line3.csv) · [Replay the example in Python](https://github.com/VhoCheng/paired-cascade-certification#one-incident-on-ieee-57)

</details>

<p align="center">
  📚 <a href="https://github.com/VhoCheng/Paper-List-for-CPPS-LLM-Agent">Reading list</a> &nbsp;·&nbsp;
  <a href="https://github.com/VhoCheng?tab=repositories">All repositories ↗</a>
</p>

## Selected publications

<p align="center">
  <a href="https://www.sciencedirect.com/science/article/pii/S0951832026018697"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/ress-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/ress-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/ress-compact.svg" /><img width="100%" src="assets/print/ress.svg" alt="Closed-loop delay-aware resilience assessment of cyber–physical power systems under cascading failures — Reliability Engineering &amp; System Safety · June 2027 issue · Article" /></picture></a> <br />
  <a href="https://www.acpjournals.org/doi/full/10.7326/ANNALS-26-03992"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/annals-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/annals-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/annals-compact.svg" /><img width="100%" src="assets/print/annals.svg" alt="Artificial Intelligence–Assisted Data Extraction With a Large Language Model — Annals of Internal Medicine · 2026 · Letter" /></picture></a> <br />
  <a href="https://doi.org/10.1073/pnas.2529610122"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/pnas-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/pnas-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/pnas-compact.svg" /><img width="100%" src="assets/print/pnas.svg" alt="Integrating generative AI and physical tests to strengthen claims about emergent phenomena — PNAS · 2025 · Letter" /></picture></a>
</p>

### Manuscripts

<p align="center">
  <a href="https://github.com/VhoCheng/DRAD-CF-MPC"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/tnse-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/tnse-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/tnse-compact.svg" /><img width="100%" src="assets/print/tnse.svg" alt="Safe-Guarded Counterfactual Defense for Malware-Resilient Cyber–Physical Power Systems — IEEE TNSE · Major revision · View code" /></picture></a> <br />
  <a href="https://github.com/VhoCheng/corrective-switching-cascade-bounds"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/csf-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/csf-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/csf-compact.svg" /><img width="100%" src="assets/print/csf.svg" alt="Bounding Cascading Failure Risk for Corrective Switching in Power Grids Under Uncertain Relay Settings — Chaos, Solitons &amp; Fractals · Submitted · View code" /></picture></a>
</p>

<details>
<summary><b>Full citations and code links</b></summary>

**Published papers and letters**

**[Closed-loop delay-aware resilience assessment of cyber–physical power systems under cascading failures](https://www.sciencedirect.com/science/article/pii/S0951832026018697)**  
Haicheng Tu, Zhange Chen, **Weihao Cheng**, Yongxiang Xia, Xuetao Yang  
*Reliability Engineering & System Safety* · Vol. 282, 114067 · June 2027 issue · [DOI](https://doi.org/10.1016/j.ress.2026.114067)

**[Artificial Intelligence–Assisted Data Extraction With a Large Language Model](https://www.acpjournals.org/doi/full/10.7326/ANNALS-26-03992)**  
Zekai Yu, **Weihao Cheng**  
*Annals of Internal Medicine* · 179(12), 1816 · 2026 · Letter · [PubMed](https://pubmed.ncbi.nlm.nih.gov/43186262/)

**[Integrating generative AI and physical tests to strengthen claims about emergent phenomena](https://doi.org/10.1073/pnas.2529610122)**  
**Weihao Cheng**, Zekai Yu  
*Proceedings of the National Academy of Sciences* (PNAS) · 122(47), e2529610122 · 2025 · Letter

**Manuscripts**

**Safe-Guarded Counterfactual Defense for Malware-Resilient Cyber–Physical Power Systems**  
**Weihao Cheng**, Haicheng Tu, Youjia Ling, Yongxiang Xia, Xi Chen  
*IEEE Transactions on Network Science and Engineering* (TNSE) · **Major revision** · [Code ↗](https://github.com/VhoCheng/DRAD-CF-MPC)

**Bounding Cascading Failure Risk for Corrective Switching in Power Grids Under Uncertain Relay Settings**  
**Weihao Cheng**, Haicheng Tu, Yongxiang Xia, Xuetao Yang  
*Chaos, Solitons & Fractals* · **Submitted** · [Code ↗](https://github.com/VhoCheng/corrective-switching-cascade-bounds)

</details>

<details>
<summary><b>More medical AI papers and code</b></summary>

I also work on MRI reconstruction, multimodal diagnosis and clinical reasoning.

- **[VeloSubspace: Phase-Aware Training-Free Reconstruction for Highly Accelerated 4D Flow MRI](https://vhocheng.github.io/#paper-velosubspace)** · MICCAI Workshop, CMRx4DFlow Challenge, 2026 · Accepted · First author
- **[MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation Chains for Clinical Diagnosis](https://vhocheng.github.io/#paper-medcollab)** · NLPCC 2026 · Accepted · Co-author
- **[PathLens: A lightweight multimodal reasoner for in-depth pathology insights](https://doi.org/10.1016/j.knosys.2026.116261)** · Knowledge-Based Systems, 2026 · Co-author
- **[CardioTwin: A Physio-GPM-Driven Multimodal Foundation Model and Causally Interpretable Fusion Framework for Cardiac Digital Twins](https://vhocheng.github.io/#paper-cardiotwin)** · BME2026 · Abstract accepted for oral presentation · First author
- **[Trustworthy Cardiac Digital Twins: An Intended-Use Assurance Framework for Multimodal Modeling and Clinical Translation](https://vhocheng.github.io/#paper-tbme)** · Review manuscript submitted to IEEE Transactions on Biomedical Engineering · First author

**Code** &nbsp; [PathLens](https://github.com/HovChen/PathLens) · [IschemoAgents](https://github.com/VhoCheng/IschemoAgents) · [MedScope](https://github.com/VhoCheng/MedScope) · [DentVision](https://github.com/VhoCheng/DentVision) · [AI Agent References](https://github.com/VhoCheng/AIAgent-References) · [Medical Reasoning LLMs](https://github.com/HovChen/Paper-List-for-Medical-Reasoning-Large-Language-Models)

</details>

<details>
<summary><b>Radiology and other clinical letters</b></summary>

- [Domain-Specific LLMs in Radiology: Considerations for Cross-Site and Temporal Robustness](https://doi.org/10.1148/radiol.252758) · Radiology, 2026 · First author
- [Integrating Artificial Intelligence Into Endoscopy Education: Evidence, Gaps, and Future Directions](https://doi.org/10.1111/den.70114) · Digestive Endoscopy, 2026 · First and corresponding author
- [Advancing personalized risk assessment in post-TIPS hepatic encephalopathy: insights and future directions](https://doi.org/10.1007/s12072-026-11043-1) · Hepatology International, 2026 · First author
- [Artificial intelligence-assisted CCTA for coronary stenosis detection: Diagnostic promise, methodological nuances, and directions for clinical translation](https://doi.org/10.1016/j.ejrad.2026.112670) · European Journal of Radiology, 2026 · First and corresponding author

[Publication archive ↗](https://vhocheng.github.io/#publications)

</details>

## Experience & service

<p align="center">
  <a href="https://vhocheng.github.io/#experience"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/path-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/path-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/path-compact.svg" /><img width="100%" src="assets/print/path.svg" alt="2024 · Began my undergraduate studies at HDU. 2025 · First-author letter in PNAS. 2026 · MICCAI Reviewer Honorable Mention. 2027 · ICLR conference reviewer." /></picture></a>
</p>

I joined the School of Communication Engineering at Hangzhou Dianzi University in 2024. I work with **Huihui Ye**, **Haicheng Tu** and **Feiwei Qin**, my academic advisors.

- **[Ant Group](https://vhocheng.github.io/#experience)** · Intern at Ant Afu Health Business Group, working on reasoning and evaluation for LLM agents.
- **JoVE** · Guest editor for [AI in Medical Imaging Diagnostics](https://www.jove.com/cn/topical-collections/5797/artificial-intelligence-in-medical-imaging-diagnostics-reproducible-protocols-from-data-curation-to-clinical-validation).
- **Conference reviewer** · ICLR&nbsp;2027 · MICCAI&nbsp;2026 · NLPCC&nbsp;2026 · CTESP&nbsp;2026 · IEEE&nbsp;ICHI&nbsp;2026

<details>
<summary><b>Honors and academic memberships</b></summary>

- **MICCAI 2026** · I received a Reviewer Honorable Mention in my sophomore year.
- **JoVE** · [Guest editor profile](https://www.jove.com/cn/topical-collections/editor/8992/weihao-cheng) · [AI in Medical Imaging Diagnostics](https://www.jove.com/cn/topical-collections/5797/artificial-intelligence-in-medical-imaging-diagnostics-reproducible-protocols-from-data-curation-to-clinical-validation)
- **National Second Prize, team leader** · China Undergraduate Mechanical Engineering Innovation & Creativity Competition, Intelligent Manufacturing Competition, 2026
- **“Qiuxin Star”** · Youth Hangdian Top 100 Outstanding Students · The only sophomore recipient in my school
- **Project leader** · National Undergraduate Innovation and Entrepreneurship Training Program, 2026
- **Journal reviewer** · World Journal of Gastrointestinal Surgery · World Journal of Psychiatry · World Journal of Gastroenterology
- **Student member** · CCF · CIC · CMES · CAAI · CSIG · CSBME

</details>

<details>
<summary><b>Credentials and campus experience</b></summary>

- **Ant Group** · Intern at Ant Afu Health Business Group, working on LLM agents, reasoning and evaluation.
- **Large Language Model Development Engineer** · Datawhale and Inspur Information
- **HarmonyOS Application Developer** · Foundation Certification, Huawei Developers
- **Artificial Intelligence Trainer** · Junior and Advanced, Alibaba DAMO Academy and Alibaba Cloud
- **Zhejiang Provincial Computer Rank Examination** · Level 2 in Python programming and Level 3 in computer networks
- **Campus outreach** · NetEase Games, Xiaohongshu, Tonghuashun and GoodWe
- **Internships and training** · Chaoxing Xuexitong and Gaotu

[Experience and credentials ↗](https://vhocheng.github.io/#experience)

</details>

### Tools I use

<p align="center">
  <picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/tools-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/tools-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/tools-compact.svg" /><img src="assets/print/tools.svg" width="100%" alt="Python, PyTorch, Hugging Face, LangChain, Git, Docker and Linux" /></picture>
</p>

### GitHub activity

<p align="center">
  <a href="https://github.com/VhoCheng?tab=overview"><picture>
    <source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/activity-compact-still.svg" />
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/print/activity-still.svg" />
    <source media="(max-width: 720px)" srcset="assets/print/activity-compact.svg" />
    <img width="100%" src="assets/print/activity.svg" alt="My GitHub contributions by month and my active days over the last 12 calendar months, through the last completed UTC day. Open my GitHub contribution calendar." />
  </picture></a>
</p>

<p align="center">
  <a href="https://github.com/VhoCheng?tab=overview"><picture><source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=VhoCheng&amp;theme=default&amp;hide_border=false&amp;background=0D1117&amp;border=0D1117&amp;stroke=28484B&amp;ring=73B2A8&amp;fire=E9B16B&amp;currStreakLabel=9AD4CC&amp;sideLabels=B9D7D7&amp;sideNums=E3F1EC&amp;currStreakNum=E3F1EC&amp;dates=A2B8BC&amp;border_radius=0" /><img width="555" src="https://streak-stats.demolab.com/?user=VhoCheng&amp;theme=default&amp;hide_border=false&amp;background=FFFFFF&amp;border=FFFFFF&amp;stroke=CBDFD9&amp;ring=78A79D&amp;fire=C58C4B&amp;currStreakLabel=285E5E&amp;sideLabels=375F63&amp;sideNums=173E47&amp;currStreakNum=173E47&amp;dates=52696F&amp;border_radius=0" alt="GitHub Streak Stats · Total contributions, current streak and longest streak across all years" /></picture></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/VhoCheng/VhoCheng/output/github-contribution-grid-snake-dark.svg" />
    <img width="100%" alt="An animated snake tracing my GitHub contributions" src="https://raw.githubusercontent.com/VhoCheng/VhoCheng/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

### Visitors & followers

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=VhoCheng&amp;label=PROFILE+VIEWS&amp;color=357B75&amp;style=for-the-badge" alt="GitHub profile views from Komarev" height="21" />
  <img src="https://visitor-badge.laobi.icu/badge?page_id=VhoCheng.VhoCheng&amp;left_color=%23555555&amp;right_color=%23357B75" alt="Visitor badge from Laobi" height="21" />
  <a href="https://github.com/VhoCheng?tab=followers"><img src="https://img.shields.io/github/followers/VhoCheng?label=Followers&amp;style=for-the-badge&amp;color=357B75&amp;labelColor=555555" alt="GitHub followers" height="21" /></a>
  <br />
  <sub>Komarev and Laobi count profile visits independently.</sub>
</p>

<p align="center">
  <a href="mailto:weihao_cheng@hdu.edu.cn">weihao_cheng@hdu.edu.cn</a>
</p>

<p align="center">
  <a href="https://vhocheng.github.io/"><picture><source media="(max-width: 720px) and (prefers-reduced-motion: reduce)" srcset="assets/print/lake-compact-still.svg" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/print/lake-still.svg" /><source media="(max-width: 720px)" srcset="assets/print/lake-compact.svg" /><img src="assets/print/lake.svg" width="100%" alt="梧高凤必至，花香蝶自来" /></picture></a>
</p>
