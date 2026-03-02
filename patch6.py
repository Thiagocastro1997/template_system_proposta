import re

file_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

poc_css_old = r'        /\* ════════════════════════════════════════\n   SECTION POC\n════════════════════════════════════════ \*/\n        \.poc-grid \{.*?\n        \.delay-4 \{\n            transition-delay: \.58s;\n        \}'

new_poc_css = """        /* ════════════════════════════════════════
   SECTION POC (REDESIGN)
════════════════════════════════════════ */
        #sec-poc {
            background-size: 40px 40px;
            background-image:
                linear-gradient(to right, rgba(0, 0, 0, 0.03) 1px, transparent 1px),
                linear-gradient(to bottom, rgba(0, 0, 0, 0.03) 1px, transparent 1px);
            position: relative;
        }

        .poc-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 24px;
            margin: 60px 0;
            width: 100%;
        }
        
        .poc-card {
            padding: 40px 30px;
            background: rgba(255, 255, 255, 0.6);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.8);
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.03);
            display: flex;
            flex-direction: column;
            position: relative;
            overflow: hidden;
            transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.4s ease;
            cursor: default;
            align-items: flex-start;
            text-align: left;
        }

        .poc-card::before {
            content: "";
            position: absolute;
            inset: 0px;
            background: radial-gradient(400px circle at var(--mouse-x, 0) var(--mouse-y, 0), rgba(255, 255, 255, 0.95), transparent 60%);
            opacity: 0;
            transition: opacity 0.5s;
            pointer-events: none;
            z-index: 1;
        }

        .poc-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px rgba(74, 123, 199, 0.08);
            border-color: rgba(255, 255, 255, 1);
        }

        .poc-card:hover::before {
            opacity: 1;
        }

        .poc-card > * {
            position: relative;
            z-index: 2;
        }

        .poc-icon-wrapper {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            background: linear-gradient(135deg, #ffffff 0%, #f0f0f0 100%);
            border: 1px solid rgba(255,255,255,1);
            box-shadow: inset 0 2px 4px rgba(255,255,255,0.8), 0 4px 8px rgba(0,0,0,0.04);
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 24px;
        }

        .poc-card-icon {
            font-size: 22px;
            color: #4A7BC7;
        }

        .poc-card-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 48px;
            font-weight: 700;
            color: #1C1917;
            line-height: 1;
            margin-bottom: 8px;
            letter-spacing: -0.05em;
            background: linear-gradient(135deg, #1C1917 0%, #4A7BC7 200%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .poc-card-title {
            font-family: 'Inter', sans-serif;
            font-size: 13px;
            font-weight: 600;
            color: #2A397E;
            margin-bottom: 12px;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }

        .poc-card-desc {
            font-family: 'Inter', sans-serif;
            font-size: 13px;
            color: #78716C;
            line-height: 1.6;
            font-weight: 400;
        }

        .poc-footer-text {
            background: rgba(255,255,255,0.6);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255,255,255,0.8);
            border-radius: 12px;
            padding: 24px 32px;
            display: flex;
            align-items: flex-start;
            gap: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.03);
            margin-top: 20px;
            position: relative;
            overflow: hidden;
        }

        .poc-footer-text::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 4px;
            background: linear-gradient(to bottom, #4A7BC7, #2A397E);
        }
        
        .poc-footer-text p {
            font-size: 14px;
            color: #44403C;
            line-height: 1.7;
            margin: 0;
            font-weight: 400;
        }

        .delay-4 { transition-delay: .58s; }"""

content = re.sub(poc_css_old, new_poc_css, content, flags=re.DOTALL)

# Update HTML
poc_html_old = r'    <!-- ══════════════════════════════════════\n     SECTION 01.5 — POC\n══════════════════════════════════════ -->.*?    <!-- ══════════════════════════════════════\n     SECTION 01 — O PROBLEMA'
poc_html_new = """    <!-- ══════════════════════════════════════
     SECTION 01.5 — POC
══════════════════════════════════════ -->
    <section class="section" id="sec-poc">
        <div class="ghost-num right" style="font-size: 240px; letter-spacing: -0.04em; opacity: 0.3; top: 10%; right: -5%;">POC</div>
        <div class="section-inner" style="max-width: 1200px;">
            <div class="aos delay-1">
                <div style="display: inline-flex; items-center; gap: 8px; margin-bottom: 20px;">
                    <span style="width: 8px; height: 8px; border-radius: 50%; background: #4A7BC7; display: block; animation: pulseGold 2s infinite;"></span>
                    <span class="section-label" style="margin: 0; color: #4A7BC7;">Validação Real e Tecnológica</span>
                </div>
                <h2 class="h2" style="font-size: clamp(36px, 4.5vw, 64px);">O Que Já Fizemos.</h2>
            </div>
            
            <div class="poc-grid">
                <div class="poc-card aos delay-1">
                    <div class="poc-icon-wrapper">
                        <iconify-icon icon="solar:chat-square-bold-duotone" class="poc-card-icon"></iconify-icon>
                    </div>
                    <div class="poc-card-value">2</div>
                    <div class="poc-card-title">Grupos Analisados</div>
                    <div class="poc-card-desc">Grupos de Telegram inteiros escaneados e avaliados para decifrar dúvidas raiz de alunos.</div>
                </div>
                <div class="poc-card aos delay-2">
                    <div class="poc-icon-wrapper">
                        <iconify-icon icon="solar:headphones-round-sound-bold-duotone" class="poc-card-icon"></iconify-icon>
                    </div>
                    <div class="poc-card-value">+88</div>
                    <div class="poc-card-title">Áudios Transcritos</div>
                    <div class="poc-card-desc">Respostas contextuais do professor extraídas para capturar sotaque, tom e didática.</div>
                </div>
                <div class="poc-card aos delay-3">
                    <div class="poc-icon-wrapper">
                        <iconify-icon icon="solar:question-circle-bold-duotone" class="poc-card-icon"></iconify-icon>
                    </div>
                    <div class="poc-card-value">+12k</div>
                    <div class="poc-card-title">Perguntas Processadas</div>
                    <div class="poc-card-desc">Volume massivo de requisições verificadas organicamente no sistema legado do cliente.</div>
                </div>
                <div class="poc-card aos delay-4">
                    <div class="poc-icon-wrapper">
                        <iconify-icon icon="solar:shield-check-bold-duotone" class="poc-card-icon"></iconify-icon>
                    </div>
                    <div class="poc-card-value">1</div>
                    <div class="poc-card-title">POC Validada</div>
                    <div class="poc-card-desc">Prova de Conceito chancelada pela equipe técnica e pedagógica do Professor Granville.</div>
                </div>
            </div>

            <div class="poc-footer-text aos delay-4">
                <iconify-icon icon="solar:info-circle-bold-duotone" style="font-size: 28px; color: #4A7BC7; flex-shrink: 0;"></iconify-icon>
                <p>
                    A base de inteligência foi forjada a partir da transcrição cirúrgica de 88 áudios reais. O resultado não foi apenas um robô que responde, mas uma arquitetura que raciocina sob as diretrizes do cliente, confirmando viabilidade absoluta.
                </p>
            </div>
        </div>
    </section>
    <!-- ══════════════════════════════════════
     SECTION 01 — O PROBLEMA"""

content = re.sub(poc_html_old, poc_html_new, content, flags=re.DOTALL)

# Inject flashlight JS script
flashlight_js = """
        /* ── FLASHLIGHT POC CARDS ───────────────────── */
        document.querySelectorAll('.poc-card').forEach(card => {
            card.addEventListener('mousemove', e => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                card.style.setProperty('--mouse-x', `${x}px`);
                card.style.setProperty('--mouse-y', `${y}px`);
            });
        });
"""

content = content.replace("/* ── HORIZONTAL WHEEL ───────────────────────── */", flashlight_js + "\n        /* ── HORIZONTAL WHEEL ───────────────────────── */")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
