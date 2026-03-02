/* ── CURSOR ─────────────────────────────────── */
const halo = document.getElementById('cursor-halo');
const dot = document.getElementById('cursor-dot');
let mx = 0, my = 0, hx = 0, hy = 0;

document.addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    dot.style.left = mx + 'px'; dot.style.top = my + 'px';
});

(function animHalo() {
    hx += (mx - hx) * 0.065;
    hy += (my - hy) * 0.065;
    halo.style.left = hx + 'px';
    halo.style.top = hy + 'px';
    requestAnimationFrame(animHalo);
})();

/* ── GLOW CARDS ─────────────────────────────── */
function glow(e, el) {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--cx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--cy', (e.clientY - r.top) + 'px');
}

/* ── SMOOTH SCROLL (LENIS) ───────────────────────── */
const lenis = new Lenis({
    orientation: 'horizontal',
    gestureOrientation: 'vertical',
    smoothWheel: true,
    wheelMultiplier: 1.2,
    lerp: 0.08,
});

// Elements that need internal vertical scrolling
document.querySelectorAll('.hero, .section').forEach(el => {
    // Add attr if it can scroll vertically
    el.addEventListener('pointerenter', () => {
        if (el.scrollHeight > el.clientHeight) {
            el.setAttribute('data-lenis-prevent', 'true');
        } else {
            el.removeAttribute('data-lenis-prevent');
        }
    });
});

lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add((time) => { lenis.raf(time * 1000); });
gsap.ticker.lagSmoothing(0);

/* ── GSAP SETUP ─────────────────────────────── */
gsap.registerPlugin(ScrollTrigger);

// AOS (Horizontal Reveal)
document.querySelectorAll('.aos').forEach(el => {
    ScrollTrigger.create({
        trigger: el,
        horizontal: true,
        start: "left 92%",
        onEnter: () => el.classList.add('visible')
    });
});

// Hero Parallax
gsap.to('.hero-content', {
    x: () => window.innerWidth * 0.25,
    opacity: 0,
    ease: "none",
    scrollTrigger: {
        trigger: ".hero",
        horizontal: true,
        start: "left left",
        end: "right left",
        scrub: true
    }
});

gsap.to('.hero-arch', {
    x: () => window.innerWidth * -0.15,
    ease: "none",
    scrollTrigger: {
        trigger: ".hero",
        horizontal: true,
        start: "left left",
        end: "right left",
        scrub: true
    }
});

// Header Scrolled Status
ScrollTrigger.create({
    trigger: ".hero",
    horizontal: true,
    start: "right 95%", // At the end of hero
    onEnter: () => {
        document.body.classList.add('scrolled');
        const header = document.getElementById('site-header');
        if (header) header.classList.add('scrolled');
    },
    onLeaveBack: () => {
        document.body.classList.remove('scrolled');
        const header = document.getElementById('site-header');
        if (header) header.classList.remove('scrolled');
    }
});

// Progress Dots
const sectionsList = ['hero', 'sec-poc', 'sec01', 'sec02', 'sec03', 'sec04', 'sec05'];
// Global Next Button
let currentSectionIndex = 0;
const btnNext = document.getElementById('btn-next');

if (btnNext) {
    btnNext.addEventListener('click', (e) => {
        e.preventDefault();

        let activeIdx = 0;
        const vw = window.innerWidth;

        for (let i = 0; i < sectionsList.length; i++) {
            const sec = document.getElementById(sectionsList[i]);
            if (sec) {
                const rect = sec.getBoundingClientRect();
                if (rect.left <= vw * 0.5 && rect.right > vw * 0.5) {
                    activeIdx = i;
                    break;
                }
            }
        }

        if (activeIdx < sectionsList.length - 1) {
            const nextSec = document.getElementById(sectionsList[activeIdx + 1]);
            if (nextSec) {
                const targetX = nextSec.getBoundingClientRect().left + window.scrollX;
                lenis.scrollTo(targetX, { duration: 1.5, force: true });
            }
        }
    });
}

// Progress Dots & Section Tracking
sectionsList.forEach((id, i) => {
    const sec = document.getElementById(id);
    if (!sec) return;

    ScrollTrigger.create({
        trigger: sec,
        horizontal: true,
        start: "left center",
        end: "right center",
        onToggle: self => {
            const dot = document.querySelector(`.pdot[data-s="${i}"]`);
            if (self.isActive) {
                if (dot) dot.classList.add('active');
                currentSectionIndex = i;

                // Show/hide button logic
                if (btnNext) {
                    // Hide on the last section or when moving beyond intended scope
                    if (i === sectionsList.length - 1) {
                        btnNext.classList.remove('active');
                        btnNext.style.opacity = '0';
                    } else {
                        btnNext.classList.add('active');
                        btnNext.style.opacity = '1';
                    }
                }
            } else {
                if (dot) dot.classList.remove('active');
            }
        }
    });
});

// Workflow Grid Stagger
const wfGrid = document.querySelector('.workflow-grid');
if (wfGrid) {
    const wfItems = wfGrid.querySelectorAll('.workflow-item, .workflow-arrow');
    gsap.from(wfItems, {
        scrollTrigger: {
            trigger: wfGrid,
            horizontal: true,
            start: "left 85%",
        },
        y: 40,
        opacity: 0,
        filter: "blur(6px)",
        stagger: 0.15,
        duration: 0.9,
        ease: "power3.out"
    });
}

// Timeline Stagger
const timelineContainer = document.querySelector('.timeline-container');
if (timelineContainer) {
    const tlItems = timelineContainer.querySelectorAll('.timeline-item');
    gsap.from(tlItems, {
        scrollTrigger: {
            trigger: timelineContainer,
            horizontal: true,
            start: "left 85%",
        },
        x: 40,
        opacity: 0,
        stagger: 0.2,
        duration: 0.8,
        ease: "back.out(1.2)"
    });
}