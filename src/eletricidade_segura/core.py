"""Núcleo educacional do ARA 182 — Eletricidade Segura.

Calcula potência, carga percentual do disjuntor e uma bitola de referência
a partir de tensão/corrente informadas, e monta alertas + checklist de
prevenção. NÃO é projeto elétrico nem substitui eletricista habilitado.
"""

RESSALVA = (
    "Conteúdo educacional para entender e prevenir acidentes. Não é projeto "
    "elétrico, não substitui eletricista habilitado nem a norma ABNT NBR 5410. "
    "Nunca abra quadro de distribuição nem trabalhe em circuito energizado: "
    "em qualquer dúvida, desligue o disjuntor geral e chame um profissional."
)

CIRCUITOS = {
    "iluminacao": "Iluminação",
    "tomadas": "Tomadas de uso geral",
    "chuveiro": "Chuveiro elétrico (circuito dedicado)",
    "cozinha": "Cozinha / área de serviço",
}

DISJUNTORES = [10, 16, 20, 25, 32, 40, 50, 63]

# Referência educacional simplificada corrente -> bitola mínima (mm²),
# método de referência usual em instalações residenciais. O dimensionamento
# real depende de método de instalação, temperatura, agrupamento e queda
# de tensão — por isso a ressalva acima.
BITOLAS = [(10, 1.5), (16, 2.5), (25, 4.0), (32, 6.0), (40, 10.0), (50, 16.0)]

CHECKLIST = [
    "Desligue o disjuntor do circuito (e o geral, se for mexer no quadro — melhor: não mexa no quadro).",
    "Confirme ausência de tensão com chave teste ou multímetro antes de tocar em qualquer fio.",
    "Nunca trabalhe descalço, com mãos molhadas ou sobre piso úmido.",
    "Use ferramentas com cabo isolado e óculos de proteção.",
    "Não use benjamim/T em carga pesada: cada tomada tem limite, e adaptador não cria capacidade.",
    "Fio aquecendo, cheiro de queimado ou disjuntor desarmando são sinais de parar e chamar eletricista.",
    "Áreas molhadas (banheiro, cozinha, área externa) exigem proteção DR (diferencial residual).",
]


def bitola_referencia(corrente_a):
    for limite, bitola in BITOLAS:
        if corrente_a <= limite:
            return bitola
    return None  # acima da tabela educacional: só profissional


def disjuntor_referencia(corrente_a):
    alvo = corrente_a * 1.25  # margem educacional usual de 25%
    for d in DISJUNTORES:
        if d >= alvo:
            return d
    return None


def analisar(pedido):
    circuito = pedido.get("circuito")
    if circuito not in CIRCUITOS:
        raise ValueError(f"circuito desconhecido {circuito!r} (use {', '.join(CIRCUITOS)})")
    tensao = float(pedido.get("tensao_v", 0))
    corrente = float(pedido.get("corrente_a", 0))
    disjuntor = float(pedido.get("disjuntor_a", 0))
    ambiente = pedido.get("ambiente", "seco")
    tem_dr = bool(pedido.get("tem_dr", False))
    if tensao not in (110.0, 127.0, 220.0, 380.0):
        raise ValueError("tensao_v deve ser 110, 127, 220 ou 380")
    if not (0 < corrente <= 100):
        raise ValueError("corrente_a deve ficar entre 0 e 100")
    if not (0 < disjuntor <= 100):
        raise ValueError("disjuntor_a deve ficar entre 0 e 100")
    if ambiente not in ("seco", "umido"):
        raise ValueError("ambiente deve ser 'seco' ou 'umido'")

    potencia = tensao * corrente
    carga_pct = round(corrente / disjuntor * 100)
    bitola = bitola_referencia(corrente)
    disj_ref = disjuntor_referencia(corrente)
    alertas = []

    if corrente > disjuntor:
        risco = "crítico"
        alertas.append(
            "A corrente passa do disjuntor: ele vai desarmar (é a proteção funcionando). "
            "Nunca troque por um disjuntor maior sem revisar a fiação — o fio vira o fusível.")
    elif carga_pct > 90:
        risco = "alto"
        alertas.append("Carga acima de 90% do disjuntor: sem margem para partida de motores nem variação de tensão.")
    elif carga_pct > 80:
        risco = "médio"
        alertas.append("Carga entre 80% e 90% do disjuntor: funciona, mas sem folga; evite somar outras cargas neste circuito.")
    else:
        risco = "baixo"
        alertas.append("Carga com margem saudável em relação ao disjuntor informado.")

    if ambiente == "umido" and not tem_dr:
        if risco == "baixo":
            risco = "alto"
        alertas.append(
            "Ambiente úmido sem DR: risco de choque grave. A NBR 5410 exige proteção DR "
            "em banheiros, cozinhas e áreas externas — providencie com eletricista.")
    if circuito == "chuveiro":
        alertas.append("Chuveiro exige circuito dedicado (só ele), aterramento e DR; emenda malfeita aqui é causa clássica de incêndio.")
    if bitola is None:
        alertas.append("Corrente acima da tabela educacional: dimensionamento só com profissional habilitado.")
    if disj_ref is not None and disjuntor > disj_ref * 1.6:
        alertas.append(
            "Disjuntor muito acima do necessário pode não proteger a fiação em sobrecarga: "
            "proteção se dimensiona pelo fio, não pelo aparelho.")

    return {
        "circuito": circuito,
        "nome": CIRCUITOS[circuito],
        "tensao_v": tensao,
        "corrente_a": corrente,
        "disjuntor_a": disjuntor,
        "potencia_w": round(potencia),
        "carga_disjuntor_pct": carga_pct,
        "bitola_referencia_mm2": bitola,
        "disjuntor_referencia_a": disj_ref,
        "risco": risco,
        "alertas": alertas,
        "checklist": CHECKLIST,
        "ressalva": RESSALVA,
    }


def demo():
    """Demo determinística: chuveiro 220 V, 32 A, disjuntor 40 A, com DR."""
    return analisar({
        "circuito": "chuveiro", "tensao_v": 220, "corrente_a": 32,
        "disjuntor_a": 40, "ambiente": "umido", "tem_dr": True,
    })


# Cargas típicas (W) para o gráfico determinístico.
CARGAS_TIPICAS = [
    ("lâmpada LED", 10), ("TV", 120), ("geladeira", 200),
    ("micro-ondas", 1200), ("ar-condicionado", 1500),
    ("forno elétrico", 2500), ("chuveiro", 7040),
]


def grafico_svg():
    maximo = max(w for _, w in CARGAS_TIPICAS)
    linhas = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 520" role="img" aria-label="Potência típica de aparelhos">',
        '<rect width="820" height="520" fill="#0b0f1a"/>',
        '<text x="40" y="52" font-family="sans-serif" font-size="26" font-weight="700" fill="#f8fafc">ARA 182 · potência típica por aparelho (W)</text>',
    ]
    for i, (nome, watts) in enumerate(CARGAS_TIPICAS):
        y = 88 + i * 56
        larg = max(6, int(watts / maximo * 400))
        linhas.append(f'<text x="40" y="{y + 22}" font-family="sans-serif" font-size="18" fill="#cbd5e1">{nome}</text>')
        linhas.append(f'<rect x="230" y="{y}" width="400" height="30" rx="15" fill="#1e263a"/>')
        linhas.append(f'<rect x="230" y="{y}" width="{larg}" height="30" rx="15" fill="#facc15"/>')
        linhas.append(f'<text x="648" y="{y + 23}" font-family="sans-serif" font-size="20" font-weight="700" fill="#fde047">{watts} W</text>')
    linhas.append('<text x="40" y="498" font-family="sans-serif" font-size="15" fill="#64748b">valores típicos educacionais · 127.0.0.1:1820</text>')
    linhas.append("</svg>")
    return "\n".join(linhas) + "\n"


def formatar(a):
    bitola = f"{a['bitola_referencia_mm2']:g} mm²" if a["bitola_referencia_mm2"] else "fora da tabela educacional"
    disj = f"{a['disjuntor_referencia_a']} A" if a["disjuntor_referencia_a"] else "fora da tabela educacional"
    linhas = [
        f"ARA 182 · Eletricidade Segura — {a['nome']}",
        f"potência: {a['potencia_w']} W ({a['tensao_v']:g} V × {a['corrente_a']:g} A)",
        f"carga do disjuntor: {a['carga_disjuntor_pct']}% ({a['corrente_a']:g} A num disjuntor de {a['disjuntor_a']:g} A) · risco: {a['risco']}",
        f"bitola de referência educacional: {bitola} · disjuntor de referência: {disj}",
        "alertas:",
        *[f"  ! {x}" for x in a["alertas"]],
        "checklist de prevenção:",
        *[f"  [ ] {x}" for x in a["checklist"]],
        f"⚠️ {a['ressalva']}",
    ]
    return "\n".join(linhas) + "\n"
