import re

file_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add CSS for POC section
poc_css = """
        /* ════════════════════════════════════════
   SECTION POC
════════════════════════════════════════ */
        .poc-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 20px;
            margin: 50px 0;
            width: 100%;
        }
        @media (max-width: 1024px) {
            .poc-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
        @media (max-width: 600px) {
            .poc-grid {
                grid-template-columns: 1fr;
            }
        }
        .poc-card {
            padding: 36px 24px;
            background: var(--surface);
            border: 1px solid var(--border);
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            overflow: hidden;
            border-radius: 4px;
        }
        .poc-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: radial-gradient(circle at center, rgba(74, 123, 199, 0.05) 0%, transparent 60%);
            opacity: 0;
            transition: opacity 0.5s;
        }
        .poc-card:hover {
            transform: translateY(-8px) scale(1.02);
            border-color: rgba(74, 123, 199, 0.4);
            box-shadow: 0 16px 32px rgba(0,0,0,0.04);
        }
        .poc-card:hover::before {
            opacity: 1;
        }
        .poc-card-icon {
            font-size: 32px;
            color: var(--gold);
            margin-bottom: 20px;
        }
        .poc-card-value {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 46px;
            font-weight: 700;
            color: var(--gold);
            line-height: 1;
            margin-bottom: 8px;
            letter-spacing: -0.04em;
        }
        .poc-card-title {
            font-size: 14.5px;
            font-weight: 600;
            color: var(--text-main);
            margin-bottom: 12px;
        }
        .poc-card-desc {
            font-size: 12px;
            color: var(--text-muted);
            line-height: 1.6;
        }
        .poc-footer-text {
            border-left: 2px solid var(--gold);
            padding-left: 24px;
            max-width: 800px;
            margin-top: 20px;
        }
        .delay-4 {
            transition-delay: .58s;
        }
"""
content = content.replace("/* ════════════════════════════════════════\n   SECTION 01 — O PROBLEMA", poc_css + "\n        /* ════════════════════════════════════════\n   SECTION 01 — O PROBLEMA")

# Add POC HTML section
poc_html = """
    <!-- ══════════════════════════════════════
     SECTION 01.5 — POC
══════════════════════════════════════ -->
    <section class="section" id="sec-poc">
        <div class="ghost-num right" style="font-size: 280px; letter-spacing: -0.06em; opacity: 0.5;">POC</div>
        <div class="section-inner">
            <div class="aos">
                <span class="section-label">Validação Real</span>
                <h2 class="h2">O Que Já Fizemos.</h2>
            </div>
            
            <div class="poc-grid">
                <div class="poc-card aos delay-1">
                    <iconify-icon icon="solar:chat-square-bold-duotone" class="poc-card-icon"></iconify-icon>
                    <div class="poc-card-value">2</div>
                    <div class="poc-card-title">Grupos</div>
                    <div class="poc-card-desc">Grupos de Telegram avaliados para mapeamento de dúvidas recorrentes.</div>
                </div>
                <div class="poc-card aos delay-2">
                    <iconify-icon icon="solar:headphones-round-sound-bold-duotone" class="poc-card-icon"></iconify-icon>
                    <div class="poc-card-value">+88</div>
                    <div class="poc-card-title">Áudios</div>
                    <div class="poc-card-desc">Respostas do professor baixadas, transcritas e analisadas.</div>
                </div>
                <div class="poc-card aos delay-3">
                    <iconify-icon icon="solar:question-circle-bold-duotone" class="poc-card-icon"></iconify-icon>
                    <div class="poc-card-value">+12k</div>
                    <div class="poc-card-title">Perguntas</div>
                    <div class="poc-card-desc">Verificadas no sistema existente do cliente.</div>
                </div>
                <div class="poc-card aos delay-4">
                    <iconify-icon icon="solar:check-circle-bold-duotone" class="poc-card-icon"></iconify-icon>
                    <div class="poc-card-value">1</div>
                    <div class="poc-card-title">POC Validada</div>
                    <div class="poc-card-desc">Prova de Conceito aprovada pela equipe do Professor Granville.</div>
                </div>
            </div>

            <div class="aos delay-3">
                <p class="p-lead poc-footer-text">
                    A POC utilizou como base de conhecimento a transcrição dos 88 áudios extraídos dos grupos de Telegram. O resultado foi validado e aprovado pelo cliente, confirmando a viabilidade técnica e a qualidade das respostas geradas.
                </p>
            </div>
        </div>
    </section>
"""

content = content.replace("</section>\n\n    <!-- ══════════════════════════════════════\n     SECTION 01 — O PROBLEMA", "</section>\n" + poc_html + "\n    <!-- ══════════════════════════════════════\n     SECTION 01 — O PROBLEMA")


# Update JS array for observer
content = content.replace(
"""            const sections = [
                document.getElementById('hero'),
                document.getElementById('sec01'),
                document.getElementById('sec02'),
                document.getElementById('sec05'),
            ];""",
"""            const sections = [
                document.getElementById('hero'),
                document.getElementById('sec-poc'),
                document.getElementById('sec01'),
                document.getElementById('sec02'),
                document.getElementById('sec05'),
            ];"""
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
