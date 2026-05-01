# 🎨 Gerador de Paletas de Cores

> Gere paletas de cores harmônicas a partir de qualquer cor HEX — e exporte em JSON, CSS ou TXT.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-22C55E?style=flat-square)
![Status](https://img.shields.io/badge/status-ativo-22C55E?style=flat-square)

---

## ✨ O que faz

Digite uma cor HEX e o script gera paletas harmônicas com 7 tipos de harmonia diferentes, mostrando cada cor com blocos coloridos direto no terminal.

```
╔════════════════════════════════════════════════════╗
║  🎨 Monocromática                                   ║
╠════════════════════════════════════════════════════╣
║  ████████████  #C5D4FE   Azul (claro)              ║
║  ████████████  #8FABFC   Azul                      ║
║  ████████████  #3B6EFA   Azul (base)               ║
║  ████████████  #1A4DD4   Azul (escuro)             ║
║  ████████████  #0A2E8A   Azul (profundo)           ║
╚════════════════════════════════════════════════════╝
```

---

## 🎯 Tipos de harmonia

| # | Harmonia | Descrição |
|---|---|---|
| 1 | **Complementar** | 2 cores opostas no círculo cromático |
| 2 | **Análoga** | 5 cores vizinhas — suave e coeso |
| 3 | **Triádica** | 3 cores equidistantes — vibrante |
| 4 | **Split-Complementar** | Variação da complementar — mais suave |
| 5 | **Tetrádica** | 4 cores — rico e complexo |
| 6 | **Monocromática** | Variações de uma só cor |
| 7 | **Tons e Sombras** | Do mais claro ao mais escuro |
| 0 | **Todas** | Gera os 7 tipos de uma vez |

---

## 🚀 Como usar

### 1. Clone o repositório
```bash
git clone https://github.com/zpeagazin/gerador-paleta.git
cd gerador-paleta
```

### 2. Rode o script
```bash
python gerador_paleta.py
```

### 3. Siga as instruções
```
Digite a cor base em HEX (ex: #3B6EFA): #E63946

✅ Cor base: #E63946 | rgb(230,57,70) | hsl(356.0,78.0%,56.9%)
   Nome aproximado: Vermelho

Escolha o tipo de harmonia:
  [1] Complementar
  [2] Análoga
  ...
  [0] Gerar todas
```

---

## 📤 Exportação

Após gerar a paleta, o script oferece exportar em 3 formatos:

**JSON**
```json
{
  "harmonia": "Complementar",
  "cor_base": "#3B6EFA",
  "cores": [
    { "hex": "#3B6EFA", "rgb": {"r":59,"g":110,"b":250}, "nome": "Azul" },
    { "hex": "#F9C73B", "rgb": {"r":249,"g":199,"b":59}, "nome": "Amarelo" }
  ]
}
```

**CSS**
```css
:root {
  --cor-1: #3B6EFA;   /* rgb(59,110,250) */
  --cor-2: #F9C73B;   /* rgb(249,199,59) */
}
```

**TXT** — resumo simples com todos os valores

---

## 📁 Estrutura do projeto

```
gerador-paleta/
├── gerador_paleta.py   # Script principal
├── paletas/            # Arquivos exportados (criado automaticamente)
└── README.md
```

---

## 🛠️ Tecnologias

| Biblioteca | Uso |
|---|---|
| `colorsys` | Conversão entre espaços de cor (RGB, HSL) |
| `json` | Exportação em JSON |
| `os` | Criação de pastas |

> Sem dependências externas — funciona com Python puro! 🐍

---

## 📌 Roadmap

- [ ] Interface web para visualizar a paleta no navegador
- [ ] Suporte a entrada RGB e HSL
- [ ] Exportar como imagem PNG
- [ ] Sugestão de paletas por nome (ex: "oceano", "floresta")

---

## 🤝 Contribuições

Pull requests são bem-vindos! Abra uma issue com sua sugestão antes de começar.

---

Feito com 🖤 por [Bart](https://github.com/zpeagazin) · Designer & Desenvolvedor Python
