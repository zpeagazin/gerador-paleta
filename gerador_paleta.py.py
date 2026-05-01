"""
Gerador de Paleta de Cores
Gera paletas harmônicas a partir de uma cor base
Autor: Bart · zpeagazin
"""

import colorsys
import json
import os
from datetime import datetime


# ══════════════════════════════════════════════
#  UTILITÁRIOS DE COR
# ══════════════════════════════════════════════

def hex_para_rgb(hex_color: str) -> tuple:
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_para_hex(r: int, g: int, b: int) -> str:
    return "#{:02X}{:02X}{:02X}".format(r, g, b)


def rgb_para_hsl(r: int, g: int, b: int) -> tuple:
    h, l, s = colorsys.rgb_to_hls(r/255, g/255, b/255)
    return round(h*360, 1), round(s*100, 1), round(l*100, 1)


def hsl_para_rgb(h: float, s: float, l: float) -> tuple:
    r, g, b = colorsys.hls_to_rgb(h/360, l/100, s/100)
    return int(r*255), int(g*255), int(b*255)


def nome_cor(h: float, s: float, l: float) -> str:
    """Retorna um nome aproximado para a cor."""
    if l < 10: return "Preto"
    if l > 90: return "Branco"
    if s < 15: return "Cinza"

    if   h < 15:  return "Vermelho"
    elif h < 40:  return "Laranja"
    elif h < 65:  return "Amarelo"
    elif h < 150: return "Verde"
    elif h < 200: return "Ciano"
    elif h < 255: return "Azul"
    elif h < 290: return "Roxo"
    elif h < 330: return "Rosa"
    else:         return "Vermelho"


def e_escuro(r: int, g: int, b: int) -> bool:
    """Verifica se a cor é escura (para decidir texto branco ou preto)."""
    luminancia = 0.299*r + 0.587*g + 0.114*b
    return luminancia < 128


# ══════════════════════════════════════════════
#  GERADORES DE HARMONIA
# ══════════════════════════════════════════════

def gerar_complementar(h, s, l):
    return [(h, s, l), ((h + 180) % 360, s, l)]


def gerar_analogica(h, s, l):
    return [(h, s, l), ((h + 30) % 360, s, l), ((h - 30) % 360, s, l),
            ((h + 60) % 360, s*0.8, l), ((h - 60) % 360, s*0.8, l)]


def gerar_triadica(h, s, l):
    return [(h, s, l), ((h + 120) % 360, s, l), ((h + 240) % 360, s, l)]


def gerar_split_complementar(h, s, l):
    return [(h, s, l), ((h + 150) % 360, s, l), ((h + 210) % 360, s, l)]


def gerar_tetrádica(h, s, l):
    return [(h, s, l), ((h + 90) % 360, s, l),
            ((h + 180) % 360, s, l), ((h + 270) % 360, s, l)]


def gerar_monocromatica(h, s, l):
    return [
        (h, s, min(l + 40, 95)),
        (h, s, min(l + 20, 85)),
        (h, s, l),
        (h, s, max(l - 20, 10)),
        (h, s, max(l - 40, 5)),
    ]


def gerar_tons(h, s, l):
    """Gera tons (tints) e sombras (shades)."""
    return [
        (h, s*0.3, 95),
        (h, s*0.5, 80),
        (h, s*0.7, 65),
        (h, s, l),
        (h, s, max(l - 15, 5)),
        (h, s*1.1, max(l - 30, 5)),
        (h, s*1.2, max(l - 45, 5)),
    ]


HARMONIAS = {
    "1": ("Complementar",       gerar_complementar),
    "2": ("Análoga",            gerar_analogica),
    "3": ("Triádica",           gerar_triadica),
    "4": ("Split-Complementar", gerar_split_complementar),
    "5": ("Tetrádica",          gerar_tetrádica),
    "6": ("Monocromática",      gerar_monocromatica),
    "7": ("Tons e Sombras",     gerar_tons),
}


# ══════════════════════════════════════════════
#  VISUALIZAÇÃO NO TERMINAL
# ══════════════════════════════════════════════

def bloco_cor(hex_color: str, label: str = "") -> str:
    """Retorna um bloco colorido ANSI para o terminal."""
    r, g, b = hex_para_rgb(hex_color)
    bg   = f"\033[48;2;{r};{g};{b}m"
    fg   = "\033[38;2;0;0;0m" if not e_escuro(r, g, b) else "\033[38;2;255;255;255m"
    reset = "\033[0m"
    texto = f"  {hex_color}  "
    if label:
        texto = f"  {label:<14}  "
    return f"{bg}{fg}{texto}{reset}"


def imprimir_paleta(nome_harmonia: str, cores: list):
    print(f"\n  ╔{'═'*52}╗")
    print(f"  ║  {'🎨 ' + nome_harmonia:<50}║")
    print(f"  ╠{'═'*52}╣")
    for i, (hex_c, h, s, l) in enumerate(cores):
        r, g, b = hex_para_rgb(hex_c)
        nome = nome_cor(h, s, l)
        bloco = bloco_cor(hex_c)
        print(f"  ║  {bloco}  {hex_c}   {nome:<12}  ║")
    print(f"  ╚{'═'*52}╝")


# ══════════════════════════════════════════════
#  EXPORTAÇÃO
# ══════════════════════════════════════════════

def exportar_json(nome_harmonia: str, cor_base: str, cores: list, caminho: str):
    dados = {
        "harmonia":   nome_harmonia,
        "cor_base":   cor_base,
        "gerado_em":  datetime.now().strftime("%d/%m/%Y %H:%M"),
        "cores": [
            {
                "hex": hex_c,
                "rgb": dict(zip(["r","g","b"], hex_para_rgb(hex_c))),
                "hsl": {"h": h, "s": s, "l": l},
                "nome": nome_cor(h, s, l),
            }
            for hex_c, h, s, l in cores
        ]
    }
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)


def exportar_css(nome_harmonia: str, cores: list, caminho: str):
    linhas = [f"/* Paleta {nome_harmonia} — gerado por zpeagazin */\n:root {{"]
    for i, (hex_c, h, s, l) in enumerate(cores):
        r, g, b = hex_para_rgb(hex_c)
        linhas.append(f"  --cor-{i+1}: {hex_c};       /* rgb({r},{g},{b}) | hsl({h},{s}%,{l}%) */")
    linhas.append("}")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))


def exportar_txt(nome_harmonia: str, cor_base: str, cores: list, caminho: str):
    linhas = [
        f"PALETA — {nome_harmonia}",
        f"Cor base: {cor_base}",
        f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        "-" * 40,
    ]
    for i, (hex_c, h, s, l) in enumerate(cores):
        r, g, b = hex_para_rgb(hex_c)
        linhas.append(f"Cor {i+1}: {hex_c} | rgb({r},{g},{b}) | hsl({h},{s}%,{l}%) | {nome_cor(h,s,l)}")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))


# ══════════════════════════════════════════════
#  INTERFACE PRINCIPAL
# ══════════════════════════════════════════════

def main():
    os.makedirs("paletas", exist_ok=True)

    print("\n╔══════════════════════════════════════════╗")
    print("║   GERADOR DE PALETAS DE CORES            ║")
    print("║   zpeagazin · Designer & Dev Python      ║")
    print("╚══════════════════════════════════════════╝")

    # Entrada da cor base
    while True:
        cor_input = input("\n  Digite a cor base em HEX (ex: #3B6EFA): ").strip()
        if not cor_input.startswith("#"):
            cor_input = "#" + cor_input
        try:
            hex_para_rgb(cor_input)
            break
        except Exception:
            print("  ❌ Cor inválida! Use o formato HEX como #3B6EFA")

    r, g, b = hex_para_rgb(cor_input)
    h, s, l = rgb_para_hsl(r, g, b)

    print(f"\n  ✅ Cor base: {cor_input} | rgb({r},{g},{b}) | hsl({h},{s}%,{l}%)")
    print(f"     Nome aproximado: {nome_cor(h, s, l)}")

    # Escolha da harmonia
    print("\n  Escolha o tipo de harmonia:")
    for key, (nome, _) in HARMONIAS.items():
        print(f"    [{key}] {nome}")
    print("    [0] Gerar todas")

    while True:
        escolha = input("\n  Sua escolha: ").strip()
        if escolha in HARMONIAS or escolha == "0":
            break
        print("  ❌ Opção inválida!")

    # Gera as paletas
    paletas_geradas = []

    if escolha == "0":
        selecionadas = list(HARMONIAS.items())
    else:
        selecionadas = [(escolha, HARMONIAS[escolha])]

    for key, (nome_harmonia, fn) in selecionadas:
        hsl_cores = fn(h, s, l)
        cores_completas = []
        for hc, sc, lc in hsl_cores:
            rc, gc, bc = hsl_para_rgb(hc, sc, lc)
            hex_c = rgb_para_hex(rc, gc, bc)
            cores_completas.append((hex_c, round(hc,1), round(sc,1), round(lc,1)))
        imprimir_paleta(nome_harmonia, cores_completas)
        paletas_geradas.append((nome_harmonia, cores_completas))

    # Exportação
    print("\n  Exportar paleta?")
    print("    [1] JSON")
    print("    [2] CSS (variáveis)")
    print("    [3] TXT")
    print("    [4] Todos os formatos")
    print("    [0] Não exportar")

    exp = input("\n  Sua escolha: ").strip()

    if exp != "0":
        timestamp = datetime.now().strftime("%Y%m%d%H%M")
        for nome_harmonia, cores in paletas_geradas:
            slug = nome_harmonia.lower().replace(" ", "_").replace("-", "_")
            base_path = f"paletas/{slug}_{timestamp}"

            if exp in ("1", "4"):
                exportar_json(nome_harmonia, cor_input, cores, base_path + ".json")
                print(f"  ✅ JSON exportado → {base_path}.json")

            if exp in ("2", "4"):
                exportar_css(nome_harmonia, cores, base_path + ".css")
                print(f"  ✅ CSS exportado  → {base_path}.css")

            if exp in ("3", "4"):
                exportar_txt(nome_harmonia, cor_input, cores, base_path + ".txt")
                print(f"  ✅ TXT exportado  → {base_path}.txt")

    print("\n  Obrigado por usar o Gerador de Paletas! 🎨\n")


if __name__ == "__main__":
    main()
