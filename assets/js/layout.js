/**
 * CRCIV Layout Manager
 * Handles dynamic injection of Header, Footer, and Navigation.
 * Automatically handles path resolution for subdirectories.
 */

document.addEventListener('DOMContentLoaded', () => {
    const prefix = getPathPrefix();
    
    injectSearchCSS(prefix);
    injectHeader(prefix);
    injectFooter();
    injectSearchOverlay(prefix);
    handleActiveNav();
    initMobileMenu();
    handleScrollHeader();
    initTheme();
    applyLanguageTranslations();
});

function injectSearchCSS(prefix) {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = prefix + 'assets/css/search.css';
    document.head.appendChild(link);
}

function getPathPrefix() {
    const path = window.location.pathname;
    if (path.includes('/blog/')) return '../';
    return '';
}

function injectHeader(prefix) {
    const header = document.querySelector('header');
    if (!header) return;

    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const info = labInfo.get();
    
    let navItemsHtml = info.nav.map(link => {
        const url = (link.url === 'index.html' && prefix === '') ? 'index.html' : prefix + link.url;
        const isActive = (currentPath === link.url) ? 'active' : '';
        return `<li><a href="${url}" class="${isActive}">${link.name}</a></li>`;
    }).join('');

    header.innerHTML = `
        <div class="logo">
            <a href="${prefix}index.html">${info.abbreviation.replace(/IV$/, '')}<span>IV</span></a>
        </div>
        
        <nav id="main-nav">
            <ul>
                ${navItemsHtml}
            </ul>
        </nav>
        
        <div class="header-tools">
            <button class="tool-btn" id="search-toggle" title="Search"><i class="fas fa-search"></i></button>
            <button class="tool-btn" id="theme-toggle" title="Toggle Dark Mode"><i class="fas fa-moon"></i></button>
            <button class="tool-btn" id="lang-toggle" title="Switch Language">${labInfo.currentLang === 'ko' ? 'EN' : 'KR'}</button>
            
            <div class="mobile-toggle" id="mobile-toggle">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    // Add Tool Listeners
    document.getElementById('theme-toggle').addEventListener('click', toggleTheme);
    document.getElementById('lang-toggle').addEventListener('click', switchLanguage);
    document.getElementById('search-toggle').addEventListener('click', openSearch);
}

let searchCache = {
    blog: null,
    publications: null,
    projects: null,
    team: null
};

function loadSearchData(prefix) {
    // 1. Load Blog Data
    if (!searchCache.blog && typeof blogData !== 'undefined') {
        searchCache.blog = blogData;
    } else if (!searchCache.blog) {
        fetch(prefix + 'blog_data.json')
            .then(res => res.json())
            .then(data => { searchCache.blog = data.items || data; })
            .catch(err => console.error("Error caching blog search data:", err));
    }

    // 2. Load Publications Data
    if (!searchCache.publications && typeof publicationsData !== 'undefined') {
        searchCache.publications = publicationsData;
    }

    // 3. Load Projects Data
    if (!searchCache.projects) {
        fetch(prefix + 'projects_data.json')
            .then(res => res.json())
            .then(data => { searchCache.projects = data.items || data; })
            .catch(err => console.error("Error caching projects search data:", err));
    }

    // 4. Load Team Data
    if (!searchCache.team) {
        fetch(prefix + 'team_data.json')
            .then(res => res.json())
            .then(data => { searchCache.team = data; })
            .catch(err => console.error("Error caching team search data:", err));
    }
}

function injectSearchOverlay(prefix) {
    const overlay = document.createElement('div');
    overlay.id = 'search-overlay';
    overlay.className = 'search-overlay';
    
    const isEn = labInfo.currentLang === 'en';
    const searchPlaceholder = isEn ? 'Search posts, research, papers...' : '논문, 연구원, 과제, 포스트 검색...';
    const typePlaceholder = isEn ? 'Type to search...' : '검색어를 입력해 주세요...';
    const noResultsText = isEn ? 'No results found.' : '검색 결과가 없습니다.';
    
    overlay.innerHTML = `
        <div class="search-modal">
            <div class="search-header">
                <i class="fas fa-search"></i>
                <input type="text" id="search-input" placeholder="${searchPlaceholder}" autocomplete="off">
                <button id="search-close"><i class="fas fa-times"></i></button>
            </div>
            <div id="search-results" class="search-results">
                <div class="search-placeholder">${typePlaceholder}</div>
            </div>
        </div>
    `;
    document.body.appendChild(overlay);

    const input = document.getElementById('search-input');
    const results = document.getElementById('search-results');
    const close = document.getElementById('search-close');

    close.addEventListener('click', closeSearch);
    overlay.addEventListener('click', (e) => { if(e.target === overlay) closeSearch(); });
    
    // Proactively pre-load search datasets
    loadSearchData(prefix);
    
    input.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase().trim();
        if (!query) {
            results.innerHTML = `<div class="search-placeholder">${typePlaceholder}</div>`;
            return;
        }

        // Keep cache populated
        loadSearchData(prefix);

        const lang = labInfo.currentLang;

        // 1. Search Blog
        const blogMatches = (searchCache.blog || []).filter(item => 
            (item.title && item.title.toLowerCase().includes(query)) || 
            (item.summary && item.summary.toLowerCase().includes(query)) ||
            (item.tags && item.tags.some(t => t.toLowerCase().includes(query)))
        );

        // 2. Search Publications
        const pubMatches = (searchCache.publications || []).filter(item => 
            (item.title && item.title.toLowerCase().includes(query)) || 
            (item.authors && item.authors.toLowerCase().includes(query)) ||
            (item.venue && item.venue.toLowerCase().includes(query))
        );

        // 3. Search Projects
        const projMatches = (searchCache.projects || []).filter(item => 
            (item.title && item.title.toLowerCase().includes(query)) || 
            (item.agency && item.agency.toLowerCase().includes(query)) ||
            (item.pi && item.pi.toLowerCase().includes(query))
        );

        // 4. Search Team
        let teamMatches = [];
        if (searchCache.team) {
            const allMembers = [
                ...(searchCache.team.pi ? [searchCache.team.pi] : []),
                ...(searchCache.team.postdocs || []),
                ...(searchCache.team.phd || []),
                ...(searchCache.team.masters || []),
                ...(searchCache.team.researchers || []),
                ...(searchCache.team.undergrads || [])
            ];
            teamMatches = allMembers.filter(item => 
                (item.name && item.name.toLowerCase().includes(query)) ||
                (item.name_ko && item.name_ko.toLowerCase().includes(query)) ||
                (item.name_en && item.name_en.toLowerCase().includes(query)) ||
                (item.bio && item.bio.toLowerCase().includes(query)) ||
                (item.bio_ko && item.bio_ko.toLowerCase().includes(query)) ||
                (item.bio_en && item.bio_en.toLowerCase().includes(query))
            );
        }

        const hasResults = blogMatches.length > 0 || pubMatches.length > 0 || projMatches.length > 0 || teamMatches.length > 0;

        if (!hasResults) {
            results.innerHTML = `<div class="search-placeholder">${noResultsText}</div>`;
            return;
        }

        let html = '';

        if (blogMatches.length > 0) {
            html += `
                <div class="search-section">
                    <div class="search-section-title"><i class="fas fa-blog"></i> Blog (${blogMatches.length})</div>
                    ${blogMatches.map(item => `
                        <a href="${prefix}${item.link}" class="search-result-item">
                            <div class="res-title">${item.title}</div>
                            <div class="res-meta">${item.date} • ${item.category}</div>
                        </a>
                    `).join('')}
                </div>
            `;
        }

        if (pubMatches.length > 0) {
            html += `
                <div class="search-section">
                    <div class="search-section-title"><i class="fas fa-file-alt"></i> Publications (${pubMatches.length})</div>
                    ${pubMatches.map(item => {
                        const doi = item.doi || '#';
                        const doiLink = doi !== '#' ? (doi.startsWith('http') ? doi : 'https://doi.org/' + doi) : '#';
                        return `
                            <a href="${prefix}publications.html" class="search-result-item">
                                <div class="res-title">${item.title}</div>
                                <div class="res-meta">${item.authors || ''} • ${item.venue || ''} (${item.year || ''})</div>
                            </a>
                        `;
                    }).join('')}
                </div>
            `;
        }

        if (projMatches.length > 0) {
            html += `
                <div class="search-section">
                    <div class="search-section-title"><i class="fas fa-tasks"></i> Projects (${projMatches.length})</div>
                    ${projMatches.map(item => `
                        <a href="${prefix}projects.html" class="search-result-item">
                            <div class="res-title">${item.title}</div>
                            <div class="res-meta">PI: ${item.pi} • Agency: ${item.agency} • ${item.period}</div>
                        </a>
                    `).join('')}
                </div>
            `;
        }

        if (teamMatches.length > 0) {
            html += `
                <div class="search-section">
                    <div class="search-section-title"><i class="fas fa-user-friends"></i> Team Members (${teamMatches.length})</div>
                    ${teamMatches.map(item => {
                        const name = item[`name_${lang}`] || item.name;
                        const role = item[`title_${lang}`] || item.title || 'Member';
                        const bio = item[`bio_${lang}`] || item.bio || '';
                        return `
                            <a href="${prefix}team.html" class="search-result-item">
                                <div class="res-title">${name}</div>
                                <div class="res-meta">${role} • ${bio.length > 60 ? bio.substring(0, 60) + '...' : bio}</div>
                            </a>
                        `;
                    }).join('')}
                </div>
            `;
        }

        results.innerHTML = html;
    });
}

function openSearch() {
    const overlay = document.getElementById('search-overlay');
    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
    setTimeout(() => document.getElementById('search-input').focus(), 100);
}

function closeSearch() {
    const overlay = document.getElementById('search-overlay');
    overlay.classList.remove('active');
    document.body.style.overflow = '';
}

function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);
}

function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateThemeIcon(newTheme);
}

function updateThemeIcon(theme) {
    const icon = document.querySelector('#theme-toggle i');
    if (icon) {
        icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
    }
}

function injectFooter() {
    const footer = document.querySelector('footer');
    if (!footer) return;

    // Robust data retrieval with fallback to Korean
    let info = (labInfo && typeof labInfo.get === 'function') ? labInfo.get() : null;
    if (!info) info = (labInfo && labInfo.ko) ? labInfo.ko : {};

    footer.innerHTML = `
        <div class="footer-content">
            <div class="footer-grid">
                <div class="footer-info">
                    <p><strong>${info.name || 'CRCIV'} (${info.abbreviation || 'CRCIV'})</strong></p>
                    <p>${info.university || 'Incheon National University'}</p>
                    <p>Director: ${info.director || 'Prof. Hyung Wook Kwon'}</p>
                </div>
                <div class="footer-contact">
                    <p><i class="fas fa-map-marker-alt"></i> ${info.address || '인천광역시 연수구 하모니로 265'}</p>
                    <p><i class="fas fa-phone"></i> ${info.phone || '032-835-4428'}</p>
                    <p><i class="fas fa-envelope"></i> <a href="mailto:${info.email || 'hwkwon@inu.ac.kr'}" style="color: white;">${info.email || 'hwkwon@inu.ac.kr'}</a></p>
                </div>
            </div>
            <div class="social-links">
                <a href="${(labInfo.social && labInfo.social.github) || '#'}" target="_blank" title="GitHub"><i class="fab fa-github"></i></a>
                <a href="${(labInfo.social && labInfo.social.email) || '#'}" title="Email"><i class="fas fa-envelope"></i></a>
            </div>
            <div class="footer-bottom">
                <p>&copy; ${new Date().getFullYear()} ${info.abbreviation || 'CRCIV'}. All rights reserved.</p>
            </div>
        </div>
    `;
}

function handleActiveNav() {
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const navLinks = document.querySelectorAll('nav a');
    navLinks.forEach(link => {
        const href = link.getAttribute('href').split('/').pop();
        if (href === currentPath) {
            link.classList.add('active');
        }
    });
}

function initMobileMenu() {
    const toggle = document.getElementById('mobile-toggle');
    const nav = document.getElementById('main-nav');
    if (toggle && nav) {
        toggle.addEventListener('click', () => {
            toggle.classList.toggle('active');
            nav.classList.toggle('active');
            document.body.classList.toggle('no-scroll');
        });
    }
}

function handleScrollHeader() {
    const header = document.querySelector('header');
    if (!header) return;
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });
}

function applyLanguageTranslations() {
    // Check if labInfo is loaded
    if (typeof labInfo === 'undefined') return;
    
    const info = labInfo.get();
    if (!info || !info.translations) return;
    
    // 1. Translate elements with data-translate attribute
    document.querySelectorAll('[data-translate]').forEach(el => {
        const key = el.getAttribute('data-translate');
        if (info.translations[key]) {
            const translation = info.translations[key];
            if (translation.includes('<br>') || translation.includes('<i>') || translation.includes('<b>')) {
                el.innerHTML = translation;
            } else {
                el.textContent = translation;
            }
        }
    });

    // 2. Translate elements with data-translate-list attribute
    document.querySelectorAll('[data-translate-list]').forEach(el => {
        const key = el.getAttribute('data-translate-list');
        const listData = info[key];
        if (listData && Array.isArray(listData)) {
            el.innerHTML = listData.map(item => `<li>${item}</li>`).join('');
        }
    });

    fillStats();
}

// 논문 수·인용 수를 lab_info.js(stats)와 publications_data.js 한 곳에서 채웁니다.
function fillStats() {
    if (typeof labInfo === 'undefined') return;
    const stats = labInfo.stats || {};
    const values = { citations: stats.citations };
    if (typeof publicationsData !== 'undefined') {
        // 권형욱 교수 논문 수: 연구실(SNBL) 논문 + 저자 목록에 교수님(Kwon, H.)이 있는 연구소 논문
        const isPI = p => (p.labs || []).includes('SNBL') || /Kwon, H\.(?!-I)/.test(p.authors || '');
        values.publications = publicationsData.filter(isPI).length + '+';
    }
    document.querySelectorAll('[data-stat]').forEach(el => {
        const v = values[el.getAttribute('data-stat')];
        if (v) el.textContent = v;
    });
}

