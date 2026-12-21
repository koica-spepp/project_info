# PDM content for the two SPEPP programmes. Every text is a pair: (English, Korean).
# Korean follows the source documents; English was translated for the site.
# Sources and decisions: see BUILD_NOTES.md.

KOICA = ("KOICA", "KOICA")
MOIS = ("MOIS (Korea)", "행정안전부")
RDA = ("Korea RDA", "농촌진흥청")
SEE_MOIS = ("Details in the MOIS plan", "세부 내용은 행안부 계획문서 참고")
SEE_RDA = ("Details in the Korea RDA plan", "세부 내용은 농진청 계획문서 참고")

LAOS = {
    "slug": "laos",
    "store": "spepp-laos-pdm-view",
    "title": ("Laos SPEPP Project Design Matrix", "라오스 혁신적 농촌공동체 개발 프로그램 PDM"),
    "back": ("← SPEPP evaluation site", "← 혁신적 농촌공동체 평가 사이트"),
    "eyebrow": ("Laos · Programme design · PDM", "라오스 · 사업 논리모형 · PDM"),
    "lede": (
        "The results framework of the Saemaul Plus End Poverty Program (SPEPP) in Lao PDR (2026–2031; KOICA with MOIS and Korea RDA): "
        "one impact, three outcomes, eight outputs and 22 activities in 100 villages of Champasak, Sekong and Attapeu. "
        "Page numbers refer to the source document, the project implementation plan (external draft).",
        "라오스 혁신적 농촌공동체 개발 프로그램(SPEPP, 2026–2031; KOICA·행정안전부·농촌진흥청)의 성과체계. "
        "참파삭·세콩·아따쁘 100개 마을 대상, 영향 1개, 성과 3개, 산출물 8개, 활동 22개. "
        "쪽 번호는 출처 문서인 사업 집행계획(외부용 초안) 기준임.",
    ),
    "source_note": (
        "Source: Project implementation plan (external draft), PDM on pp. 73–74; targets from the outcome and output sections (pp. 34–35, 49–69) and the output summary table (pp. 75–76). Targets are provisional until the baseline survey.",
        "출처: 사업 집행계획(외부용 초안) 73–74쪽 PDM. 목표치는 성과목표·산출물 설명(34–35쪽, 49–69쪽)과 산출물 총괄표(75–76쪽) 기준이며, 기초선조사 후 확정되는 잠정치임.",
    ),
    "impact": {
        "title": ("Reduced socio-economic poverty among residents of the three southern provinces of Lao PDR", "라오스 남부 3개주 지역주민의 사회경제적 빈곤 감소"),
        "indicators": [
            ("Multidimensional poverty index", "다차원적 빈곤지수"),
            ("Share of poor households in the project area", "사업대상 지역의 빈곤가구 비율"),
        ],
        "mov": ("Baseline, midline and endline surveys", "기초선·중간선·종료선 조사"),
        "assumptions": [
            ("No external shock or crisis (climatic, environmental, social or economic) seriously affects rural livelihoods and the local economy in the target area", "대상지역 내 기후적, 환경적, 사회적, 경제적 측면에서 농촌 생계기반 및 지역경제에 중대한 영향을 미칠 수 있는 외부적 충격 또는 위기가 발생하지 않음"),
            ("The Government of Lao PDR continues its rural development and poverty reduction policies", "라오스 정부가 농촌개발 및 빈곤감소 정책을 지속적으로 추진함"),
        ],
    },
    "outcome_mov": ("Baseline, midline and endline surveys", "기초선·중간선·종료선 조사"),
    "outcome_assumptions": [
        ("Community capacity building and decision-making are not captured by particular groups (elite capture)", "농촌공동체 역량강화 및 의사결정 과정에서 특정 집단에 의해 독점(elite capture)되지 않음"),
        ("Climate and water conditions in the target area stay at a level that does not seriously affect crop production during the project", "대상지역의 기후 및 수자원 조건이 사업기간 중 작물 생산에 중대한 영향을 미치지 않을 수준으로 유지됨"),
        ("Economic conditions inside and outside Lao PDR remain manageably stable", "라오스 내외부 경제상황이 통제 가능한 선에서 안정적으로 유지됨"),
    ],
    "output_mov": [
        ("Baseline, midline and endline surveys", "기초선·중간선·종료선 조사"),
        ("Training completion reports", "연수 결과보고서"),
        ("Textbook development report", "교재 개발 결과보고서"),
        ("Demonstration plot operating records", "전시포 운영기록"),
        ("Technology verification reports", "기술실증 결과보고서"),
        ("Education and training reports", "교육훈련 결과보고서"),
        ("Attendance lists", "참석자 명부"),
        ("PMC semi-annual and annual reports and the reports of each output", "PMC 반기/연차 보고서 및 해당 산출물 보고서"),
    ],
    "output_assumptions": [
        ("Reassignment of trained officials does not reach a level that hinders use of project results", "대상 공무원의 보직 이동이 사업성과 활용을 저해할 수준으로 발생하지 않음"),
        ("The internal rules of resident organisations and income-generation groups continue to be observed", "주민조직 및 소득증대 그룹의 내부 운영규칙이 지속적으로 준수됨"),
        ("The social environment allows women and vulnerable groups to take a real part in training and organisation", "교육 및 조직화 과정에 여성 및 취약계층이 실질적으로 참여할 수 있는 사회적 환경이 유지됨"),
        ("No large-scale natural disaster occurs", "대규모 자연재해가 발생하지 않음"),
        ("Farmers hosting on-farm trials remain willing to take part", "실증농가의 참여 의지가 유지됨"),
        ("Administrative support needed for field trials is provided on time", "현장실증에 필요한 행정지원이 적기에 제공됨"),
        ("Agricultural extension staff keep attending training", "농업지도인력의 교육 참여가 유지됨"),
        ("Those who complete training keep carrying out extension work in the field", "교육 수료자가 현장 보급활동을 지속 수행함"),
        ("Farmers remain willing to adopt the technologies", "농가의 기술수용 의지가 유지됨"),
    ],
    "preconditions": [
        ("Official commitment of the target provincial governments and designation of responsible units", "사업 대상 주정부의 공식 참여 의사 및 담당조직 지정"),
        ("Institutional basis for project permits and registration of resident organisations", "사업 관련 인허가 및 주민조직 등록을 위한 제도적 근거 확보"),
        ("Land-use rights and sites secured for the village proposal projects", "주민제안사업 시행을 위한 토지사용권 및 부지확보"),
        ("Administrative agreement on the division of roles between central and local government", "중앙–지방정부 간 역할분담에 대한 행정적 합의"),
        ("Consultation mechanism with other donors to avoid overlapping project areas", "타 공여기관과의 사업지역 중복 방지를 위한 협의체계 구축"),
        ("Security and political stability maintained in the project area", "사업 대상지역 내 치안 및 정치적 안정성 유지"),
        ("Exchange-rate and price changes do not seriously affect budget execution", "환율 및 물가 변동이 사업예산 집행에 중대한 영향을 미치지 않음"),
        ("Cooperation with local financial or microfinance institutions is possible", "현지 금융기관 또는 마이크로파이낸스 기관과의 협력 가능성 확보"),
    ],
    "inputs": [
        ("KOICA: USD 20 million, 2026–2031", "KOICA: 2,000만불, 2026–2031"),
        ("Ministry of the Interior and Safety (MOIS): USD 3.18 million, 2026–2031", "행정안전부: 318만불, 2026–2031"),
        ("Rural Development Administration (Korea RDA): USD 2.70 million, 2026–2031", "농촌진흥청: 270만불, 2026–2031"),
        ("Partner government: PMC office and administrative support for dispatched staff; dedicated project staff; selection of trainees; permits and registration for proposal projects and farmer groups; M&E staff of the MAE Department of Rural Development and Poverty Reduction for the baseline, midline and endline surveys",
         "수원기관: PMC 사무실 제공 및 파견인력 행정지원, 사업 전담인력 지정, 연수 교육생 선발, 주민제안사업·농민그룹 인허가 및 등록 지원, 기초선·중간선·종료선조사 시 농업환경부 빈곤감소국 M&E 담당자 투입"),
    ],
    "outcomes": [
        {
            "n": "1",
            "title": ("Strengthened rural community development capacity and basic living environment", "농촌공동체 개발역량 강화 및 기초환경 구축"),
            "lead": ("Mainly KOICA and MOIS", "주요 이행 주체: KOICA 및 행정안전부"),
            "indicators": [
                {"code": "1-1", "text": ("Social capital formation index (SPEPP-OC1-Q2)", "사회적 자본 형성 지수 (SPEPP-OC1-Q2)"), "target": ("+20% over baseline", "기초선 대비 20% 향상")},
                {"code": "1-2", "text": ("Share of the population using basic services built by the project (%) (SPEPP-OC1-N2)", "사업으로 구축된 기초서비스 이용 인구 비율(%) (SPEPP-OC1-N2)"), "target": ("+20% over baseline", "기초선 대비 20% 증가")},
            ],
            "outputs": [
                {
                    "code": "1.1",
                    "title": ("Strengthened capacity of the Lao government to implement development policy", "라오스 정부의 개발 정책 이행능력 강화"),
                    "indicators": [
                        {"code": "1.1-1", "text": ("Graduates of the master's degree training (persons) [beneficiaries of governance capacity-building training]", "[지역개발 거버넌스 역량강화 교육훈련 수혜자 수] 석사학위 연수 수료자 수(명)"), "target": ("4", "4명")},
                        {"code": "1.1-2", "text": ("Officials completing the senior-level invitational training and the working-level training (persons) [beneficiaries of governance capacity-building training]", "[지역개발 거버넌스 역량강화 교육훈련 수혜자 수] 고위급 초청연수 및 실무급 연수 수료자 수(명)"), "target": ("40 senior, 180 working-level", "고위급 40명, 실무급 180명")},
                        {"code": "1.1-3", "text": ("Lao-style Saemaul policy reports published (number) [policy plans (MP/AP) prepared]", "[정책 추진계획(MP/AP) 수립 건수] 라오스형 새마을 정책 보고서 발간 수(건)"), "target": ("1", "1부")},
                    ],
                    "activities": [
                        {"code": "1.1.1", "title": ("Master's degree training for working-level officials", "실무자급 공무원 대상 석사학위 연수"), "who": KOICA, "when": ("2027 Q1–2028 Q4", "2027년 1분기–2028년 4분기"), "what": ("4 officials (MAE-DRP 1, one from each provincial PAEO)", "4명(MAE-DRP 1명, 3개주 PAEO 각 1명)"), "p": "49"},
                        {"code": "1.1.2", "title": ("Invitational training in Korea for senior officials", "고위급 공무원 초청연수"), "who": MOIS, "when": None, "what": ("40 officials (10 a year for 4 years)", "40명(연 10명 × 4년)"), "p": "49–50", "more": SEE_MOIS},
                        {"code": "1.1.3", "title": ("In-country training for working-level officials", "실무급 공무원 현지연수"), "who": MOIS, "when": None, "what": ("180 officials (60 a year for 3 years)", "180명(연 60명 × 3년)"), "p": "49–50", "more": SEE_MOIS},
                        {"code": "1.1.4", "title": ("Saemaul policy consulting", "새마을 정책 컨설팅"), "who": MOIS, "when": None, "what": ("1 Lao-style Saemaul policy report", "라오스형 새마을 정책보고서 1부"), "p": "49–50", "more": SEE_MOIS},
                    ],
                },
                {
                    "code": "1.2",
                    "title": ("Strengthened organisational capacity of rural communities", "농촌 공동체의 조직 역량 강화"),
                    "indicators": [
                        {"code": "1.2-1", "text": ("Rural community trainers trained (persons) [beneficiaries of governance capacity-building training]", "[지역개발 거버넌스 역량강화 교육훈련 수혜자 수] 양성된 농촌공동체 교관 수(명)"), "target": ("20", "20명")},
                        {"code": "1.2-2", "text": ("Rural community textbooks developed (number) [curricula and teaching materials developed]", "[교육 커리큘럼 및 교보재 개발 건수] 개발된 농촌공동체 교재 수(건)"), "target": ("2", "2종")},
                        {"code": "1.2-3", "text": ("Village leaders completing training (persons) [beneficiaries of governance capacity-building training]", "[지역개발 거버넌스 역량강화 교육훈련 수혜자 수] 마을 리더 교육 수료자 수(명)"), "target": ("1,800 (600 a year for 3 years)", "1,800명(연 600명 × 3년)")},
                        {"code": "1.2-4", "text": ("Active Village Development Committees (number)", "활성화된 마을개발위원회 수(개)"), "target": ("100", "100개")},
                        {"code": "1.2-5", "text": ("[Amount of funds invested by target villages]", "[대상 마을에서 투입하는 기금 금액]"), "target": ("USD 840,000 in Village Development Funds in operation", "운용 중인 마을개발기금 84만불")},
                    ],
                    "activities": [
                        {"code": "1.2.1", "title": ("Training of rural community trainers", "농촌공동체 교육 교관 양성"), "who": MOIS, "when": None, "what": ("20 local trainers (invitational and refresher training)", "현지 교관 20명(초청연수, 보수교육)"), "p": "50–51", "more": SEE_MOIS},
                        {"code": "1.2.2", "title": ("Development of the rural community training programme", "농촌공동체 교육프로그램 개발"), "who": MOIS, "when": None, "what": ("2 textbooks (for working-level officials and for village leaders)", "교재 2종(실무공무원용, 마을 리더용)"), "p": "50–51", "more": SEE_MOIS},
                        {"code": "1.2.3", "title": ("In-country capacity-building training for village leaders", "마을리더 대상 역량강화 현지연수"), "who": MOIS, "when": None, "what": ("1,800 leaders (6 per village in 100 villages, for 3 years)", "1,800명(100개 마을 × 6명 × 3년)"), "p": "50–51", "more": SEE_MOIS},
                        {"code": "1.2.4", "title": ("Rural community training for residents", "주민 대상 농촌공동체 교육"), "who": KOICA, "when": ("May 2027–Dec 2029, once a year in each village", "2027년 5월–2029년 12월, 마을당 연 1회"), "what": ("100 residents per village in 100 villages, including women and youth", "100개 마을, 마을당 주민 100명(여성 및 청년 포함)"), "p": "51"},
                        {"code": "1.2.5", "title": ("Support for setting up and running resident organisations (VDC and VDF)", "주민조직 설립 및 운영 지원(VDC 및 VDF)"), "who": KOICA, "when": ("2027 Q1–2031 Q2", "2027년 1분기–2031년 2분기"), "what": ("VDC in all 100 villages (formed in 2027 Q1); VDF in the 46 designated poor villages, USD 15,000 on average, disbursed from 2028 Q3", "VDC: 100개 마을 전체(2027년 1분기 조직). VDF: 빈곤 지정 46개 마을, 마을당 평균 15,000불, 2028년 3분기 이후 배분"), "p": "52–54"},
                    ],
                },
                {
                    "code": "1.3",
                    "title": ("Improved village living environment", "마을 생활환경 개선"),
                    "indicators": [
                        {"code": "1.3-1", "text": ("[Village communal facilities built (number)]", "[마을 공용 시설 건립 건수]"), "target": ("100 projects approved and completed", "주민제안사업 승인 및 완료 100건")},
                    ],
                    "activities": [
                        {"code": "1.3.1", "title": ("Support for village public infrastructure: Village Proposal Project (1)", "마을 공공인프라 구축 지원: 주민제안사업(1)"), "who": KOICA, "when": ("2027 Q3–2028 Q2", "2027년 3분기–2028년 2분기"), "what": ("100 villages, USD 30,000 each; later support under 3.1.1 is graded by how each village runs this project", "100개 마을, 마을당 30,000불. 운영 결과에 따라 후속 활동(3.1.1) 차등지원"), "p": "55–57"},
                    ],
                },
            ],
        },
        {
            "n": "2",
            "title": ("Improved agricultural productivity", "농업 생산성 향상"),
            "lead": ("Mainly Korea RDA", "주요 이행 주체: 농촌진흥청"),
            "indicators": [
                {"code": "2-1", "text": ("Change in yield per unit area of main crops in demonstration village areas (t/ha) (SPEPP-OC2-N1)", "[단위 면적당 생산규모 변화율] 시범마을지역 주요작물 단위면적당 생산규모 변화율(t/ha) (SPEPP-OC2-N1)"), "target": ("+30% over baseline", "기초선 대비 30% 증가")},
                {"code": "2-2", "text": ("Share of farm households applying CSA technology (%)", "CSA 기술 적용 농가 비율(%)"), "target": ("70% or more (stated under Output 2.1, p. 59)", "70% 이상(산출물 2.1 목표, 59쪽)")},
            ],
            "outputs": [
                {
                    "code": "2.1",
                    "title": ("Climate-smart agriculture (CSA) technology developed and disseminated", "기후스마트 농업기술 개발 및 보급"),
                    "indicators": [
                        {"code": "2.1-1", "text": ("CSA demonstration plots installed and operated (number) [research infrastructure and equipment supported]", "[연구 인프라/기자재 지원 건수] 설치, 운영된 CSA 전시포장 수(개)"), "target": None},
                        {"code": "2.1-2", "text": ("CSA technologies with field verification completed (number) [varieties improved]", "[품종 개량 건수] 현장 검증을 완료한 CSA 기술 건수(건)"), "target": ("About 8", "8건 내외")},
                    ],
                    "activities": [
                        {"code": "2.1.1", "title": ("Infrastructure for CSA technology trials", "기후스마트 농업기술 실증 인프라 구축"), "who": RDA, "when": None, "what": None, "p": "58–59", "more": SEE_RDA},
                        {"code": "2.1.2", "title": ("Selection of locally adapted varieties and development of cultivation techniques", "지역 맞춤형 품종 선발 및 재배기술 개발"), "who": RDA, "when": None, "what": None, "p": "58–59", "more": SEE_RDA},
                        {"code": "2.1.3", "title": ("Technology dissemination pilot (on-farm trials and demonstration villages)", "농업기술 보급 시범사업(농가 실증 및 시범마을)"), "who": RDA, "when": None, "what": None, "p": "58–59", "more": SEE_RDA},
                    ],
                },
                {
                    "code": "2.2",
                    "title": ("Strengthened capacity in climate-smart agriculture technology", "기후스마트 농업기술 역량 강화"),
                    "indicators": [
                        {"code": "2.2-1", "text": ("Extension staff completing CSA technology training (persons) [agricultural extension agents]", "[농업기술 지도사 수] CSA 기술 교육을 이수한 농업지도인력 수(명)"), "target": ("250", "250명")},
                        {"code": "2.2-2", "text": ("Farmers reached by CSA technology training [beneficiaries of agricultural technology dissemination]", "[농업 기술 보급 수혜자 수] CSA 기술 교육 보급 수혜 농민 수"), "target": ("7,000", "7,000명")},
                    ],
                    "activities": [
                        {"code": "2.2.1", "title": ("Development of the agricultural technology training curriculum", "농업기술 교육 커리큘럼 개발"), "who": RDA, "when": None, "what": None, "p": "59", "more": SEE_RDA},
                        {"code": "2.2.2", "title": ("Training of CSA specialists (training of trainers)", "기후스마트 농업 인재 양성"), "who": RDA, "when": None, "what": ("250 agricultural extension officers and village extension workers", "농업기술 지도관 및 마을지도사 250명"), "p": "59", "more": SEE_RDA},
                        {"code": "2.2.3", "title": ("Capacity building of farmers for climate change response", "기후변화 대응 농업인 역량 강화"), "who": RDA, "when": None, "what": ("7,000 farmers (training and practice)", "농업인 7,000명(교육·실습)"), "p": "59", "more": SEE_RDA},
                    ],
                },
            ],
        },
        {
            "n": "3",
            "title": ("Increased farm household income", "농가 소득 증대"),
            "lead": ("Mainly KOICA", "주요 이행 주체: KOICA"),
            "indicators": [
                {"code": "3-1", "text": ("Change in average farm household income (SPEPP-3.1) [KOICA aggregate indicator]", "[KOICA 대표합산지표] 농가 평균 소득 변화율 (SPEPP-3.1)"), "target": ("+20% over baseline (participating households)", "참여 농가 기초선 대비 20% 증가")},
            ],
            "outputs": [
                {
                    "code": "3.1",
                    "title": ("Agribusiness and income-generation infrastructure built", "농산업 및 소득증대 인프라 구축"),
                    "indicators": [
                        {"code": "3.1-1", "text": ("Community-agreed priority projects supported (agribusiness and income-generation infrastructure) (number) (SPEPP-OP3-N1)", "지역주민간 합의된 숙원사업(농산업 및 소득증대 인프라) 지원 건수(건) (SPEPP-OP3-N1)"), "target": ("100 projects approved and completed", "주민제안사업 승인 및 완료 100건")},
                    ],
                    "activities": [
                        {"code": "3.1.1", "title": ("Support for agribusiness and income-generation infrastructure: Village Proposal Project (2)", "농산업 및 소득증대 인프라 구축 지원: 주민제안사업(2)"), "who": KOICA, "when": ("2028 Q3–2029 Q2 (the schedule chart on p. 77 marks 2029 Q3–2030 Q2)", "2028년 3분기–2029년 2분기(77쪽 추진일정표는 2029년 3분기–2030년 2분기로 표시)"), "what": ("100 villages, USD 65,000 on average, graded by performance: A 30 villages USD 80,000, B 40 villages USD 65,000, C 30 villages USD 50,000", "100개 마을, 마을당 평균 65,000불. 성과평가 등급별 차등: A 30개 마을 80,000불, B 40개 마을 65,000불, C 30개 마을 50,000불"), "p": "60–62"},
                    ],
                },
                {
                    "code": "3.2",
                    "title": ("Strengthened agribusiness and income-generation capacity", "농산업 비즈니스 및 소득증대 역량 강화"),
                    "indicators": [
                        {"code": "3.2-1", "text": ("[Beneficiaries of agribusiness and income-generation capacity-building activities]", "[농산업 소득증대 역량강화 활동 수혜자 수]"), "target": ("5,000 residents completing at least one module; 1,000 completing digital training", "교육 수료 주민(1개 모듈 이상) 누적 5,000명, 디지털 교육 이수 1,000명")},
                    ],
                    "activities": [
                        {"code": "3.2.1", "title": ("Income-generation capacity-building training", "소득증대 역량강화 교육"), "who": KOICA, "when": ("Textbook 2027 Q1 and 2028 Q1; training of trainers 2027 Q2 and 2028 Q2; resident training 2027 Q4 and 2028 Q4", "교재 개발 2027년 1분기·2028년 1분기, 교관 양성 2027년 2분기·2028년 2분기, 주민 교육 2027년 4분기·2028년 4분기"), "what": ("30 PAEO and DAEO officials as trainers; 2,500 village leaders and interested residents a year, 5,000 in total", "교관: PAEO·DAEO 공무원 30명. 주민: 마을 리더 및 관심 주민 연 2,500명(총 5,000명)"), "p": "63–65"},
                        {"code": "3.2.2", "title": ("Training in the use of digital information", "디지털 정보 활용 기술 교육"), "who": KOICA, "when": ("2027 Q1–2029 Q4, a one-day course each year, delivered in the village", "2027년 1분기–2029년 4분기(3년), 매년 1일 과정, 마을방문 교육"), "what": ("10 residents per village in 100 villages (women and youth required), 1,000 in total", "100개 마을별 주민 10명(여성 및 청년 필수 포함), 총 1,000명"), "p": "66"},
                    ],
                },
                {
                    "code": "3.3",
                    "title": ("Active income-generation groups", "주민 소득증대 그룹 활성화"),
                    "indicators": [
                        {"code": "3.3-1", "text": ("Income-generation groups established [members of producer cooperatives]", "[생산협동조합의 조합원 수] 설립된 소득증대 그룹 수"), "target": ("20 groups, registered and with a business plan approved by the PMC", "20개(당국 등록 및 PMC 사업계획 승인)")},
                        {"code": "3.3-2", "text": ("Disbursement rate of the innovative group loan fund [loans to agricultural, livestock and fishery cooperatives]", "[농축어업 관련 조합 단위 대출액] 혁신적 그룹대출 자금 실행률"), "target": ("100%", "100%")},
                    ],
                    "activities": [
                        {"code": "3.3.1", "title": ("Training on organising income-generation groups", "주민 소득증대 그룹 조직화 교육"), "who": KOICA, "when": ("2028 Q1 and 2028 Q3", "2028년 1분기, 2028년 3분기"), "what": ("980 participants: module 1, 7 per village in 100 villages; modules 2–3, 20 prospective groups of 7, twice", "980명(연인원). 모듈 1: 100개 마을 × 7명, 모듈 2–3: 20개 예비그룹 × 7명 × 2회"), "p": "67–68"},
                        {"code": "3.3.2", "title": ("On-site coaching visits to income-generation groups", "주민 소득증대 그룹 현장방문 지도"), "who": KOICA, "when": ("2028 Q4–2031 Q2, at least once a quarter", "2028년 4분기–2031년 2분기, 분기별 1회 이상"), "what": ("20 groups that took modules 2–3 of activity 3.3.1", "활동 3.3.1 모듈 2–3을 수강한 20개 그룹"), "p": "68"},
                        {"code": "3.3.3", "title": ("Group loans for innovative income-generation groups", "혁신적 소득증대 그룹 대상 그룹 대출"), "who": KOICA, "when": ("2029 Q1–2031 Q2", "2029년 1분기–2031년 2분기"), "what": ("20 registered groups with an approved business plan, up to USD 50,000 each; selected by competition across the three provinces", "사업계획이 승인된 등록 그룹 20개, 그룹당 최대 50,000불. 3개 주 전체 광역 경쟁 방식"), "p": "69–70"},
                    ],
                },
            ],
        },
    ],
}

BANGLADESH = {
    "slug": "bangladesh",
    "store": "spepp-bangladesh-pdm-view",
    "title": ("Bangladesh SPEPP Project Design Matrix", "방글라데시 혁신적 농촌공동체 개발 사업 PDM"),
    "back": ("← SPEPP evaluation site", "← 혁신적 농촌공동체 평가 사이트"),
    "eyebrow": ("Bangladesh · Programme design · PDM", "방글라데시 · 사업 논리모형 · PDM"),
    "lede": (
        "The results framework of the Saemaul Plus End Poverty Program (SPEPP) in Bangladesh (2026–2034; KOICA with MOIS and Korea RDA): "
        "one impact, three outcomes, nine outputs and 35 activities in 114 villages of Cumilla, Feni and Bogura. "
        "Page numbers refer to the source document, the planning survey report (external version).",
        "방글라데시 혁신적 농촌공동체 개발 사업(SPEPP, 2026–2034; KOICA·행정안전부·농촌진흥청)의 성과체계. "
        "Cumilla·Feni·Bogura 114개 마을 대상, 영향 1개, 성과 3개, 산출물 9개, 활동 35개. "
        "쪽 번호는 출처 문서인 기획조사 결과보고서(외부용) 기준임.",
    ),
    "source_note": (
        "Source: Planning survey report (external version), PDM on pp. 140–142; activity periods and coverage from the activity sections (pp. 32–121). The 114 villages are to be selected in 2027 from 228 candidates.",
        "출처: 기획조사 결과보고서(외부용) 140–142쪽 PDM. 활동별 기간과 대상은 활동 설명(32–121쪽) 기준. 114개 마을은 2027년 228개 후보 중 선정 예정.",
    ),
    "impact": {
        "title": ("Sustainable rural development and improved quality of life of residents", "지속가능한 농촌 발전과 향상된 주민의 삶의 질"),
        "indicators": [],
        "mov": ("Final evaluation report; partner-country databases", "종료평가 결과보고서, 수원국 DB"),
        "assumptions": [
            ("Support is not halted by a large-scale disaster, including war, during the project", "사업기간내 전쟁을 포함한 대형 재해재난의 발생으로 지원사업이 정지되지 않음"),
        ],
    },
    "outcome_mov": ("Final evaluation report", "종료평가 결과보고서"),
    "outcome_assumptions": [
        ("Participation of officials and residents is not restricted by political unrest", "정치소요 등으로 공무원 및 주민의 사업참여가 제한되지 않음"),
        ("No famine arises from successive large-scale disasters", "연속적 대형 재해재난으로 기근이 발생 않음"),
        ("The market is not distorted by indiscriminate imports of competing crops and substitutes", "경쟁작물 및 대체제의 무분별한 수입으로 시장이 왜곡되지 않음"),
    ],
    "output_mov": [
        ("Completion report", "종료보고서"),
        ("Annual project reports", "사업연례보고서"),
        ("Project progress reports", "사업진도보고서"),
        ("Training reports", "연수보고서"),
    ],
    "output_assumptions": [],
    "preconditions": [
        ("Willingness of villages in the project area to take part is confirmed", "본 사업에 대한 사업대상지 마을 참여 의지 확인"),
        ("The central government formally notifies local governments in the project area and agreements are concluded for their participation", "사업 대상지 소재 지방정부 참여를 위한 중앙정부 공식적 안내 및 협약 체결"),
    ],
    "inputs": [
        ("KOICA: USD 30 million (about USD 42 million with the two other agencies), 2026–2034", "KOICA: 3,000만불(3개 기관 합계 약 4,200만불), 2026–2034"),
        ("Rural Development Administration (Korea RDA): USD 6.7 million, provided separately (USD 3.11 million paid to BARC, USD 3.59 million executed by KOPIA)", "농촌진흥청: 670만불 별도지원(311만불 BARC 지급, 359만불 KOPIA 집행)"),
        ("Ministry of the Interior and Safety (MOIS, Korea Saemaul Undong Center): USD 5.7 million, provided separately", "행정안전부(새마을운동중앙회): 570만불 별도지원"),
        ("Partner government: counterpart funding to be decided; site for the Saemaul training centre", "수원기관: 대응자금 향후 결정, 새마을 훈련센터 부지"),
    ],
    "outcomes": [
        {
            "n": "1",
            "title": ("Strengthened government and community governance", "강화된 정부 및 주민 거버넌스"),
            "indicators": [
                {"code": "1.A", "text": ("Agricultural and rural development institutions improved (number, yes/no)", "농업·농촌개발 제도 개선 수(건, Yes/No)"), "target": None},
                {"code": "1.B", "text": ("Share of the population using basic services built by the project", "사업으로 구축된 기초서비스 이용 인구 비율"), "target": None},
            ],
            "outputs": [
                {
                    "code": "1.1",
                    "title": ("Government capacity strengthened (IP1)", "정부 역량 강화 (IP1)"),
                    "indicators": [
                        {"code": "1.1.A", "text": ("Officials trained (cumulative)", "연수 받은 공무원(누계)"), "target": ("6,290", "6,290명")},
                        {"code": "1.1.B", "text": ("Draft policy proposal for a rural development model", "농촌개발 모델(안) 정책제안서 초안"), "target": None},
                    ],
                    "assumptions": [("Training strengthens the engagement of responsible officials, and key trained post-holders stay in their duties during the project without transfer or resignation", "교육훈련을 통해 담당공무원의 사업 참여도가 강화되고 교육훈련을 받은 주요 당직자는 사업기간내 전직 및 이직 없이 해당 직무를 담당함")],
                    "activities": [
                        {"code": "1.1.1", "title": ("Master's degree training for working-level officials", "공무원(실무급) 석사연수 사업 실시"), "who": KOICA, "when": ("2027 Q1–2029 Q2", "2027년 1분기–2029년 2분기"), "what": ("4 officials (2 from MoLGRDC policy units, 2 from training institutes such as BARD, RDA Bogura and NILG)", "4명(MoLGRDC 정책부서 2명, BARD·RDA·NILG 등 연수기관 2명)"), "p": "32"},
                        {"code": "1.1.2", "title": ("Policy consulting to establish a rural development model", "농촌개발 모델 수립 위한 정책 컨설팅 실시"), "who": MOIS, "when": ("2027 Q1–2033 Q3", "2027년 1분기–2033년 3분기"), "what": ("11 experts (3 Korean, 8 Bangladeshi)", "전문가 11명(한국 3명, 방글라데시 8명)"), "p": "32–33"},
                        {"code": "1.1.3", "title": ("Invitational training in Korea for senior and working-level officials", "공무원(고위급&실무급) 한국 초청연수 실시"), "who": MOIS, "when": ("Senior 2026–2030, working-level 2029–2033; one week per round", "고위급 2026–2030년, 실무급 2029–2033년, 회당 1주"), "what": ("60 officials in 6 rounds (10 senior × 3, 10 working-level × 3)", "60명, 6회(고위급 10명 × 3회, 실무급 10명 × 3회)"), "p": "34–36"},
                        {"code": "1.1.4", "title": ("In-country training for senior and working-level officials", "공무원(고위급&실무급) 현지연수 실시"), "who": KOICA, "when": ("2027 Q2–2033 Q3", "2027년 2분기–2033년 3분기"), "what": ("6,226 cumulative (5,903 officials, 323 SPEPP task force members)", "누계 6,226명(공무원 5,903명, SPEPP 추진단 323명)"), "p": "37–47"},
                    ],
                },
                {
                    "code": "1.2",
                    "title": ("Community capacity strengthened (IP2)", "주민 역량 강화 (IP2)"),
                    "indicators": [
                        {"code": "1.2", "text": ("Community leaders trained (cumulative)", "연수를 받은 주민 지도자(누계)"), "target": ("6,840", "6,840명")},
                    ],
                    "assumptions": [("People who care about village development and have enough education to cooperate and negotiate with local government are chosen as community representatives", "마을 발전에 관심 있고 지방정부와 협력 및 협상할 수 있는 일정정도 교육수준을 갖춘 인적자원이 주민대표로 선발됨")],
                    "activities": [
                        {"code": "1.2.1", "title": ("Organisation of and support for the integrated steering committees", "통합운영위원회 조직 및 활동 지원"), "who": KOICA, "when": ("2027 Q2–2034 Q2", "2027년 2분기–2034년 2분기"), "what": ("SPEPP task force (TFT) of 779 members in 19 Upazilas and 38 Unions; Village Development Committees, up to 10 members in each of 114 villages", "SPEPP 추진단(TFT) 779명(19개 Upazila, 38개 Union), 마을개발위원회(VDC) 114개 마을 × 최대 10명"), "p": "48–49"},
                        {"code": "1.2.2", "title": ("Community capacity-building training for village leaders", "마을지도자 공동체 역량강화 교육 실시"), "who": MOIS, "when": ("2026 Q3–2033 Q4 (materials 2026–2027, training from 2028)", "2026년 3분기–2033년 4분기(2026–2027년 교재 개발, 2028년 이후 교육)"), "what": ("6,840 (up to 10 leaders × 114 villages × 6 courses)", "6,840명(최대 10명 × 114개 마을 × 6개 과정)"), "p": "50–55"},
                        {"code": "1.2.3", "title": ("Community capacity-building training for residents", "마을주민 공동체 역량강화 교육 실시"), "who": KOICA, "when": ("2028 Q2–2033 Q4; VDC meeting every quarter, village assembly once a year", "2028년 2분기–2033년 4분기. VDC 정기회의 분기 1회, 마을 총회 연 1회"), "what": ("12,540 (10 VDC members and about 100 residents in each of 114 villages)", "12,540명(114개 마을 × VDC 10명, 주민 약 100명)"), "p": "56"},
                        {"code": "1.2.4", "title": ("Invitational training for leaders of best-performing villages", "우수마을 지도자 초청연수 실시"), "who": MOIS, "when": ("2030 Q3 and 2033 Q3", "2030년 3분기, 2033년 3분기"), "what": ("20 leaders (from the 10 best-performing villages, two rounds)", "20명(성과 우수 10개 마을 지도자 × 2회)"), "p": "57–58"},
                    ],
                },
                {
                    "code": "1.3",
                    "title": ("Training base for rural community development established", "농촌공동체 개발 교육기반 구축"),
                    "indicators": [
                        {"code": "1.3", "text": ("Saemaul training centre completed", "새마을 훈련센터 준공"), "target": None},
                    ],
                    "assumptions": [("The partner and donor countries agree on a new training system for rural community development that applies lessons from Saemaul Undong and the Cumilla model", "새마을 운동과 쿠밀라 모델의 교훈이 적용된 새로운 수원국 농촌공동체 개발 교육체계에 수원국 및 공여국이 합의함")],
                    "activities": [
                        {"code": "1.3.1", "title": ("Invitational training for training-centre instructors", "연수원 교관양성 초청연수 실시"), "who": MOIS, "when": ("2027 (basic) and 2030 (advanced)", "2027년(기본과정), 2030년(심화과정)"), "what": ("10 instructors from BARD, RDA Bogura, NILG and BRDB, two rounds", "BARD·RDA·NILG·BRDB 교관 10명, 2회"), "p": "59–61"},
                        {"code": "1.3.2", "title": ("Joint research and development of the centre's training programmes", "연수원 교육사업 공동연구/개발"), "who": KOICA, "when": ("2027 Q1–2027 Q3", "2027년 1분기–2027년 3분기"), "what": ("3 BARD researchers and 3 Korean experts", "현지 전문가(BARD) 3명, 한국 전문가 3명"), "p": "62"},
                        {"code": "1.3.3", "title": ("Construction of the training centre", "연수원 신규 건축"), "who": KOICA, "when": ("2027–2030", "2027–2030년"), "what": ("SPEPP training centre on the BARD campus", "BARD 캠퍼스 내 SPEPP 연수원"), "p": "63–66"},
                        {"code": "1.3.4", "title": ("Equipment for the training centre", "연수원 기자재 지원"), "who": KOICA, "when": ("2029 Q1–2031 Q2", "2029년 1분기–2031년 2분기"), "what": None, "p": "67–71"},
                        {"code": "1.3.5", "title": ("Dispatch of training-centre management experts", "연수원 운영전문가 파견"), "who": MOIS, "when": ("2028 Q1–2033 Q4", "2028년 1분기–2033년 4분기"), "what": ("4 experts", "분야별 전문가 4명"), "p": "72"},
                    ],
                },
                {
                    "code": "1.4",
                    "title": ("Village environment improved (IP3)", "마을환경 개선 (IP3)"),
                    "indicators": [
                        {"code": "1.4", "text": ("Village proposal projects supported", "주민제안사업 지원"), "target": ("114", "114개")},
                    ],
                    "assumptions": [("Residents of the project area show strong interest in, and take part in, activities to improve living conditions", "사업대상지 주민이 생활여건 개선 활동에 높은 관심을 보이고 참여함")],
                    "note": (
                        "Support rule. After 1.4.2, an evaluation committee grades each village A to D, and the 2029–2031 proposal projects (2.1.6, 3.2.2) are funded by grade: A 20 villages USD 30,000, B 74 villages USD 20,000, C 20 villages USD 10,000, D discontinued (p. 79). To measure the effect of this incentive, the report plans graded support in 78 villages and equal support in 36 (6 Upazilas, 12 Unions in Bogura and Cumilla), managed separately (p. 82).",
                        "지원 방식. 1.4.2 종료 후 평가위원회가 마을별 등급(A–D)을 부여하고, 2029–2031년 제안사업(2.1.6, 3.2.2)을 등급별로 차등지원함: A 20개 마을 30,000불, B 74개 마을 20,000불, C 20개 마을 10,000불, D 지원 중단(79쪽). 성과기반보상 효과 측정을 위해 78개 마을은 차등지원, 36개 마을(Bogura·Cumilla 6개 Upazila, 12개 Union)은 균등지원으로 분리 운영할 계획임(82쪽).",
                    ),
                    "activities": [
                        {"code": "1.4.1", "title": ("Pre-consulting for village environment improvement (228)", "마을환경개선 사전컨설팅 제공 (228)"), "who": KOICA, "when": ("2027", "2027년"), "what": ("228 candidate villages, twice the number to be supported", "후보 228개 마을(지원 마을의 2배수)"), "p": "73–76"},
                        {"code": "1.4.2", "title": ("Support for village environment improvement proposal projects (114)", "마을별 환경개선 제안사업지원 (114)"), "who": KOICA, "when": ("2028", "2028년"), "what": ("114 villages selected by proposal evaluation; equal support within the budget", "제안서 평가로 선정된 114개 마을, 예산 내 균등지원"), "p": "77–82"},
                        {"code": "1.4.3", "title": ("Training on managing village environment improvement projects", "마을환경 개선 사업 관리 교육 실시"), "who": KOICA, "when": ("2028, after completion of 1.4.2", "2028년(1.4.2 완료 직후)"), "what": ("4 persons per village in 114 villages", "114개 마을, 마을별 4명"), "p": "82–85"},
                    ],
                },
            ],
        },
        {
            "n": "2",
            "title": ("Improved agricultural productivity", "농업 생산성 향상"),
            "indicators": [
                {"code": "2", "text": ("Change in output per unit area", "단위면적당 생산 규모 변화율"), "target": None},
            ],
            "outputs": [
                {
                    "code": "2.1",
                    "title": ("Agricultural infrastructure built (IP5)", "농업 인프라 구축 (IP5)"),
                    "indicators": [
                        {"code": "2.1.A", "text": ("Village farmers trained", "마을농민 교육"), "target": ("4,800", "4,800명")},
                        {"code": "2.1.B", "text": ("Support for increasing agricultural production (share of planned cases supported)", "농업생산 증대 지원(계획 건수 대비 지원)"), "target": ("100%", "100%")},
                    ],
                    "assumptions": [("Agricultural extension and support run smoothly, based on crops suited to local conditions", "지역 특성을 고려한 작물을 기반으로 농업지도와 지원이 원활하게 이루어짐")],
                    "activities": [
                        {"code": "2.1.1", "title": ("Pre-consulting for farming projects (228)", "영농사업 사전 컨설팅 제공 (228)"), "who": KOICA, "when": ("2027", "2027년"), "what": ("228 candidate villages", "후보 228개 마을"), "p": "86–89"},
                        {"code": "2.1.2", "title": ("Specialised technical training for extension agents", "농촌지도사 전문기술 교육 실시"), "who": RDA, "when": ("2028 Q2–2033 Q2", "2028년 2분기–2033년 2분기"), "what": ("798 village and Upazila extension agents", "마을 및 Upazila 농촌지도사 798명"), "p": "90"},
                        {"code": "2.1.3", "title": ("Training of residents in climate-responsive farming technology", "기후대응 농업기술 주민교육 실시"), "who": RDA, "when": ("2028 Q1–2033 Q4", "2028년 1분기–2033년 4분기"), "what": ("29,760 farmers in 114 villages", "114개 마을 농업인 29,760명"), "p": "91"},
                        {"code": "2.1.4", "title": ("Basic agricultural inputs (Korea RDA)", "기초 농업생산 투입재 지원(농진청)"), "who": RDA, "when": ("2028 Q1–2033 Q4", "2028년 1분기–2033년 4분기"), "what": ("27,360 farmers in 114 villages (40 farm households per village per year); seed, fertiliser and pesticide", "114개 마을 농업인 27,360명(마을당 연간 40농가). 종자, 비료, 농약"), "p": "92"},
                        {"code": "2.1.5", "title": ("Basic agricultural inputs (KOICA)", "기초 농업생산 투입재 지원(KOICA)"), "who": KOICA, "when": ("2028 Q1–2033 Q4", "2028년 1분기–2033년 4분기"), "what": ("27,360 farmers in 114 villages (40 farm households per village per year)", "114개 마을 농업인 27,360명(마을당 연간 40농가)"), "p": "93"},
                        {"code": "2.1.6", "title": ("Support for farming activity proposal projects", "농업활동 제안사업 지원"), "who": KOICA, "when": ("2029–2031", "2029–2031년"), "what": ("114 selected villages; funding graded by performance (see Output 1.4)", "선정된 114개 마을. 성과등급별 차등지원(산출물 1.4 참조)"), "p": "94–96"},
                        {"code": "2.1.7", "title": ("Organisational training for farming projects", "영농사업 조직강화 훈련 제공"), "who": KOICA, "when": ("2030–2032", "2030–2032년"), "what": ("Farming organisations of villages that chose a farming project; 4 persons per village", "농업활동 제안사업을 선택한 마을의 영농조직, 마을별 4명"), "p": "97–100"},
                    ],
                },
                {
                    "code": "2.2",
                    "title": ("Climate change infrastructure built", "기후변화 인프라 구축"),
                    "indicators": [
                        {"code": "2.2", "text": ("Villages with climate change response infrastructure", "기후변화 대응인프라 구축"), "target": ("34 villages", "34개 마을")},
                    ],
                    "assumptions": [("Support goes mainly to areas where climate change response infrastructure is most effective", "기후변화 대응 인프라 효과가 높은 지역을 중심으로 지원됨")],
                    "activities": [
                        {"code": "2.2.1", "title": ("Pre-consulting for infrastructure projects (228)", "인프라사업 사전 컨설팅 제공 (228)"), "who": KOICA, "when": ("2026 Q3–2034 Q4, by year", "2026년 3분기–2034년 4분기, 연차별"), "what": ("228 candidate villages, with priority to areas at risk of climate damage to farm production", "후보 228개 마을(기후변화로 농업생산 피해가 우려되는 지역 중심)"), "p": "101"},
                        {"code": "2.2.2", "title": ("Support for climate-response infrastructure projects", "기후대응 인프라 사업 지원"), "who": KOICA, "when": ("2028 Q1–2030 Q4", "2028년 1분기–2030년 4분기"), "what": ("10 solar irrigation facilities, 4 combined drinking and irrigation water facilities, 20 deep wells, in villages where climate damage is worsening", "태양광 관개시설 10개, 식수-관개용수 통합 공급시설 4개, 심정 20개(기후변화 피해 심화 지역)"), "p": "102–106"},
                        {"code": "2.2.3", "title": ("Training on operating and managing infrastructure projects", "인프라사업 운영관리 교육 실시"), "who": KOICA, "when": ("2029 Q1–2032 Q4, once a year after installation, twice in total", "2029년 1분기–2032년 4분기 중 설치 후 연 1회, 총 2회"), "what": ("Users of the supported infrastructure", "지원 인프라 수혜자"), "p": "107"},
                    ],
                },
                {
                    "code": "2.3",
                    "title": ("Food crops developed (IP4)", "식량 작물 개발 (IP4)"),
                    "indicators": [
                        {"code": "2.3", "text": ("Village demonstration plots established", "마을시범포 구축"), "target": ("840 plots", "840개소")},
                    ],
                    "assumptions": [("Crops with a direct effect on climate change adaptation and productivity are selected", "기후변화 적응 및 생산성 향상에 직접적 영향을 주는 작물이 선정됨")],
                    "activities": [
                        {"code": "2.3.1", "title": ("Introduction and development of crop cultivation techniques", "작물재배기술 도입/개발"), "who": RDA, "when": ("2026 Q2–2034 Q4", "2026년 2분기–2034년 4분기"), "what": ("Cash and food crops of the project area, decided on residents' request", "사업지역 소득작목 및 식량작물(주민 요청에 따라 결정)"), "p": "108"},
                        {"code": "2.3.2", "title": ("Local adaptation trials of proven techniques and exhibition plots", "우수기술 현지화 시험/전시포설치"), "who": RDA, "when": ("2027 Q1–2034 Q4", "2027년 1분기–2034년 4분기"), "what": ("2 sites (RDA Bogura and BARD)", "2개소(RDA, BARD)"), "p": "109"},
                        {"code": "2.3.3", "title": ("Village demonstration plots", "마을별 시범포 조성/운영"), "who": RDA, "when": ("2027 Q2–2033 Q4", "2027년 2분기–2033년 4분기"), "what": ("114 villages; the activity section gives 1,368 plots (114 villages × 2 plots × 6 years)", "114개 마을. 활동 설명은 총 1,368개소(114개 마을 × 2개소 × 6년)로 기재"), "p": "109"},
                        {"code": "2.3.4", "title": ("Invitational training for outstanding extension agents", "우수 농촌지도사 초청 연수실시"), "who": RDA, "when": ("2029 Q2 and 2033 Q2", "2029년 2분기, 2033년 2분기"), "what": ("20 village and Upazila extension agents", "마을 및 Upazila 농촌지도사 20명"), "p": "110"},
                    ],
                },
            ],
        },
        {
            "n": "3",
            "title": ("Increased farm household income", "농가 소득 증대"),
            "indicators": [
                {"code": "3", "text": ("Change in average farm household income", "농가 평균 소득 변화율"), "target": None},
            ],
            "outputs": [
                {
                    "code": "3.1",
                    "title": ("Basic value chain established (IP8)", "기초 가치사슬 구축 (IP8)"),
                    "indicators": [
                        {"code": "3.1", "text": ("Aggregation centres built", "집하장 구축"), "target": ("10", "10개소")},
                    ],
                    "assumptions": [("Rural communities agree to host, and take part in, value-chain infrastructure such as village aggregation centres", "마을 집하장과 같은 가치사슬 인프라 유치에 농촌공동체가 동의하고 참여함")],
                    "activities": [
                        {"code": "3.1.1", "title": ("Construction of agricultural produce aggregation centres", "농산물 집하장 건축 지원"), "who": KOICA, "when": ("2031 Q3", "2031년 3분기"), "what": ("10 villages chosen as best-performing among the 114", "114개 마을 중 우수마을로 선정된 10개 마을"), "p": "112–113"},
                        {"code": "3.1.2", "title": ("Training on operating the aggregation centres", "농산물 집하장 운영교육 실시"), "who": KOICA, "when": ("2031 Q2 and 2032 Q1", "2031년 2분기, 2032년 1분기"), "what": ("100 operating committee members (10 per centre)", "집하장 운영위원회 100명(개소당 10명)"), "p": "114"},
                    ],
                },
                {
                    "code": "3.2",
                    "title": ("Agribusiness activated (IP9)", "농산업 비즈니스 활성화 (IP9)"),
                    "indicators": [
                        {"code": "3.2", "text": ("Agribusiness support (share of planned cases supported)", "농산업 비즈니스 지원(계획 건수 대비 지원)"), "target": ("100%", "100%")},
                    ],
                    "assumptions": [("Capable local organisations willing to take part in agribusiness are identified and take part", "농산업 비즈니스에 참여하고자 하는 역량있는 지역 조직이 선별되고 참여함")],
                    "activities": [
                        {"code": "3.2.1", "title": ("Pre-consulting for village businesses", "마을별 비즈니스 사전 컨설팅 제공"), "who": KOICA, "when": ("2027", "2027년"), "what": ("228 candidate villages", "후보 228개 마을"), "p": "115–117"},
                        {"code": "3.2.2", "title": ("Support for community-proposed businesses", "공동체별 제안 비즈니스 지원"), "who": KOICA, "when": ("2029–2031", "2029–2031년"), "what": ("Selected villages that choose agribusiness as their proposal project; funding graded by performance (see Output 1.4)", "선정 마을 중 농산업 비즈니스를 제안사업으로 선택한 마을. 성과등급별 차등지원(산출물 1.4 참조)"), "p": "118–120"},
                        {"code": "3.2.3", "title": ("Capacity building for community businesses", "공동체별 비즈니스 역량강화 제공"), "who": KOICA, "when": ("2030–2032", "2030–2032년"), "what": ("Business operating bodies of the selected villages; 4 persons per village", "선정 마을의 사업운영 주체, 마을별 4명"), "p": "121"},
                    ],
                },
            ],
        },
    ],
}

COUNTRIES = [LAOS, BANGLADESH]
