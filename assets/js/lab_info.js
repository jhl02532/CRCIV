/**
 * CRCIV Global Laboratory Information
 * Centralized data source for consistent display across all pages.
 * Supports Multi-language (KR/EN)
 */
// 언어: 주소의 ?lang=en|ko 가 있으면 우선하고, 없으면 마지막으로 고른 언어를 따른다
function detectLang() {
    const m = location.search.match(/[?&]lang=(en|ko)(?:&|$)/);
    try {
        if (m) localStorage.setItem('lang', m[1]);
        return (m ? m[1] : localStorage.getItem('lang')) === 'en' ? 'en' : 'ko';
    } catch (e) {
        return m && m[1] === 'en' ? 'en' : 'ko';
    }
}

const labInfo = {
    currentLang: detectLang(),
    
    ko: {
        name: "Convergence Research Center for Insect Vector",
        abbreviation: "CRCIV",
        koreanName: "매개체감염병연구소",
        lab: { abbr: "SNBL", name: "감각인지뇌과학연구실" },
        university: "인천대학교",
        director: "권형욱 교수",
        address: "인천광역시 연수구 하모니로 265 인천대학교 41호관(바이오컴플렉스) 501호",
        phone: "032-835-4428",
        email: "hwkwon@inu.ac.kr",
        nav: [
            { name: "홈", url: "index.html" },
            { name: "연구분야", url: "research.html" },
            { name: "프로젝트", url: "projects.html" },
            { name: "논문", url: "publications.html" },
            { name: "블로그", url: "blog.html" },
            { name: "뉴스레터", url: "newsletter.html" },
            { name: "팀원", url: "team.html" },
            { name: "문의", url: "contact.html" }
        ],
        piAffiliations: [
            "국립 인천대학교 생명과학부 정교수 / CRCIV 소장",
            "(사)한국방역학회 초대 학회장 / 한국양봉학회 학회장",
            "주식회사 인센소리 (Insensory Inc.) 대표이사 (CEO)",
            "질병관리청 기후변화 매개체 감시거점센터장"
        ],
        translations: {
            exploreBtn: "연구 탐색하기",
            researchAreas: "주요 연구 분야",
            researchSub: "CRCIV의 5대 핵심 연구 분야",
            researchImpactTitle: "연구의 사회적 기여",
            researchImpactDesc: "CRCIV의 연구는 기초과학의 발전뿐만 아니라, 곤충 매개 감염병 제어, 바이오센서 개발, 식품 안전성 향상 등 실질적인 사회 문제 해결에 기여하고 있습니다. 우리의 연구 결과는 다양한 국제 학술지에 발표되고 있으며, 높은 인용도를 기록하고 있습니다.",
            leadershipTitle: "연구소 리더십",
            repPublications: "대표 연구 실적",
            viewAllPubs: "전체 논문 목록 보기",
            latestNews: "최신 뉴스 및 언론 보도",
            newsSub: "연구소 관련 최신 언론 보도 및 소식",
            moreBtn: "더 보기",
            piName: "권형욱 교수",
            piTitle: "소장 / 정교수",
            papersLabel: "논문 수",
            citationsLabel: "인용 횟수",
            affiliationsTitle: "주요 약력 및 소속",
            honorsTitle: "주요 수상 이력",
            piHonors: "2023 보건복지부 장관상 수상 (기후변화 매개체감시 유공)",
            viewCvBtn: "상세 이력 보기",
            repPapersLabel: "대표 연구 논문",
            heroBadge: "2021 교육부 지정 대학중점연구소",
            heroTitle: "Convergence Research Center<br>for Insect Vector",
            heroLab: "인천대학교 감각인지뇌과학연구실 (SNBL)",
            heroSub: "곤충 매개 감염병의 근원적 해결을 위해 곤충 감각생리, 벡터 제어, 비교 게노믹스를 <br>융합하는 차세대 연구 기관입니다.",
            totalPublications: "총 논문 수",
            totalCitations: "총 피인용 수",
            researchYears: "연구 활동 년수",
            allFields: "전체 분야",
            tasteReceptors: "미각 수용체",
            vectorControl: "매개체 제어",
            olfaction: "후각",
            genomics: "유전체·마이크로바이옴",
            biosensors: "바이오센서·AI",
            catSensory: "곤충 감각인지",
            catEcology: "꿀벌 건강·기후변화",
            catCollaborative: "기타·융합 연구",
            contactTitle: "문의하기",
            contactSub: "CRCIV에 연락해주세요. 협업 및 문의 사항을 환영합니다.",
            contactInfoTitle: "연락처 정보",
            locationTitle: "위치",
            phoneTitle: "전화",
            emailTitle: "이메일",
            affiliationTitle: "소속 기관",
            researchFocusTitle: "주요 연구 분야",
            sendMessageTitle: "메시지 보내기",
            formName: "이름",
            formEmail: "이메일",
            formSubject: "제목",
            formMessage: "메시지",
            formSubmit: "메일로 보내기",
            ourLocationTitle: "연구소 위치",
            loadError: "데이터를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요."
        }
    },
    en: {
        name: "Convergence Research Center for Insect Vector",
        abbreviation: "CRCIV",
        lab: { abbr: "SNBL", name: "Sensory Neurobiology Brain Laboratory" },
        koreanName: "CRCIV",
        university: "Incheon National University",
        director: "Prof. Hyung Wook Kwon",
        address: "Room 501, Biocomplex (Bldg 41), Incheon National University, 265 Harmony-ro, Yeonsu-gu, Incheon, Republic of Korea",
        phone: "+82-32-835-4428",
        email: "hwkwon@inu.ac.kr",
        nav: [
            { name: "Home", url: "index.html" },
            { name: "Research", url: "research.html" },
            { name: "Projects", url: "projects.html" },
            { name: "Publications", url: "publications.html" },
            { name: "Blog", url: "blog.html" },
            { name: "Newsletter", url: "newsletter.html" },
            { name: "Team", url: "team.html" },
            { name: "Contact", url: "contact.html" }
        ],
        piAffiliations: [
            "Professor, Division of Life Sciences, Incheon National University / Director of CRCIV",
            "Inaugural President, Korea Society of Quarantine / President, Apicultural Society of Korea",
            "CEO, Insensory Inc.",
            "Director, Climate Change Vector Surveillance Center, KDCA"
        ],
        translations: {
            exploreBtn: "Explore Our Research",
            researchAreas: "Research Areas",
            researchSub: "The 5 core research areas of CRCIV",
            researchImpactTitle: "Research Impact",
            researchImpactDesc: "Research at CRCIV not only advances basic science but also contributes to solving practical societal challenges such as vector-borne disease control, biosensor development, and food safety enhancement. Our publications are highly cited worldwide in prominent international journals.",
            leadershipTitle: "Leadership",
            repPublications: "Representative Publications",
            viewAllPubs: "View All Publications",
            latestNews: "Latest News",
            newsSub: "Latest press releases and news about the laboratory",
            moreBtn: "Show More",
            piName: "Prof. Hyung Wook Kwon",
            piTitle: "Director / Professor",
            papersLabel: "Papers",
            citationsLabel: "Citations",
            affiliationsTitle: "Current Affiliations",
            honorsTitle: "Key Honors",
            piHonors: "2023 Ministerial Commendation, Ministry of Health and Welfare (Climate Change Vector Surveillance Merit)",
            viewCvBtn: "View Full CV",
            repPapersLabel: "Representative Papers",
            heroBadge: "University Key Research Institute · Ministry of Education (2021)",
            heroTitle: "Convergence Research Center<br>for Insect Vector",
            heroLab: "Sensory Neurobiology Brain Laboratory (SNBL), Incheon National University",
            heroSub: "A next-generation research institution converging insect sensory physiology, disease vector control, and comparative genomics to fundamentally resolve insect-borne infectious diseases.",
            totalPublications: "Total Publications",
            totalCitations: "Total Citations",
            researchYears: "Research Years",
            allFields: "All Fields",
            tasteReceptors: "Taste Receptors",
            vectorControl: "Vector Control",
            olfaction: "Olfaction",
            genomics: "Genomics & Microbiome",
            biosensors: "Biosensors & AI",
            catSensory: "Insect Sensory",
            catEcology: "Bee Health & Climate",
            catCollaborative: "Other & Interdisciplinary",
            contactTitle: "Contact Us",
            contactSub: "Feel free to contact CRCIV. We welcome collaborations and inquiries.",
            contactInfoTitle: "Contact Information",
            locationTitle: "Location",
            phoneTitle: "Phone",
            emailTitle: "Email",
            affiliationTitle: "Affiliation",
            researchFocusTitle: "Research Focus",
            sendMessageTitle: "Send a Message",
            formName: "Name",
            formEmail: "Email",
            formSubject: "Subject",
            formMessage: "Message",
            formSubmit: "Send via Email",
            ourLocationTitle: "Our Location",
            loadError: "Failed to load data. Please try again later."
        }
    },
    
    // 홈페이지 전체에서 쓰는 수치는 여기 한 곳에서만 고칩니다.
    // 논문 수는 publications_data.js 목록에서 자동 계산되고, 인용 수는 아래 값을 씁니다.
    stats: {
        citations: "4,287+",
        citationsSource: "Google Scholar",
        updated: "2026-05"
    },

    social: {
        github: "https://github.com/jhl02532/CRCIV",
        email: "mailto:hwkwon@inu.ac.kr"
    },
    
    // Helper to get current data
    get: function() {
        return this[this.currentLang];
    },

    // 페이지별 번역을 추가합니다. 예: labInfo.addTranslations({ ko: { key: '...' }, en: { key: '...' } })
    addTranslations: function(dict) {
        ['ko', 'en'].forEach(lang => {
            if (dict && dict[lang]) Object.assign(this[lang].translations, dict[lang]);
        });
    }
};

// ---- 다국어 공용 도우미 ----
// t('key'): 현재 언어의 번역 문자열(없으면 한국어, 그다음 fallback)
function t(key, fallback) {
    const cur = labInfo[labInfo.currentLang].translations;
    if (cur[key] !== undefined) return cur[key];
    if (labInfo.ko.translations[key] !== undefined) return labInfo.ko.translations[key];
    return fallback !== undefined ? fallback : key;
}

// L(obj, 'title'): 영어 화면이면 obj.title_en, 한국어면 obj.title_ko → 없으면 obj.title
function L(obj, field) {
    if (!obj) return '';
    const lang = labInfo.currentLang;
    const v = obj[field + '_' + lang];
    if (v !== undefined && v !== null && v !== '') return v;
    const base = obj[field];
    if (base !== undefined && base !== null && base !== '') return base;
    return obj[field + '_' + (lang === 'en' ? 'ko' : 'en')] || '';
}

// 데이터 값을 HTML에 넣기 전에 반드시 거칩니다.
function escapeHtml(value) {
    return String(value === undefined || value === null ? '' : value).replace(/[&<>"']/g, c => (
        { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
    ));
}

// 논문 제목의 *학명* 표기만 기울임으로 바꿉니다(나머지는 이스케이프).
function formatItalic(value) {
    return escapeHtml(value).replace(/\*([^*]+)\*/g, '<em>$1</em>');
}

// Global language switcher function
function switchLanguage() {
    const newLang = labInfo.currentLang === 'ko' ? 'en' : 'ko';
    try { localStorage.setItem('lang', newLang); } catch (e) {}
    // 영어는 ?lang=en 을 주소에 남겨 그대로 공유할 수 있게 하고, 한국어는 기본 주소로 돌아간다
    const url = new URL(location.href);
    if (newLang === 'en') url.searchParams.set('lang', 'en');
    else url.searchParams.delete('lang');
    if (url.toString() === location.href) location.reload();
    else location.href = url.toString();
}

if (typeof module !== 'undefined') {
    module.exports = labInfo;
}
