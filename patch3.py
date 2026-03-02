import re

file_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace leftover gold rgba
content = content.replace('201, 168, 76', '74, 123, 199')
content = content.replace('rgba(201,168,76', 'rgba(74,123,199')
content = content.replace('#d4b84c', '#5A94F0')

# Inject btn-beam effect and smooth scale scroll effect
beam_css = """
        /* ════════════════════════════════════════
   BEAM BUTTON (HEADER CTA)
════════════════════════════════════════ */
        @keyframes spinBeam {
            to { transform: rotate(360deg); }
        }

        .header-cta-wrapper {
            position: relative;
            z-index: 10;
            overflow: hidden;
            border-radius: 100px;
            padding: 1px;
            border: none;
            background: transparent;
            cursor: none;
            display: inline-block;
        }

        .header-cta-wrapper::before {
            content: "";
            position: absolute;
            inset: -100%;
            z-index: -1;
            background: conic-gradient(from 90deg at 50% 50%, transparent 0%, #4A7BC7 50%, transparent 100%);
            animation: spinBeam 3s linear infinite;
            border-radius: inherit;
            opacity: 0.5;
            transition: opacity 0.3s, background 0.3s;
        }

        .header-cta-wrapper:hover::before {
            opacity: 1;
            background: conic-gradient(from 90deg at 50% 50%, transparent 0%, #4A7BC7 25%, #2A397E 50%, #4A7BC7 75%, transparent 100%);
            animation: spinBeam 1s linear infinite;
        }
"""

content = content.replace("""        /* ════════════════════════════════════════
   HERO
════════════════════════════════════════ */""", beam_css + """\n        /* ════════════════════════════════════════
   HERO
════════════════════════════════════════ */""")

old_btn_css_rgx = re.compile(r'\.header-cta\s*\{.*?\.header-cta:hover\s*\{.*?\}', re.DOTALL)
new_btn_css = """        .header-cta {
            background-color: var(--surface);
            color: var(--gold);
            font-family: 'JetBrains Mono', monospace;
            font-size: 8.5px;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            position: relative;
            z-index: 10;
            width: 100%;
            height: 100%;
            border-radius: 100px;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 8px 20px;
            gap: 8px;
            border: 1px solid rgba(74, 123, 199, 0.3);
            transition: color .25s, background .25s, box-shadow .25s, transform .25s;
        }

        .header-cta-wrapper:hover .header-cta {
            color: #2A397E;
            background-color: rgba(74, 123, 199, 0.05);
            box-shadow: 0 0 18px rgba(74, 123, 199, 0.15);
        }
        
        .header-cta .icon-wrapper {
            transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .header-cta-wrapper:hover .header-cta .icon-wrapper {
            transform: translateX(3px);
        }
"""
content = old_btn_css_rgx.sub(new_btn_css, content)

# HTML button change
old_btn_html = """        <button class="header-cta">
            Aceitar Proposta
            <iconify-icon icon="solar:arrow-right-linear" style="font-size:11px;"></iconify-icon>
        </button>"""

new_btn_html = """        <div class="header-cta-wrapper">
            <button class="header-cta">
                Aceitar Proposta
                <span class="icon-wrapper" style="display:flex;align-items:center;">
                    <iconify-icon icon="solar:arrow-right-linear" style="font-size:11px;"></iconify-icon>
                </span>
            </button>
        </div>"""
content = content.replace(old_btn_html, new_btn_html)

# Add cinematic scroll reveal scale
content = content.replace("""        .aos {
            opacity: 0;
            transform: translateX(-32px);
            transition: opacity .95s ease, transform .95s cubic-bezier(.16, 1, .3, 1);
        }""", """        .aos {
            opacity: 0;
            transform: translateX(-32px) scale(0.97);
            filter: blur(4px);
            transition: opacity .95s ease, transform .95s cubic-bezier(.16, 1, .3, 1), filter .95s ease;
        }""")

content = content.replace("""        .aos.visible {
            opacity: 1;
            transform: translateX(0);
        }""", """        .aos.visible {
            opacity: 1;
            transform: translateX(0) scale(1);
            filter: blur(0px);
        }""")

# Add parallax to hero elements
script_addition = """
        /* ── PARALLAX SCROLL ────────────────────────── */
        window.addEventListener('scroll', () => {
            const scrollY = window.scrollY;
            const heroContent = document.querySelector('.hero-content');
            if(heroContent) {
                heroContent.style.transform = `translateY(${scrollY * 0.25}px)`;
                heroContent.style.opacity = 1 - (scrollY / 600);
            }
            const heroArch = document.querySelector('.hero-arch');
            if(heroArch) {
                heroArch.style.transform = `translateY(${scrollY * -0.15}px)`;
            }
        });
"""

content = content.replace('/* ── SCROLL EVENTS ──────────────────────────── */', script_addition + '\n        /* ── SCROLL EVENTS ──────────────────────────── */')


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
