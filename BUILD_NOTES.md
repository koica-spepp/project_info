# Build notes

Sources and build decisions for each page. These notes are for the team maintaining the site and are not linked from the pages.

## Status

Built 21 Dec 2026 from planning documents, before the evaluation contract was concluded. Both PDMs should be replaced when KOICA issues the final PD for each country.

## Laos PDM (`laos/pdm/index.html`)

### Sources

- `2. (외부용-초안) 사업 집행계획.pdf` (Dropbox `KOICA_혁신농촌공동체(혁농)/_gDrive_.../0. 제안서 참고서류/4-1. 사업 참고자료(라오스)/`)
  - PDM table: pp. 73–74 (impact, outcomes, outputs, indicators, means of verification, assumptions, activities, inputs, pre-conditions)
  - Outcome targets: 성과목표별 이행방향, pp. 34–35 (provisional, to be fixed after the baseline survey)
  - Output targets and activity periods, coverage and agencies: activity sections, pp. 49–69, and the output summary table (POD), pp. 75–76
  - Schedule chart: p. 77

### Decisions

- The document is marked 외부용-초안 (external draft).
- Page numbers are the printed page numbers, read from the footers in the extracted text. A reference could be off by one page.
- The PDM gives means of verification and assumptions by level, not by indicator or output. Outcome tables show verification in a merged column; output-level verification and assumptions are listed once in the closing section.
- Activities led by MOIS (1.1.2–1.1.4, 1.2.1–1.2.3) and Korea RDA (2.1.1–2.2.3) are not detailed in the KOICA plan, which refers to each agency's own plan. Their coverage figures come from the output targets on pp. 49–50 and 59.
- Outcome 2-2 has no target in the outcome section; the 70% figure is from the Output 2.1 targets (p. 59).
- Activity 3.1.1: the activity section gives 2028 Q3–2029 Q2, the schedule chart on p. 77 marks 2029 Q3–2030 Q2. Both are shown.
- Activity 2.1.1 is named 기후스마트 농업기술 실증 인프라 구축 in the PDM and 기후스마트농업기술 교육용 인프라 지원 in the activity section; the page follows the PDM.
- Typos corrected from the PDM: "기초거비스" to "기초서비스" (indicator 1-2), "디지털 정보 활동 기술 교육" to "디지털 정보 활용 기술 교육" (activity 3.2.2).
- Output 3.2 is named 농산업 비즈니스 및 소득증대 역량 강화 in the PDM and 농산업 비즈니스 역량 강화 in the POD; the page follows the PDM.

## Bangladesh PDM (`bangladesh/pdm/index.html`)

### Sources

- `2. 기획조사 결과보고서(외부용).pdf` (same Dropbox folder, `4-2. 사업 참고자료(방글라데시)/`)
  - PDM table: pp. 140–142
  - Activity periods, coverage and agencies: activity sections, pp. 32–121
  - Graded support table: p. 79; graded and equal support areas (78 and 36 villages): p. 82

### Decisions

- The PDM gives no impact indicator and no targets at outcome level; the page says so.
- The PDM numbers one assumption per output; each is shown under its output.
- Activity titles follow the PDM table. Section headings differ for some activities (for example 1.2.1 is headed 농촌공동체 통합 운영관리 지원 in the activity section).
- Inconsistencies in the source, shown as they are:
  - Indicator 2.3 gives 840 village demonstration plots; activity 2.3.3 gives 1,368 (114 villages × 2 plots × 6 years).
  - Indicator 2.1.A gives 4,800 village farmers trained; activity 2.1.3 gives 29,760 farmers.
  - The body text on pp. 81 and 97 calls 농업활동 제안사업 "활동 2.1.5"; the PDM and the section heading number it 2.1.6 (2.1.5 is the KOICA input support).
  - Activity 1.1.2 is given as 2027 Q1–2033 Q3 "(총 18개월)".
- "RDA" in the Bangladesh documents can mean the Korean Rural Development Administration (농촌진흥청) or the Rural Development Academy in Bogura. The English text uses "Korea RDA" and "RDA Bogura".
- "IP1" to "IP9" labels on outputs are kept as in the source.

## Landing page (`index.html`)

- Programme facts: the two documents above (period, budget, sites, partner agencies).
- No evaluation design is described yet; add it after the inception report.

## Korean and English

Korean follows the source documents. English text was translated for the site, except the programme name (Saemaul Plus End Poverty Program, SPEPP), which is the official English name in both documents.

## Template

Styles, language switch and page structure come from `koica-papua/project_info` (PDM page of 2 Nov 2026). Differences: indicator tables have Indicator, Target and Means of verification columns (the source PDMs have no baselines or yearly targets); each activity shows its implementing agency, period, coverage and source page; the generator is kept in the repository.
