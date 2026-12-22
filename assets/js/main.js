/**
 * CRCIV Main JavaScript
 * Handles dynamic content rendering and scroll animations.
 */

// main.js가 쓰는 문구(연구분야 상세, 문의 메일 제목)
if (typeof labInfo !== 'undefined' && typeof labInfo.addTranslations === 'function') {
    labInfo.addTranslations({
        ko: { researchTopicsTitle: '주요 연구 내용', mailSubjectPrefix: '[CRCIV 문의] ' },
        en: { researchTopicsTitle: 'Key Research Topics', mailSubjectPrefix: '[CRCIV Inquiry] ' }
    });
}

document.addEventListener('DOMContentLoaded', () => {
    // 1. Render Dynamic Content
    initDynamicContent();

    // 2. Intersection Observer for Fade-Up Animations
    initScrollAnimations();

    // 3. Smooth Scrolling for Anchor Links
    initSmoothScrolling();

    // 4. Contact Form Handler
    initContactForm();
});

/**
 * Initialize dynamic content based on the current page
 */
function initDynamicContent() {
    if (typeof researchData === 'undefined') return;
    // lab_info.js의 도우미(t, L, escapeHtml, formatItalic)를 씁니다. 없으면 한국어·이스케이프만 합니다.
    const esc = (typeof escapeHtml === 'function') ? escapeHtml
        : v => String(v === undefined || v === null ? '' : v).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const ital = (typeof formatItalic === 'function') ? formatItalic : esc;
    const tr = (key, fallback) => (typeof t === 'function') ? t(key, fallback) : fallback;
    const loc = (obj, field) => (typeof L === 'function') ? L(obj, field) : (obj[field + '_ko'] || obj[field] || obj[field + '_en'] || '');
    const isEn = (typeof labInfo !== 'undefined') && labInfo.currentLang === 'en';

    // Render Research Grid if on index.html
    const researchGrid = document.getElementById('research-grid');
    if (researchGrid) {
        researchGrid.innerHTML = researchData.map(area => `
                <a href="research.html#${encodeURIComponent(area.id)}" class="card-link fade-up">
                    <div class="card">
                        <i class="${esc(area.icon)}" aria-hidden="true"></i>
                        <h3>${esc(loc(area, 'title'))}</h3>
                        <p>${esc(loc(area, 'description'))}</p>
                    </div>
                </a>
            `).join('');
    }

    // Render Research Details if on research.html
    const researchDetailsContainer = document.getElementById('research-details-container');
    if (researchDetailsContainer) {
        const topicsTitle = tr('researchTopicsTitle', isEn ? 'Key Research Topics' : '주요 연구 내용');
        const papersTitle = tr('repPublications', isEn ? 'Representative Publications' : '대표 연구 실적');

        researchDetailsContainer.innerHTML = researchData.map(area => {
            const title = loc(area, 'title');
            const topics = loc(area, 'topics');
            const topicList = Array.isArray(topics) ? topics : [];
            const papers = Array.isArray(area.papers) ? area.papers : [];

            return `
                <div class="research-area fade-up" id="${esc(area.id)}" style="margin-bottom: 4rem; padding: 2rem; background: var(--white); border-radius: 20px; border: 1px solid var(--border-color);">
                    <div class="research-flex-container">

                        <div class="research-text">
                            <h2 style="margin-top: 0;"><i class="${esc(area.icon)}" aria-hidden="true"></i> ${esc(title)}</h2>
                            <p class="description" style="font-size: 1.1rem; line-height: 1.6; margin-bottom: 2rem;">${esc(loc(area, 'description'))}</p>

                            <h3 style="font-size: 1.1rem; margin-bottom: 1rem;">${esc(topicsTitle)}</h3>
                            <ul style="margin-bottom: 2rem; padding-left: 1.5rem;">
                                ${topicList.map(topic => `<li style="margin-bottom: 0.5rem;">${esc(topic)}</li>`).join('')}
                            </ul>

                            <div class="key-papers" style="background: var(--bg-gray); padding: 1.2rem; border-radius: 12px; font-size: 0.85rem;">
                                <p style="font-weight: 800; color: var(--primary-color); margin-bottom: 0.8rem;">${esc(papersTitle)}</p>
                                ${papers.map(paper => `
                                    <p style="margin-bottom: 0.4rem;">• <a href="https://doi.org/${esc(paper.doi)}" target="_blank" rel="noopener" class="paper-link" style="color: var(--accent-color); font-weight: 600;">${ital(paper.title)}</a> (${esc(paper.venue)})</p>
                                `).join('')}
                            </div>
                        </div>

                        <div class="research-visual-side">
                            <img src="${esc(area.image)}" alt="${esc(title)}" loading="lazy" style="width: 100%; height: auto; border-radius: 12px; box-shadow: var(--shadow-sm); border: 1px solid var(--border-color);">
                            <p style="font-size: 0.75rem; color: var(--text-muted); margin-top: 1rem; font-style: italic; line-height: 1.4;">${esc(loc(area, 'imageCaption'))}</p>
                        </div>

                    </div>
                </div>
            `;
        }).join('');
    }
}

/**
 * Initialize fade-up animations on scroll
 */
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, observerOptions);

    // Initial targets
    const animateElements = document.querySelectorAll('.card, .pub-item, .research-area, .member-card, .info-item, .contact-form, .stat-item, .fade-up');
    animateElements.forEach(el => observer.observe(el));
}

/**
 * Handle smooth scrolling for anchor links
 */
function initSmoothScrolling() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#' || targetId === '') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                e.preventDefault();
                const headerOffset = 100;
                const elementPosition = targetElement.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: "smooth"
                });
            }
        });
    });
}

/**
 * Handle contact form submission
 */
function initContactForm() {
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        // 정적 사이트라 서버로 전송할 수 없으므로, 작성한 내용을 담아 메일 프로그램을 엽니다.
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const to = (typeof labInfo !== 'undefined' && labInfo.get().email) || 'hwkwon@inu.ac.kr';
            const name = this.querySelector('#name').value.trim();
            const email = this.querySelector('#email').value.trim();
            const subject = this.querySelector('#subject').value.trim();
            const message = this.querySelector('#message').value.trim();
            const body = `${message}\n\n---\n${name} <${email}>`;
            const isEn = typeof labInfo !== 'undefined' && labInfo.currentLang === 'en';
            const prefix = (typeof t === 'function') ? t('mailSubjectPrefix') : (isEn ? '[CRCIV Inquiry] ' : '[CRCIV 문의] ');
            window.location.href = `mailto:${to}?subject=${encodeURIComponent(prefix + subject)}&body=${encodeURIComponent(body)}`;
        });
    }
}
