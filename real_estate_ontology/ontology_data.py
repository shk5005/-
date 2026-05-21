# Real Estate Ontology Knowledge Graph Data
# Entities: Sector, Company, REIT, AssetManager, Location, EconomicIndicator, Regulation, BehavioralFactor, MarketTrend

ONTOLOGY = {
    "nodes": [
        # ─── SECTORS (섹터) ───────────────────────────────────────────
        {
            "id": "sec_residential", "label": "주거용\n부동산", "group": "sector",
            "type": "Sector", "korean": "주거용 부동산",
            "description": "아파트, 빌라, 단독주택 등 주거 목적 부동산",
            "metrics": {"평균수익률": "3~5%", "리스크": "중간", "유동성": "높음", "시장규모": "약 2,000조 원"},
            "value": 50
        },
        {
            "id": "sec_commercial", "label": "상업용\n부동산", "group": "sector",
            "type": "Sector", "korean": "상업용 부동산",
            "description": "상가, 근린생활시설, 복합용도 상업시설",
            "metrics": {"평균수익률": "4~6%", "리스크": "중상", "유동성": "중간", "시장규모": "약 500조 원"},
            "value": 35
        },
        {
            "id": "sec_office", "label": "오피스", "group": "sector",
            "type": "Sector", "korean": "오피스",
            "description": "프라임급 오피스, 지식산업센터 등 업무용 시설",
            "metrics": {"평균수익률": "4~5%", "리스크": "중간", "유동성": "중간", "공실률": "약 8%"},
            "value": 38
        },
        {
            "id": "sec_logistics", "label": "물류/창고", "group": "sector",
            "type": "Sector", "korean": "물류·창고",
            "description": "물류센터, 냉동창고, 이커머스 풀필먼트 센터",
            "metrics": {"평균수익률": "5~7%", "리스크": "낮음", "유동성": "낮음", "성장률": "연 15%↑"},
            "value": 40
        },
        {
            "id": "sec_retail", "label": "리테일", "group": "sector",
            "type": "Sector", "korean": "리테일",
            "description": "백화점, 쇼핑몰, 스트리트 리테일",
            "metrics": {"평균수익률": "4~6%", "리스크": "중상", "유동성": "낮음", "공실률": "약 12%"},
            "value": 30
        },
        {
            "id": "sec_industrial", "label": "산업용\n부동산", "group": "sector",
            "type": "Sector", "korean": "산업용 부동산",
            "description": "공장, 제조시설, 연구개발(R&D) 파크",
            "metrics": {"평균수익률": "3~4%", "리스크": "중간", "유동성": "낮음"},
            "value": 28
        },
        {
            "id": "sec_hospitality", "label": "호텔/\n리조트", "group": "sector",
            "type": "Sector", "korean": "호텔·리조트",
            "description": "특급호텔, 리조트, 서비스드 레지던스",
            "metrics": {"평균수익률": "2~4%", "리스크": "높음", "유동성": "낮음"},
            "value": 25
        },

        # ─── LARGE CONSTRUCTION COMPANIES (대형건설사) ────────────────
        {
            "id": "com_samsung_ct", "label": "삼성물산", "group": "company",
            "type": "Company", "korean": "삼성물산",
            "description": "래미안 브랜드 보유, 국내 최대 건설사 중 하나",
            "metrics": {"매출": "약 18조 원", "신용등급": "AA+", "주력브랜드": "래미안"},
            "value": 42
        },
        {
            "id": "com_hyundai", "label": "현대건설", "group": "company",
            "type": "Company", "korean": "현대건설",
            "description": "힐스테이트·아이파크 브랜드, 국내외 대형 프로젝트 수행",
            "metrics": {"매출": "약 17조 원", "신용등급": "AA", "주력브랜드": "힐스테이트"},
            "value": 40
        },
        {
            "id": "com_gs", "label": "GS건설", "group": "company",
            "type": "Company", "korean": "GS건설",
            "description": "자이(Xi) 브랜드로 주거 시장 선도",
            "metrics": {"매출": "약 11조 원", "신용등급": "A+", "주력브랜드": "자이(Xi)"},
            "value": 35
        },
        {
            "id": "com_daewoo", "label": "대우건설", "group": "company",
            "type": "Company", "korean": "대우건설",
            "description": "푸르지오 브랜드, 주거·플랜트 전문",
            "metrics": {"매출": "약 9조 원", "신용등급": "A", "주력브랜드": "푸르지오"},
            "value": 32
        },
        {
            "id": "com_posco", "label": "포스코이앤씨", "group": "company",
            "type": "Company", "korean": "포스코이앤씨",
            "description": "더샵 브랜드, 산업·플랜트 강점",
            "metrics": {"매출": "약 8조 원", "신용등급": "AA-", "주력브랜드": "더샵"},
            "value": 30
        },
        {
            "id": "com_sk", "label": "SK에코플랜트", "group": "company",
            "type": "Company", "korean": "SK에코플랜트",
            "description": "친환경·에너지 인프라 특화, 물류 개발 확대",
            "metrics": {"매출": "약 6조 원", "신용등급": "A", "특화분야": "친환경/ESG"},
            "value": 28
        },
        {
            "id": "com_lotte", "label": "롯데건설", "group": "company",
            "type": "Company", "korean": "롯데건설",
            "description": "롯데캐슬 브랜드, 롯데그룹 계열 개발 사업",
            "metrics": {"매출": "약 5조 원", "신용등급": "A-", "주력브랜드": "롯데캐슬"},
            "value": 26
        },
        {
            "id": "com_hanwha", "label": "한화건설", "group": "company",
            "type": "Company", "korean": "한화건설",
            "description": "포레나 브랜드, 국방·플랜트·주거 사업",
            "metrics": {"매출": "약 4조 원", "신용등급": "A-", "주력브랜드": "포레나"},
            "value": 24
        },

        # ─── REITs (리츠) ─────────────────────────────────────────────
        {
            "id": "reit_esr", "label": "ESR켄달스퀘어\n리츠", "group": "reit",
            "type": "REIT", "korean": "ESR켄달스퀘어리츠",
            "description": "국내 최대 물류 리츠, 수도권 물류센터 집중 투자",
            "metrics": {"시가총액": "약 1.2조 원", "배당수익률": "약 6.5%", "특화자산": "물류센터"},
            "value": 36
        },
        {
            "id": "reit_sk", "label": "SK리츠", "group": "reit",
            "type": "REIT", "korean": "SK리츠",
            "description": "SK그룹 자산 기반 오피스·리테일 리츠",
            "metrics": {"시가총액": "약 0.8조 원", "배당수익률": "약 5.5%", "특화자산": "오피스·주유소"},
            "value": 30
        },
        {
            "id": "reit_jr", "label": "JR글로벌\n리츠", "group": "reit",
            "type": "REIT", "korean": "JR글로벌리츠",
            "description": "벨기에 금융센터 등 해외 오피스 투자 특화",
            "metrics": {"시가총액": "약 0.5조 원", "배당수익률": "약 7%", "특화자산": "해외오피스"},
            "value": 26
        },
        {
            "id": "reit_nh", "label": "NH프라임\n리츠", "group": "reit",
            "type": "REIT", "korean": "NH프라임리츠",
            "description": "강남 파르나스타워 등 프라임 오피스 투자",
            "metrics": {"시가총액": "약 0.4조 원", "배당수익률": "약 5%", "특화자산": "프라임오피스"},
            "value": 24
        },
        {
            "id": "reit_mastern", "label": "마스턴프리미어\n리츠", "group": "reit",
            "type": "REIT", "korean": "마스턴프리미어리츠",
            "description": "프랑스 파리 오피스 등 유럽 부동산 투자",
            "metrics": {"시가총액": "약 0.3조 원", "배당수익률": "약 6%", "특화자산": "유럽오피스"},
            "value": 22
        },

        # ─── ASSET MANAGERS (자산운용사) ──────────────────────────────
        {
            "id": "am_igis", "label": "이지스\n자산운용", "group": "asset_manager",
            "type": "AssetManager", "korean": "이지스자산운용",
            "description": "국내 최대 부동산 자산운용사, 오피스·물류 AUM 최대",
            "metrics": {"AUM": "약 50조 원", "특화분야": "오피스·물류·리테일"},
            "value": 34
        },
        {
            "id": "am_mirae", "label": "미래에셋\n자산운용", "group": "asset_manager",
            "type": "AssetManager", "korean": "미래에셋자산운용",
            "description": "글로벌 부동산 투자, 호텔·오피스·물류 다각화",
            "metrics": {"AUM": "약 30조 원", "특화분야": "글로벌 다각화"},
            "value": 30
        },
        {
            "id": "am_kb", "label": "KB부동산\n신탁", "group": "asset_manager",
            "type": "AssetManager", "korean": "KB부동산신탁",
            "description": "주거·상업용 신탁 및 부동산 PF 전문",
            "metrics": {"AUM": "약 20조 원", "특화분야": "신탁·PF"},
            "value": 26
        },
        {
            "id": "am_koramco", "label": "코람코\n자산운용", "group": "asset_manager",
            "type": "AssetManager", "korean": "코람코자산운용",
            "description": "리테일·오피스 전문 운용, 이마트 등 대형 유통시설",
            "metrics": {"AUM": "약 10조 원", "특화분야": "리테일·오피스"},
            "value": 24
        },

        # ─── LOCATIONS (주요 지역) ────────────────────────────────────
        {
            "id": "loc_gangnam", "label": "강남구", "group": "location",
            "type": "Location", "korean": "강남구",
            "description": "국내 최고가 주거·오피스 밀집 지역, 재건축 수요 집중",
            "metrics": {"평균아파트가격": "약 25억 원", "공시지가증가율": "연 8%↑", "특성": "재건축 호재"},
            "value": 40
        },
        {
            "id": "loc_yeouido", "label": "여의도", "group": "location",
            "type": "Location", "korean": "여의도",
            "description": "금융 중심지, 프라임 오피스 집중, 재건축 사업 진행 중",
            "metrics": {"오피스공실률": "약 5%", "임대료": "3.3㎡당 15만 원", "특성": "금융중심"},
            "value": 35
        },
        {
            "id": "loc_pangyo", "label": "판교", "group": "location",
            "type": "Location", "korean": "판교",
            "description": "IT·바이오 기업 집중, 지식산업센터 수요 강세",
            "metrics": {"IT기업수": "1,300개↑", "오피스공실률": "약 3%", "특성": "테크밸리"},
            "value": 38
        },
        {
            "id": "loc_songpa", "label": "송파구", "group": "location",
            "type": "Location", "korean": "송파구",
            "description": "잠실·위례 주거 수요 강세, 복합개발 진행",
            "metrics": {"평균아파트가격": "약 18억 원", "특성": "주거수요 강세"},
            "value": 32
        },
        {
            "id": "loc_mapo", "label": "마포구", "group": "location",
            "type": "Location", "korean": "마포구",
            "description": "상암 미디어 클러스터, 합정·홍대 상권 활성화",
            "metrics": {"상권활성도": "높음", "특성": "미디어·문화"},
            "value": 28
        },
        {
            "id": "loc_incheon", "label": "인천", "group": "location",
            "type": "Location", "korean": "인천",
            "description": "인천공항 인근 물류·산업단지, 국제업무지구 개발",
            "metrics": {"물류센터면적": "수도권 최대", "특성": "물류·산업"},
            "value": 30
        },
        {
            "id": "loc_bundang", "label": "분당", "group": "location",
            "type": "Location", "korean": "분당(성남)",
            "description": "판교 인접 배후 주거지, IT 종사자 수요 견조",
            "metrics": {"평균아파트가격": "약 12억 원", "특성": "IT배후주거"},
            "value": 26
        },

        # ─── ECONOMIC INDICATORS (경제지표) ──────────────────────────
        {
            "id": "eco_base_rate", "label": "기준금리", "group": "economic",
            "type": "EconomicIndicator", "korean": "기준금리",
            "description": "한국은행 기준금리 — 부동산 시장의 핵심 변수",
            "metrics": {"현재수준": "3.5%", "방향성": "인하 기조", "영향도": "매우 높음"},
            "value": 44
        },
        {
            "id": "eco_jeonse", "label": "전세가율", "group": "economic",
            "type": "EconomicIndicator", "korean": "전세가율",
            "description": "매매가 대비 전세가 비율 — 투자 심리 선행지표",
            "metrics": {"서울평균": "약 55%", "임계치": "70% 이상 = 갭투자 과열"},
            "value": 36
        },
        {
            "id": "eco_vacancy", "label": "공실률", "group": "economic",
            "type": "EconomicIndicator", "korean": "공실률",
            "description": "상업·오피스 부동산의 비어있는 면적 비율",
            "metrics": {"서울오피스": "약 8%", "수도권물류": "약 3%"},
            "value": 32
        },
        {
            "id": "eco_rental_yield", "label": "임대수익률", "group": "economic",
            "type": "EconomicIndicator", "korean": "임대수익률",
            "description": "투자 대비 연간 임대 수입 비율 — Cap Rate",
            "metrics": {"서울오피스": "4~5%", "물류센터": "5~7%"},
            "value": 36
        },
        {
            "id": "eco_pir", "label": "PIR\n(주택구매력지수)", "group": "economic",
            "type": "EconomicIndicator", "korean": "PIR",
            "description": "소득 대비 주택가격 비율 — 구매 부담 지표",
            "metrics": {"서울": "약 20배", "전국": "약 8배", "위험수준": "15배 이상"},
            "value": 30
        },
        {
            "id": "eco_transaction", "label": "거래량", "group": "economic",
            "type": "EconomicIndicator", "korean": "거래량",
            "description": "월별 부동산 매매 거래 건수 — 시장 유동성 지표",
            "metrics": {"서울월평균": "약 3,000건", "특성": "선행지표"},
            "value": 28
        },
        {
            "id": "eco_hpi", "label": "주택가격지수", "group": "economic",
            "type": "EconomicIndicator", "korean": "주택가격지수(HPI)",
            "description": "KB·한국부동산원 산출 주택가격 변동 지수",
            "metrics": {"기준년": "2022=100", "특성": "추세 분석 핵심"},
            "value": 32
        },

        # ─── REGULATIONS (법규·정책) ──────────────────────────────────
        {
            "id": "reg_reconstruction", "label": "재건축\n초과이익환수제", "group": "regulation",
            "type": "Regulation", "korean": "재건축초과이익환수제",
            "description": "재건축으로 발생한 초과 이익의 최대 50%를 환수하는 제도",
            "metrics": {"적용대상": "초과이익 3,000만 원 이상", "영향": "재건축 사업성 직접 훼손"},
            "value": 36
        },
        {
            "id": "reg_comptax", "label": "종합부동산세", "group": "regulation",
            "type": "Regulation", "korean": "종합부동산세",
            "description": "일정 기준 이상 보유 부동산에 부과하는 보유세",
            "metrics": {"부과기준": "공시가 9억 원 초과", "영향": "다주택자 보유 부담"},
            "value": 34
        },
        {
            "id": "reg_dsr", "label": "LTV/DTI/DSR\n규제", "group": "regulation",
            "type": "Regulation", "korean": "LTV·DTI·DSR",
            "description": "대출 규제 3종 세트 — 주택담보대출 한도 및 상환 능력 규제",
            "metrics": {"DSR상한": "40~50%", "영향": "레버리지 제한"},
            "value": 38
        },
        {
            "id": "reg_3new_city", "label": "3기신도시", "group": "regulation",
            "type": "Regulation", "korean": "3기신도시",
            "description": "남양주 왕숙, 하남 교산, 인천 계양 등 수도권 대규모 주택 공급",
            "metrics": {"총공급": "약 30만 호", "입주예정": "2025~2030년"},
            "value": 30
        },
        {
            "id": "reg_rental_law", "label": "임대차3법", "group": "regulation",
            "type": "Regulation", "korean": "임대차3법",
            "description": "계약갱신청구권, 전월세상한제(5%), 전월세신고제",
            "metrics": {"상한율": "5%", "갱신청구": "1회 2년 보장"},
            "value": 28
        },
        {
            "id": "reg_transfer_tax", "label": "양도소득세·\n취득세", "group": "regulation",
            "type": "Regulation", "korean": "양도소득세·취득세",
            "description": "매도 차익에 부과하는 양도세와 취득 시 부과하는 취득세",
            "metrics": {"다주택중과": "최대 75%", "영향": "시장 거래 동결 효과"},
            "value": 32
        },

        # ─── BEHAVIORAL ECONOMICS (행동경제학) ───────────────────────
        {
            "id": "beh_fear", "label": "공포지수\n(Fear)", "group": "behavioral",
            "type": "BehavioralFactor", "korean": "공포지수",
            "description": "시장 참여자의 공포·불안 심리 — 급락 시 과도한 매도 유발",
            "metrics": {"지표": "매수우위지수 20 미만", "효과": "언더슈팅"},
            "value": 32
        },
        {
            "id": "beh_herd", "label": "군집행동\n(Herd)", "group": "behavioral",
            "type": "BehavioralFactor", "korean": "군집행동",
            "description": "타인 행동을 무비판적으로 따르는 심리 — 버블·급락 증폭",
            "metrics": {"발현시기": "상승장 말기·하락장 초기", "효과": "오버슈팅"},
            "value": 30
        },
        {
            "id": "beh_loss_aversion", "label": "손실회피\n편향", "group": "behavioral",
            "type": "BehavioralFactor", "korean": "손실회피편향",
            "description": "손실의 고통이 이익의 기쁨보다 2.5배 큼 — 매도 지연",
            "metrics": {"이론": "Kahneman & Tversky", "효과": "하락장 거래 동결"},
            "value": 28
        },
        {
            "id": "beh_anchoring", "label": "닻내림\n효과", "group": "behavioral",
            "type": "BehavioralFactor", "korean": "닻내림효과(Anchoring)",
            "description": "최초 제시 가격(직전 고점 등)을 기준점으로 인식하는 편향",
            "metrics": {"발현": "급등 후 조정 구간", "효과": "가격 발견 왜곡"},
            "value": 26
        },
        {
            "id": "beh_recency", "label": "최신성\n편향", "group": "behavioral",
            "type": "BehavioralFactor", "korean": "최신성편향(Recency Bias)",
            "description": "최근 추세가 계속될 것이라 과신하는 편향 — 고점 매수 유발",
            "metrics": {"발현": "상승장 3년 이상 지속 시", "효과": "버블 형성"},
            "value": 26
        },

        # ─── MARKET TRENDS (시장 동향) ────────────────────────────────
        {
            "id": "mkt_bull", "label": "상승장", "group": "market",
            "type": "MarketTrend", "korean": "상승장(Bull Market)",
            "description": "거래량 증가, 가격 상승 추세 지속",
            "metrics": {"신호": "전월 대비 거래량 +20%", "지속기간": "평균 3~5년"},
            "value": 32
        },
        {
            "id": "mkt_bear", "label": "하락장", "group": "market",
            "type": "MarketTrend", "korean": "하락장(Bear Market)",
            "description": "거래량 급감, 가격 하락 지속, 경매 증가",
            "metrics": {"신호": "전월 대비 거래량 -30%", "지속기간": "평균 1~3년"},
            "value": 30
        },
        {
            "id": "mkt_bubble", "label": "버블\n경보", "group": "market",
            "type": "MarketTrend", "korean": "버블 경보",
            "description": "PIR 15배 초과·전세가율 80% 초과 등 과열 신호",
            "metrics": {"기준": "PIR 15배 이상", "위험": "급격한 조정 가능성"},
            "value": 34
        },
        {
            "id": "mkt_sideways", "label": "횡보장", "group": "market",
            "type": "MarketTrend", "korean": "횡보장",
            "description": "방향성 불분명, 거래량 저조, 관망세 지속",
            "metrics": {"신호": "가격 변동폭 ±3% 이내", "지속기간": "1~2년"},
            "value": 24
        }
    ],

    "edges": [
        # ─── Company → Sector (운영 섹터) ─────────────────────────────
        {"from": "com_samsung_ct", "to": "sec_residential", "label": "주력개발", "group": "operates"},
        {"from": "com_samsung_ct", "to": "sec_commercial", "label": "개발·운영", "group": "operates"},
        {"from": "com_hyundai", "to": "sec_residential", "label": "주력개발", "group": "operates"},
        {"from": "com_hyundai", "to": "sec_office", "label": "개발", "group": "operates"},
        {"from": "com_gs", "to": "sec_residential", "label": "주력개발", "group": "operates"},
        {"from": "com_gs", "to": "sec_commercial", "label": "개발", "group": "operates"},
        {"from": "com_daewoo", "to": "sec_residential", "label": "주력개발", "group": "operates"},
        {"from": "com_posco", "to": "sec_industrial", "label": "개발", "group": "operates"},
        {"from": "com_posco", "to": "sec_logistics", "label": "개발", "group": "operates"},
        {"from": "com_posco", "to": "sec_residential", "label": "개발", "group": "operates"},
        {"from": "com_sk", "to": "sec_logistics", "label": "친환경개발", "group": "operates"},
        {"from": "com_sk", "to": "sec_industrial", "label": "개발", "group": "operates"},
        {"from": "com_lotte", "to": "sec_residential", "label": "주력개발", "group": "operates"},
        {"from": "com_lotte", "to": "sec_hospitality", "label": "운영", "group": "operates"},
        {"from": "com_hanwha", "to": "sec_residential", "label": "개발", "group": "operates"},

        # ─── Company → Location (개발 지역) ───────────────────────────
        {"from": "com_samsung_ct", "to": "loc_gangnam", "label": "래미안 재건축", "group": "develops"},
        {"from": "com_hyundai", "to": "loc_mapo", "label": "개발", "group": "develops"},
        {"from": "com_gs", "to": "loc_songpa", "label": "자이 개발", "group": "develops"},
        {"from": "com_posco", "to": "loc_incheon", "label": "산업개발", "group": "develops"},
        {"from": "com_sk", "to": "loc_pangyo", "label": "친환경개발", "group": "develops"},
        {"from": "com_daewoo", "to": "loc_bundang", "label": "푸르지오 개발", "group": "develops"},
        {"from": "com_lotte", "to": "loc_songpa", "label": "롯데캐슬", "group": "develops"},

        # ─── REIT → Sector (투자 섹터) ────────────────────────────────
        {"from": "reit_esr", "to": "sec_logistics", "label": "집중투자", "group": "invests"},
        {"from": "reit_sk", "to": "sec_office", "label": "투자", "group": "invests"},
        {"from": "reit_sk", "to": "sec_retail", "label": "투자", "group": "invests"},
        {"from": "reit_jr", "to": "sec_office", "label": "해외투자", "group": "invests"},
        {"from": "reit_nh", "to": "sec_office", "label": "프라임투자", "group": "invests"},
        {"from": "reit_mastern", "to": "sec_office", "label": "유럽투자", "group": "invests"},

        # ─── Asset Manager → Sector (운용 섹터) ───────────────────────
        {"from": "am_igis", "to": "sec_office", "label": "운용", "group": "manages"},
        {"from": "am_igis", "to": "sec_retail", "label": "운용", "group": "manages"},
        {"from": "am_igis", "to": "sec_logistics", "label": "운용", "group": "manages"},
        {"from": "am_mirae", "to": "sec_office", "label": "글로벌운용", "group": "manages"},
        {"from": "am_mirae", "to": "sec_logistics", "label": "운용", "group": "manages"},
        {"from": "am_mirae", "to": "sec_hospitality", "label": "운용", "group": "manages"},
        {"from": "am_kb", "to": "sec_residential", "label": "신탁운용", "group": "manages"},
        {"from": "am_koramco", "to": "sec_retail", "label": "유통시설운용", "group": "manages"},
        {"from": "am_koramco", "to": "sec_office", "label": "운용", "group": "manages"},

        # ─── Location → Sector (지역 특성) ────────────────────────────
        {"from": "loc_gangnam", "to": "sec_residential", "label": "프리미엄시장", "group": "characterizes"},
        {"from": "loc_gangnam", "to": "sec_office", "label": "테헤란로벨트", "group": "characterizes"},
        {"from": "loc_yeouido", "to": "sec_office", "label": "금융중심", "group": "characterizes"},
        {"from": "loc_pangyo", "to": "sec_office", "label": "테크밸리", "group": "characterizes"},
        {"from": "loc_pangyo", "to": "sec_industrial", "label": "R&D클러스터", "group": "characterizes"},
        {"from": "loc_incheon", "to": "sec_logistics", "label": "물류허브", "group": "characterizes"},
        {"from": "loc_incheon", "to": "sec_industrial", "label": "산업단지", "group": "characterizes"},

        # ─── Regulation → Sector (규제 영향) ──────────────────────────
        {"from": "reg_reconstruction", "to": "sec_residential", "label": "사업성 제한", "group": "restricts"},
        {"from": "reg_comptax", "to": "sec_residential", "label": "보유 부담↑", "group": "restricts"},
        {"from": "reg_dsr", "to": "sec_residential", "label": "대출 규제", "group": "restricts"},
        {"from": "reg_rental_law", "to": "sec_residential", "label": "임대시장 제한", "group": "restricts"},
        {"from": "reg_3new_city", "to": "sec_residential", "label": "공급 확대", "group": "enables"},
        {"from": "reg_transfer_tax", "to": "sec_residential", "label": "거래 동결", "group": "restricts"},
        {"from": "reg_transfer_tax", "to": "sec_commercial", "label": "영향", "group": "restricts"},

        # ─── Economic Indicator → Sector (경제지표 영향) ───────────────
        {"from": "eco_base_rate", "to": "sec_residential", "label": "역상관", "group": "influences"},
        {"from": "eco_base_rate", "to": "sec_commercial", "label": "역상관", "group": "influences"},
        {"from": "eco_base_rate", "to": "sec_office", "label": "역상관", "group": "influences"},
        {"from": "eco_vacancy", "to": "sec_office", "label": "수익성 결정", "group": "influences"},
        {"from": "eco_vacancy", "to": "sec_retail", "label": "수익성 결정", "group": "influences"},
        {"from": "eco_rental_yield", "to": "sec_office", "label": "투자매력 결정", "group": "influences"},
        {"from": "eco_rental_yield", "to": "sec_logistics", "label": "투자매력 결정", "group": "influences"},
        {"from": "eco_jeonse", "to": "sec_residential", "label": "갭투자 유발", "group": "influences"},
        {"from": "eco_pir", "to": "sec_residential", "label": "구매력 제한", "group": "influences"},
        {"from": "eco_transaction", "to": "sec_residential", "label": "선행지표", "group": "influences"},
        {"from": "eco_hpi", "to": "sec_residential", "label": "측정", "group": "influences"},

        # ─── Behavioral → Market (행동경제 → 시장 동향) ───────────────
        {"from": "beh_fear", "to": "mkt_bear", "label": "하락 가속", "group": "drives"},
        {"from": "beh_herd", "to": "mkt_bull", "label": "상승 증폭", "group": "drives"},
        {"from": "beh_herd", "to": "mkt_bear", "label": "하락 증폭", "group": "drives"},
        {"from": "beh_herd", "to": "mkt_bubble", "label": "버블 형성", "group": "drives"},
        {"from": "beh_recency", "to": "mkt_bull", "label": "고점 매수 유발", "group": "drives"},
        {"from": "beh_recency", "to": "mkt_bubble", "label": "과열 조장", "group": "drives"},
        {"from": "beh_loss_aversion", "to": "mkt_sideways", "label": "거래 동결", "group": "drives"},
        {"from": "beh_anchoring", "to": "mkt_sideways", "label": "가격발견 지연", "group": "drives"},

        # ─── Market → Sector (시장 동향 → 섹터) ───────────────────────
        {"from": "mkt_bull", "to": "sec_residential", "label": "가격 상승", "group": "impacts"},
        {"from": "mkt_bull", "to": "sec_commercial", "label": "수요 증가", "group": "impacts"},
        {"from": "mkt_bear", "to": "sec_residential", "label": "가격 하락", "group": "impacts"},
        {"from": "mkt_bubble", "to": "sec_residential", "label": "급락 위험", "group": "impacts"},

        # ─── Economic → Market (경제지표 → 시장) ─────────────────────
        {"from": "eco_base_rate", "to": "mkt_bear", "label": "고금리 = 하락 압력", "group": "triggers"},
        {"from": "eco_base_rate", "to": "mkt_bull", "label": "저금리 = 상승 동력", "group": "triggers"},
        {"from": "eco_transaction", "to": "mkt_bull", "label": "거래 증가 선행", "group": "triggers"},
        {"from": "eco_pir", "to": "mkt_bubble", "label": "PIR 과열 신호", "group": "triggers"},
        {"from": "eco_jeonse", "to": "mkt_bubble", "label": "전세가율 80%+ 경보", "group": "triggers"},

        # ─── Cross-company Competition (기업 간 경쟁) ─────────────────
        {"from": "com_samsung_ct", "to": "com_hyundai", "label": "경쟁", "group": "competes"},
        {"from": "com_gs", "to": "com_daewoo", "label": "경쟁", "group": "competes"},

        # ─── REIT → Location ──────────────────────────────────────────
        {"from": "reit_esr", "to": "loc_incheon", "label": "물류센터 투자", "group": "invests"},
        {"from": "reit_nh", "to": "loc_gangnam", "label": "파르나스 보유", "group": "invests"},
        {"from": "reit_sk", "to": "loc_yeouido", "label": "오피스 보유", "group": "invests"},

        # ─── Regulation → Regulation (정책 연계) ─────────────────────
        {"from": "reg_dsr", "to": "reg_comptax", "label": "보유세+대출 이중 규제", "group": "correlates"},

        # ─── Behavioral → Economic (심리 → 경제지표) ─────────────────
        {"from": "beh_herd", "to": "eco_transaction", "label": "거래량 폭증/폭락", "group": "affects"},
        {"from": "beh_fear", "to": "eco_transaction", "label": "거래 동결", "group": "affects"},
    ]
}
