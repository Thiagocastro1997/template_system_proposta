import re

file_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace gold references with blue ones
content = content.replace('--gold: #A8842C;', '--gold: #4A7BC7;')
content = content.replace('--gold-dim: rgba(168, 132, 44, 0.07);', '--gold-dim: rgba(74, 123, 199, 0.07);')
content = content.replace('--gold-glow: rgba(168, 132, 44, 0.18);', '--gold-glow: rgba(74, 123, 199, 0.18);')

content = content.replace('168, 132, 44', '74, 123, 199')
content = content.replace('#A8842C', '#4A7BC7')
content = content.replace('#C9A84C', '#4A7BC7')

header_old = """        <div class="header-brand">
            <div class="header-brand-icon">
                <iconify-icon icon="solar:shield-keyhole-minimalistic-bold-duotone"
                    style="color:#4A7BC7;font-size:13px;"></iconify-icon>
            </div>
            <span class="header-brand-name">EXECUTIVE<em>PROPOSAL</em></span>
        </div>"""

header_new = """        <div class="header-brand">
            <div style="font-family: 'Inter', sans-serif; font-size: 20px; font-weight: 500; letter-spacing: -0.03em; display: flex; align-items: center; line-height: 1;">
                <span style="color: #2A397E;">Myt</span><span style="color: #4A7BC7;">ia</span>
            </div>
            <div style="width: 1px; height: 16px; background: var(--border); margin: 0 12px;"></div>
            <span class="header-brand-name">EXECUTIVE<em>PROPOSAL</em></span>
        </div>"""

content = content.replace(header_old, header_new)

footer_old = """    <footer class="footer">
        <iconify-icon icon="solar:shield-keyhole-minimalistic-bold-duotone"
            style="color:var(--gold);font-size:20px;"></iconify-icon>
        <p>Confidencial • Mytia Consultoria 2026</p>
    </footer>"""

footer_new = """    <footer class="footer">
        <div style="font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 500; letter-spacing: -0.03em; display: flex; justify-content: center; align-items: center; line-height: 1; margin-bottom: 12px;">
            <span style="color: #2A397E;">Myt</span><span style="color: #4A7BC7;">ia</span>
        </div>
        <p>Confidencial • Mytia Consultoria 2026</p>
    </footer>"""

content = content.replace(footer_old, footer_new)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
