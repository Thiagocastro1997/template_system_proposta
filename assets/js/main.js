/* ── CURSOR ─────────────────────────────────── */
const halo = document.getElementById('cursor-halo');
const dot = document.getElementById('cursor-dot');
let mx = 0, my = 0, hx = 0, hy = 0;

document.addEventListener('mousemove', e => {
    mx = e.clientX; my = e.clientY;
    if (dot) { dot.style.left = mx + 'px'; dot.style.top = my + 'px'; }
});

(function animHalo() {
    hx += (mx - hx) * 0.065;
    hy += (my - hy) * 0.065;
    if (halo) { halo.style.left = hx + 'px'; halo.style.top = hy + 'px'; }
    requestAnimationFrame(animHalo);
})();

/* ── GLOW CARDS ─────────────────────────────── */
function glow(e, el) {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--cx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--cy', (e.clientY - r.top) + 'px');
}

/* ── GSAP SETUP ──────────────────────────────── */
// Register FIRST before creating Lenis
gsap.registerPlugin(ScrollTrigger);

/* ── LENIS SMOOTH SCROLL ─────────────────────── */
const lenis = new Lenis({
    orientation: 'horizontal',
    gestureOrientation: 'vertical',
    smoothWheel: true,
    wheelMultiplier: 1.2,
    lerp: 0.08,
});

lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add((time) => { lenis.raf(time * 1000); });
gsap.ticker.lagSmoothing(0);

/* ── SECTIONS & NEXT BUTTON ──────────────────── */
const sectionsList = ['hero', 'sec-poc', 'sec01', 'sec02', 'sec03', 'sec04', 'sec05'];
let currentSectionIndex = 0;
const btnNext = document.getElementById('btn-next');

// Always visible and clickable
if (btnNext) {
    btnNext.style.opacity = '1';
    btnNext.style.pointerEvents = 'auto';

    btnNext.addEventListener('click', () => {
        // Guard: prevent clicking while already animating
        if (btnNext.dataset.animating === 'true') return;

        const nextIdx = Math.min(currentSectionIndex + 1, sectionsList.length - 1);
        if (nextIdx === currentSectionIndex) return; // already on last

        const targetX = nextIdx * window.innerWidth;

        // Update index immediately so rapid clicks don't stack
        currentSectionIndex = nextIdx;
        btnNext.dataset.animating = 'true';

        lenis.stop();

        gsap.to(document.body, {
            scrollLeft: targetX,
            duration: 1.2,
            ease: 'power2.inOut',
            onUpdate: () => ScrollTrigger.update(),
            onComplete: () => {
                lenis.start();
                btnNext.dataset.animating = 'false';
                // Let onToggle handle button visibility naturally
            }
        });
    });
}

/* ── AOS REVEAL ──────────────────────────────── */
document.querySelectorAll('.aos').forEach(el => {
    ScrollTrigger.create({
        trigger: el,
        horizontal: true,
        start: "left 92%",
        onEnter: () => el.classList.add('visible')
    });
});

/* ── HERO PARALLAX ───────────────────────────── */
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

/* ── HEADER SCROLLED STATE ───────────────────── */
ScrollTrigger.create({
    trigger: ".hero",
    horizontal: true,
    start: "right 95%",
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

/* ── PROGRESS DOTS & SECTION TRACKING ───────── */
sectionsList.forEach((id, i) => {
    const sec = document.getElementById(id);
    if (!sec) return;

    ScrollTrigger.create({
        trigger: sec,
        horizontal: true,
        start: "left center",
        end: "right center",
        onToggle: self => {
            const pdot = document.querySelector(`.pdot[data-s="${i}"]`);
            if (self.isActive) {
                if (pdot) pdot.classList.add('active');
                currentSectionIndex = i;

                if (btnNext) {
                    if (i === sectionsList.length - 1) {
                        btnNext.style.opacity = '0';
                        btnNext.style.pointerEvents = 'none';
                    } else {
                        btnNext.style.opacity = '1';
                        btnNext.style.pointerEvents = 'auto';
                    }
                }
            } else {
                if (pdot) pdot.classList.remove('active');
            }
        }
    });
});

/* ── WORKFLOW GRID STAGGER ───────────────────── */
const wfGrid = document.querySelector('.workflow-grid');
if (wfGrid) {
    gsap.from(wfGrid.querySelectorAll('.workflow-item, .workflow-arrow'), {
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

/* ── TIMELINE STAGGER ────────────────────────── */
const timelineContainer = document.querySelector('.timeline-container');
if (timelineContainer) {
    gsap.from(timelineContainer.querySelectorAll('.timeline-item'), {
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