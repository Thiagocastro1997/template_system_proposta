import re

with open(r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace variables block
content = re.sub(
    r':root\s*\{.*?\}(?=\s*html)',
    """:root {
            --void: #EAEAE5;
            --surface: #FFFFFF;
            --panel: #F5F5F4;
            --border: #E7E5E4;
            --border-2: #D6D3D1;
            --gold: #A8842C;
            --gold-dim: rgba(168, 132, 44, 0.07);
            --gold-glow: rgba(168, 132, 44, 0.18);
            --text-main: #1C1917;
            --text-sub: #44403C;
            --text-muted: #78716C;
            --red-dim: #991B1B;
        }\n\n        """,
    content,
    flags=re.DOTALL
)

# Header
content = content.replace("background: rgba(0, 0, 0, 0.7);", "background: rgba(234, 234, 229, 0.7);")
content = content.replace("border-bottom: 1px solid rgba(255, 255, 255, 0.04);", "border-bottom: 1px solid rgba(0, 0, 0, 0.04);")
content = content.replace("background: rgba(0, 0, 0, 0.88);", "background: rgba(234, 234, 229, 0.88);")

# Header badge
content = content.replace("background: rgba(6, 6, 6, 0.5);", "background: rgba(255, 255, 255, 0.5);")

# Hero outline
content = content.replace("-webkit-text-stroke: 1px rgba(255, 255, 255, 0.04);", "-webkit-text-stroke: 1px rgba(0, 0, 0, 0.04);")

# Hero badge
content = content.replace("border: 1px solid rgba(255, 255, 255, 0.07);", "border: 1px solid rgba(0, 0, 0, 0.07);")
content = content.replace("background: rgba(255, 255, 255, 0.025);", "background: rgba(0, 0, 0, 0.025);")

# Hero sep
content = content.replace("background: linear-gradient(to bottom, transparent, rgba(255, 255, 255, 0.07), transparent);", "background: linear-gradient(to bottom, transparent, rgba(0, 0, 0, 0.07), transparent);")

# Subheadline outline mask
content = content.replace("-webkit-text-stroke: 1px rgba(240, 240, 238, 0.22);", "-webkit-text-stroke: 1px rgba(28, 25, 23, 0.22);")

# btn-primary text
content = content.replace(
    "background: var(--text-main);\n            color: #000;",
    "background: var(--text-main);\n            color: #FFF;"
)
content = content.replace(
"""        .btn-primary:hover {
            transform: scale(1.02);
            background: #fff;
            box-shadow: 0 0 30px rgba(201, 168, 76, .22), 0 6px 24px rgba(0, 0, 0, .7);
        }""",
"""        .btn-primary:hover {
            transform: scale(1.02);
            background: var(--text-sub);
            color: #fff;
            box-shadow: 0 0 30px rgba(168, 132, 44, .22), 0 6px 24px rgba(0, 0, 0, .15);
        }"""
)

# btn-authorize text
content = content.replace(
"""        .btn-authorize:hover {
            background: #fff;
            box-shadow: 0 0 24px rgba(201, 168, 76, 0.16);
        }""",
"""        .btn-authorize:hover {
            background: var(--text-sub);
            color: #fff;
            box-shadow: 0 0 24px rgba(168, 132, 44, 0.16);
        }"""
)

# Section ghost num
content = content.replace("-webkit-text-stroke: 1px rgba(255, 255, 255, 0.03);", "-webkit-text-stroke: 1px rgba(0, 0, 0, 0.03);")

# pdot
content = content.replace("background: #28282e;", "background: #D6D3D1;")

# background for Section 2
content = content.replace('style="background:rgba(5,5,5,0.6);"', 'style="background:rgba(0,0,0,0.03);"')

with open(r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('done')
