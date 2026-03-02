import os
import re

html_path = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\id.html'
css_dir = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\assets\css'
js_dir = r'c:\Users\DELL\Desktop\Meus projetos\proposta_mytia\assets\js'

os.makedirs(css_dir, exist_ok=True)
os.makedirs(js_dir, exist_ok=True)

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract styles
css_match = re.search(r'<style>(.*?)</style>', content, flags=re.DOTALL)
if css_match:
    css_content = css_match.group(1).strip()
    with open(os.path.join(css_dir, 'style.css'), 'w', encoding='utf-8') as f:
        f.write(css_content)
    # Replace style block with link
    content = re.sub(r'<style>.*?</style>', '<link rel="stylesheet" href="assets/css/style.css">', content, flags=re.DOTALL)

# Extract scripts (only the one at the bottom, before body closure)
script_match = re.search(r'<script>(.*?)</script>', content, flags=re.DOTALL)
if script_match:
    js_content = script_match.group(1).strip()
    with open(os.path.join(js_dir, 'main.js'), 'w', encoding='utf-8') as f:
        f.write(js_content)
    # Replace script block with external links
    new_scripts = """    <!-- GSAP & ScrollTrigger -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
    <!-- Lenis for smooth scroll -->
    <script src="https://unpkg.com/lenis@1.1.20/dist/lenis.min.js"></script>
    <!-- Main Script -->
    <script defer src="assets/js/main.js"></script>"""
    
    content = re.sub(r'<script>.*?</script>', new_scripts, content, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Modularization complete!")
