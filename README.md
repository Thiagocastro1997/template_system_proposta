# template_system_proposta

> **Proposta Comercial Interativa — Mytia**  
> Template de proposta executiva para apresentação do **Mytia Agent** a clientes enterprise.

[![Deploy](https://img.shields.io/badge/deploy-vercel-black?logo=vercel)](https://template-system-proposta.vercel.app)
[![Status](https://img.shields.io/badge/status-production-brightgreen)](https://template-system-proposta.vercel.app)

---

## Visão Geral

Este repositório contém o template do sistema de proposta comercial da **Mytia** — uma landing page interativa, animada e responsiva, criada para apresentar a solução de Agente de IA para clientes do setor educacional.

O documento foi desenvolvido para substituir propostas estáticas em PDF, entregando uma experiência visual premium com navegação fluida por seções, animações GSAP e design system próprio.

---

## Demo

**URL de produção:** https://template-system-proposta.vercel.app

---

## Estrutura do Projeto

```
template_system_proposta/
├── proposta_comercial_oficial.html   # Página principal da proposta (entry point)
├── design_system.html                # Referência visual do design system
├── preservada.html                   # Versão de backup/preservada
├── indexgpt.html                     # Variante experimental
├── assets/
│   ├── css/
│   │   └── style.css                # Estilos globais e tokens de design
│   └── js/
│       └── main.js                  # Animações GSAP, scroll e interações
├── templates/                        # Templates auxiliares
├── patch.py ~ patch6.py              # Scripts de automação de patches
├── refactor.py                       # Script de refatoração automatizada
├── vercel.json                       # Configuração de deploy e routing
└── README.md
```

---

## Stack Tecnológica

| Tecnologia | Uso |
|---|---|
| HTML5 / CSS3 | Estrutura e estilização da proposta |
| JavaScript (Vanilla) | Lógica de interação e navegação |
| [GSAP 3.12](https://gsap.com/) | Animações de entrada, scroll e transições |
| [ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) | Trigger de animações por posição de scroll |
| [Lenis](https://lenis.darkroom.engineering/) | Smooth scroll nativo |
| [Iconify](https://iconify.design/) | Ícones vetoriais inline |
| [Google Fonts](https://fonts.google.com/) | Inter, Space Grotesk, JetBrains Mono |
| Python | Scripts de automação de patches e refatoração |
| Vercel | Hosting e CI/CD automático via GitHub |

---

## Seções da Proposta

A proposta é dividida em 7 seções navegáveis:

1. **Hero** — Título e chamada principal da proposta financeira Mytia
2. **POC** — Validação real: 2 grupos analisados, +88 áudios transcritos, +12k perguntas processadas
3. **Seção 01 — O Problema** — Diagnóstico do custo oculto da falta de escala
4. **Seção 02 — Arquitetura** — Motor RAG exclusivo, entrada multimodal, analytics
5. **Seção 03 — Como Funciona** — Pipeline: Ingestão → Motor IA → Agente Conversacional → Registro
6. **Seção 04 — Cronograma** — 6 semanas do setup ao go-live
7. **Seção 05 — Investimento** — Pricing: Setup Enterprise + MRR

---

## Como Rodar Localmente

```bash
# Clone o repositório
git clone https://github.com/Thiagocastro1997/template_system_proposta.git
cd template_system_proposta

# Abra diretamente no browser (não requer build)
open proposta_comercial_oficial.html

# Ou use um servidor local (recomendado para assets relativos)
npx serve .
# ou
python -m http.server 3000
```

> Acesse em `http://localhost:3000` para visualizar com todos os assets carregando corretamente.

---

## Deploy (Vercel)

O projeto faz deploy automático via Vercel a cada push na branch `main`.

- O arquivo `vercel.json` configura o routing para servir `proposta_comercial_oficial.html` na rota `/`
- Não há etapa de build — é um projeto estático servido diretamente

```json
// vercel.json
{
  "rewrites": [
    { "source": "/", "destination": "/proposta_comercial_oficial.html" }
  ]
}
```

---

## Scripts Python

Os arquivos `patch.py` a `patch6.py` e `refactor.py` são scripts de automação usados durante o desenvolvimento para aplicar patches de forma programática no HTML/CSS sem edição manual repetitiva.

Para executar:

```bash
python patch.py
# ou
python refactor.py
```

---

## Design System

O arquivo `design_system.html` documenta os tokens visuais do projeto:
- Paleta de cores (variáveis CSS)
- Tipografia (Inter, Space Grotesk, JetBrains Mono)
- Componentes: cards, botões, badges, timeline, workflow grid
- Efeitos: grain, cursor halo, glow on hover

---

## Contribuindo

1. Faça um `git pull` para ter a versão mais recente
2. Crie uma branch descritiva: `git checkout -b feat/nome-da-feature`
3. Faça suas alterações e teste localmente com `npx serve .`
4. Commit com mensagem semântica: `feat:`, `fix:`, `refactor:`, `style:`
5. Abra um Pull Request para `main`

---

## Responsável

**Thiago Castro** — [@Thiagocastro1997](https://github.com/Thiagocastro1997)  
Mytia Consultoria · 2026
