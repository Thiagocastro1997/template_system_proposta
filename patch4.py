import re

file_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Wrap sections into #h-wrapper
if '<main id="h-wrapper">' not in content:
    content = re.sub(
        r'(<section class="hero".*?</footer>)',
        r'<main id="h-wrapper">\n\1\n</main>',
        content,
        flags=re.DOTALL
    )

# Add horizontal CSS
css_additions = """
        /* ════════════════════════════════════════
   HORIZONTAL LAYOUT
════════════════════════════════════════ */
        html, body {
            overflow-x: auto;
            overflow-y: hidden;
            width: 100%;
            height: 100vh;
            overscroll-behavior-x: none;
            scroll-behavior: auto; /* Required for smooth wheel scroll */
        }

        #h-wrapper {
            display: flex;
            width: max-content;
            height: 100vh;
        }

        .section-inner {
            margin: auto;
            width: 100%;
        }

        .hero, .section, .footer {
            width: 100vw;
            height: 100vh;
            flex-shrink: 0;
            overflow-y: auto; /* Content that spills vertically will scroll inside the section */
            overflow-x: hidden;
            display: flex;
            align-items: center; /* Center vertically */
            padding: 40px;
            box-sizing: border-box;
        }

        .footer {
            flex-direction: column;
            justify-content: center;
            border-top: none;
            border-left: 1px solid var(--border);
        }
"""
if 'HORIZONTAL LAYOUT' not in content:
    content = content.replace("/* ════════════════════════════════════════\n   CUSTOM CURSOR", css_additions + "\n        /* ════════════════════════════════════════\n   CUSTOM CURSOR")


# Horizontal scroll JS logic
js_additions = """
        /* ── HORIZONTAL WHEEL ───────────────────────── */
        const hWrapper = document.getElementById('h-wrapper');
        let isScrolling = false;

        window.addEventListener('wheel', (e) => {
            if(Math.abs(e.deltaY) > 0) {
                // If the user's mouse is over an element that scrolls vertically,
                // let it scroll naturally. Otherwise, translate to horizontal.
                const target = e.target.closest('.hero, .section');
                
                if (target && target.scrollHeight > target.clientHeight) {
                    const isAtTop = target.scrollTop === 0 && e.deltaY < 0;
                    const isAtBottom = target.scrollTop + target.clientHeight >= target.scrollHeight && e.deltaY > 0;
                    
                    if (!isAtTop && !isAtBottom) {
                        return; // Let native vertical scroll happen
                    }
                }
                
                // Translate wheel to horizontal window scroll
                window.scrollBy({
                    left: e.deltaY,
                    behavior: 'auto'
                });
                
                e.preventDefault();
            }
        }, { passive: false });

        /* ── HORIZONTAL OBSERVER AND PARALLAX ────────────────────────── */
        window.addEventListener('scroll', () => {
            const scrollX = window.scrollX;
            const heroContent = document.querySelector('.hero-content');
            if(heroContent) {
                heroContent.style.transform = `translateX(${scrollX * 0.25}px)`; // horizontal depth
                heroContent.style.opacity = Math.max(0, 1 - (scrollX / 800));
            }
            const heroArch = document.querySelector('.hero-arch');
            if(heroArch) {
                heroArch.style.transform = `translateX(${scrollX * -0.15}px)`;
            }
            
            document.body.classList.toggle('scrolled', scrollX > 60);
            const header = document.getElementById('site-header');
            if (header) header.classList.toggle('scrolled', scrollX > 60);

            /* Progress dots based on viewport intersections horizontally */
            const sections = [
                document.getElementById('hero'),
                document.getElementById('sec01'),
                document.getElementById('sec02'),
                document.getElementById('sec05'),
            ];
            const viewportWidth = window.innerWidth;
            sections.forEach((sec, i) => {
                if (!sec) return;
                const dot = document.querySelector(`.pdot[data-s="${i}"]`);
                if (!dot) return;
                const r = sec.getBoundingClientRect();
                
                // Check if the horizontally scrolling section is around the center of the screen
                if(r.left <= viewportWidth * 0.5 && r.right > viewportWidth * 0.5) {
                    dot.classList.add('active');
                } else {
                    dot.classList.remove('active');
                }
            });
        }, { passive: true });
"""

# Completely replace all JS inside `<script>` related to scrolling, keeping cursor and glow
content = re.sub(
    r'(?<=/\* ── PARALLAX SCROLL ────────────────────────── \*/).*?(?=\s*</script>)',
    '\n' + js_additions,
    content,
    flags=re.DOTALL
)
content = re.sub(
    r'(?<=/\* ── SCROLL EVENTS ──────────────────────────── \*/).*?(?=\s*</script>)',
    '',
    content,
    flags=re.DOTALL
)


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
