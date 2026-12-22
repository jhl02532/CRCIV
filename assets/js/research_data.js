/**
 * CRCIV Research Area Data
 * Configured with Korean and English properties for full localized display.
 */
const researchData = [
    {
        id: "sensory",
        title_ko: "곤충 감각인지",
        title_en: "Insect Sensory",
        icon: "fas fa-bug",
        image: "assets/img/research/sensory_fig.png",
        imageCaption_ko: "그림 1. 서양꿀벌(Apis mellifera) 더듬이 내 후각 감각 뉴런의 구조 및 기능 분석. 더듬이 형태 및 신경 활성 전위 측정.",
        imageCaption_en: "Figure 1. Structural and functional analysis of olfactory sensory neurons in Apis mellifera antennae, showing antennal morphology and neural spiking activity.",
        description_ko: "곤충의 미각 및 후각 수용체의 분자 메커니즘을 규명하고, 다양한 환경 신호(맛, 냄새, 온도 등)에 대한 감각 신경의 반응 원리와 행동적 조절을 연구합니다.",
        description_en: "Investigates the molecular mechanisms of insect taste and smell receptors, analyzing sensory neuron responses to environmental cues (tastants, odorants, temperature) and their behavioral modulation.",
        topics_ko: [
            "맛(당, 염분, 쓴맛) 및 냄새(꽃향기, 페로몬, 숙주취) 수용체 기능 규명",
            "서양꿀벌(A. mellifera)과 동양꿀벌(A. cerana)의 화학감각 시스템 비교 연구",
            "단일 감각모 기록(SSR) 등 전기생리학 기법을 통한 신경 코드 분석",
            "열 스트레스 및 생물학적 연령에 따른 감각 기능 퇴화 메커니즘",
            "질병 매개 모기(Anopheles, Aedes)의 숙주 인식 및 감각 수용 경로 규명"
        ],
        topics_en: [
            "Functional characterization of taste (sugar, salt, bitter) and odor (floral, pheromone, host-seeking) receptors",
            "Comparative studies on chemosensory systems of Western (A. mellifera) and Eastern (A. cerana) honeybees",
            "Analysis of neural coding patterns via electrophysiological recordings (SSR, EAG)",
            "Mechanisms of sensory degradation under thermal stress and biological aging",
            "Sensory pathways of host detection in vector mosquitoes (Anopheles, Aedes)"
        ],
        papers: [
            { title: "Olfactory responses in a gustatory organ of the malaria vector mosquito *Anopheles gambiae*", venue: "PNAS, 2006", doi: "10.1073/pnas.0601107103" },
            { title: "Chronic heat stress disrupts foraging motivation in honey bees", venue: "J. Insect Physiol., 2026", doi: "10.1016/j.jinsphys.2026.104945" },
            { title: "Functional characterization of sugar receptors in the western honeybee, *Apis mellifera*", venue: "J. Asia-Pac. Entomol., 2015", doi: "10.1016/j.aspen.2014.10.011" }
        ]
    },
    {
        id: "vector",
        title_ko: "질병 매개체 제어",
        title_en: "Disease Vector Control",
        icon: "fas fa-virus",
        image: "assets/img/research/vector_fig.png",
        imageCaption_ko: "그림 2. 얼룩날개모기의 후각 시스템과 숙주 탐색 경로 모식도. 감각기 수용체 분자 구조 및 뇌 사구체 정보 처리 분석.",
        imageCaption_en: "Figure 2. Anopheles mosquito olfactory system and host-seeking behavior pathway, detailing molecular reception and glomerular processing in the brain.",
        description_ko: "모기, 바퀴벌레 등 질병 매개 절지동물의 흡혈 및 숙주 탐색 행동 메커니즘을 분자 및 생리 수준에서 규명하여 차세대 감염병 제어 기술을 설계합니다.",
        description_en: "Identifies blood-feeding and host-seeking behavioral mechanisms of disease vectors (mosquitoes, cockroaches) at molecular and physiological levels to design next-generation vector control strategies.",
        topics_ko: [
            "말라리아 매개 모기(Anopheles sinensis)의 숙주 유인 물질 반응 기전",
            "전자현미경(SEM/TEM)을 활용한 매개 곤충 미세 구기 구조 분석",
            "천연 에센셜 오일 및 기피제의 신경수용체 저해 메커니즘 분석",
            "곤충 행동 유인/기피 물질 기반 스마트 트랩 및 방제 디바이스 설계",
            "기후변화에 따른 매개체 분포 변화 추적 및 방역 역학 조사 협력"
        ],
        topics_en: [
            "Response mechanisms to host attractants in malaria vector mosquitoes (Anopheles sinensis)",
            "Morphology of insect sensory mouthparts using electron microscopy (SEM/TEM)",
            "Inhibitory mechanisms of natural essential oils and repellents on sensory receptors",
            "Smart trap and control device development based on insect attractants/repellents",
            "Vector distribution tracking under climate change and collaboration on epidemiological surveillance"
        ],
        papers: [
            { title: "A single mutation in the mosquito (*Aedes aegypti*) olfactory receptor 8 causes loss of function to 1-octen-3-ol", venue: "IBMB, 2024", doi: "10.1016/j.ibmb.2023.104069" },
            { title: "A novel olfactory pathway is essential for fast and efficient blood-feeding in mosquitoes", venue: "Scientific Reports, 2015", doi: "10.1038/srep13444" }
        ]
    },
    {
        id: "genomics",
        title_ko: "비교 유전체학",
        title_en: "Comparative Genomics",
        icon: "fas fa-dna",
        image: "assets/img/research/genomics_fig.png",
        imageCaption_ko: "그림 3. 동양꿀벌(Apis cerana)의 염색체 지도. 유전자 밀도, 염색체 재배열 및 전이인자 분포 비교.",
        imageCaption_en: "Figure 3. Comparative genome map of Apis cerana, displaying chromosome levels, gene density, and transposable element distribution.",
        description_ko: "차세대 유전체 해독 기술(NGS, Long-read sequencing)을 이용해 꿀벌 및 모기 종의 염색체 수준 유전체 지도를 해독하고, 종의 고유 생태적 진화 과정을 분석합니다.",
        description_en: "Constructs chromosome-level genome assemblies of honeybees and mosquitoes utilizing high-throughput sequencing technologies, decoding species-specific evolutionary traits and adaptation pathways.",
        topics_ko: [
            "재래꿀벌(Apis cerana koreana) 염색체 수준 고정밀 유전체 지도 조립",
            "긴비암호화RNA(lincRNA) 분석을 통한 꿀벌 바이러스성 질병 저항성 유전 마커 동정",
            "양봉 및 토종벌의 화학감각 수용체(GR, OR, IR) 패밀리 비교 유전체 분석",
            "미토콘드리아 DNA 변이를 활용한 한국 토종꿀벌 고유 혈통 계통지리학 분석",
            "집단 유전학 파이프라인 구축 및 기후변화 스트레스 적응 유전자 추적"
        ],
        topics_en: [
            "High-precision chromosome-level genome assembly of the Asian honey bee (Apis cerana koreana)",
            "Identification of genetic markers for viral disease resistance in bees via lincRNA profiling",
            "Comparative genomic analysis of chemosensory receptor families (GRs, ORs, IRs) between bee species",
            "Phylogeographic tracking of native Korean honeybees utilizing mitochondrial DNA markers",
            "Population genomic pipelines and tracking adaptive genes related to climate change stress"
        ],
        papers: [
            { title: "Chromosome level de novo hybrid assembly of Asian honeybee, *Apis cerana Koreana*", venue: "Scientific Reports, 2025", doi: "10.1038/s41598-025-12338-3" },
            { title: "Uncovering the novel characteristics of Asian honey bee by whole genome sequencing", venue: "BMC Genomics, 2015", doi: "10.1186/1471-2164-16-1" }
        ]
    },
    {
        id: "biosensors",
        title_ko: "바이오센서 & AI 융합",
        title_en: "Biosensors & AI",
        icon: "fas fa-microchip",
        image: "assets/img/research/ai_fig.png",
        imageCaption_ko: "그림 4. 곤충 감각 수용체를 모방한 바이오전자혀 센서 및 인공지능 딥러닝 기반 실시간 모기 종 식별 시스템.",
        imageCaption_en: "Figure 4. Bioelectronic tongue sensor using insect taste receptors for real-time mosquito species classification via AI deep learning.",
        description_ko: "곤충의 초고감도 감각계를 모방한 나노바이오 전자소자(바이오전자혀 및 전자코)를 개발하고, AI 알고리즘을 결합하여 질병 및 유독 물질을 실시간 진단합니다.",
        description_en: "Develops nanobioelectronic devices (bioelectronic tongues and noses) mimicking the highly sensitive insect sensory apparatus, integrated with AI algorithms for real-time disease and toxic compound detection.",
        topics_ko: [
            "단일 탄소 원자 해상도(Single-Carbon Resolution)의 단층 그래핀 기반 센서 플랫폼",
            "꿀벌 미각/후각 수용체 이식을 통한 우마미(MSG) 및 천연/인공 감미료 초고감도 판별",
            "석고병(Chalkbrood) 감염 유충의 휘발성 질병 마커(VDM) 감지용 바이오전자코 개발",
            "신경 전기생리학적 신호 해독을 위한 머신러닝/딥러닝 분류 알고리즘 결합",
            "식품 안전 자동화 검사 및 환경 위해 물질 현장 휴대용 진단 모듈 설계"
        ],
        topics_en: [
            "Single-carbon atomic resolution graphene-based transistor (FET) sensor platforms",
            "Highly sensitive sweeteners and umami discrimination by transplanting bee gustatory/olfactory receptors",
            "Bioelectronic nose development for direct chalkbrood disease diagnosis by smelling infected larvae",
            "Integration of machine/deep learning classification algorithms to analyze neural signal patterns",
            "Portable diagnostics modules for automated food safety inspections and hazardous chemical sensing"
        ],
        papers: [
            { title: "Direct Diagnosis of Chalkbrood Disease by Smelling Infected Honey Bee Larvae via Bioelectronic Noses with a Single-Carbon-Atomic Resolution", venue: "ACS Appl. Mater. Interfaces, 2026", doi: "10.1021/acsami.5c26088" },
            { title: "Bioelectronic tongues mimicking insect taste systems for real-time discrimination between sweeteners", venue: "ACS Sensors, 2022", doi: "10.1021/acssensors.2c01254" },
            { title: "Discrimination of umami tastants using floating electrode-based bioelectronic tongue mimicking insect taste systems", venue: "ACS Nano, 2015", doi: "10.1021/acsnano.5b03031" }
        ]
    },
    {
        id: "ecology",
        title_ko: "기후변화 생태학 & 노화",
        title_en: "Climate Change Ecology & Aging",
        icon: "fas fa-thermometer-half",
        image: "assets/img/research/ecology_fig.png",
        imageCaption_ko: "그림 5. 기후변화 고온 스트레스 하 양봉 개체군의 채집 행동 변화도 및 디지털 노화 예측 수치 모형.",
        imageCaption_en: "Figure 5. Infographic of climate change ecology showing honeybees under thermal stress, digital temperature changes, and biological longevity charts.",
        description_ko: "기후 변화에 따른 고온 스트레스가 사회성 화분매개곤충의 신경생리와 채집 동기, 그리고 노화 과정에 미치는 복합 영향을 생태생리학 수준에서 진단합니다.",
        description_en: "Diagnoses the complex ecological effects of thermal stress caused by climate change on social pollinator physiology, foraging motivation, and aging processes at an ecophysiological level.",
        topics_ko: [
            "만성 열 스트레스(Chronic Heat Stress)가 일벌의 꿀 채집 동기 및 비행 능력을 약화시키는 기전",
            "기후 인자(온도, 습도) 변화에 따른 봉군 붕괴 신호 탐색 및 조기 감시 시스템 구축",
            "열 충격 단백질(HSPs) 발현 분석을 통한 기종별 기후 적응 회복력(Resilience) 평가",
            "초파리(Drosophila) 및 꿀벌을 활용한 생물학적 노화 가속 메커니즘 분석",
            "식물 개화 시기와 화분 매개 활동의 계절적 디커플링(Decoupling) 현상 실태 조사"
        ],
        topics_en: [
            "Weakening mechanisms of honeybee foraging motivation and flight agility under chronic heat stress",
            "Colony collapse early-warning systems based on climate factor variations (temperature, humidity)",
            "Assessment of climate adaptation resilience in insects through Heat Shock Protein (HSP) profiling",
            "Biological aging acceleration mechanisms using Drosophila and honeybee disease models",
            "Field survey on seasonal decoupling between plant flowering phenology and pollinator activity"
        ],
        papers: [
            { title: "Chronic heat stress disrupts foraging motivation in honey bees", venue: "J. Insect Physiol., 2026", doi: "10.1016/j.jinsphys.2026.104945" },
            { title: "Volatile disease markers of American foulbrood-infected larvae in *Apis mellifera*", venue: "J. Insect Physiol., 2020", doi: "10.1016/j.jinsphys.2020.104040" }
        ]
    }
];

if (typeof module !== 'undefined') {
    module.exports = researchData;
}
