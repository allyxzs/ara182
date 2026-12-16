# ARA 182 — Eletricidade Segura

![Demonstração do ARA 182](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 182 Eletricidade Segura">

**Entender o quadro antes de tocar em qualquer fio: potência, carga do disjuntor e prevenção.**

O ARA 182 explica, com números, o que acontece num circuito residencial: potência da carga, percentual do disjuntor, bitola e disjuntor de referência educacional, alertas (sobrecarga, ambiente úmido sem DR, chuveiro sem circuito dedicado) e um checklist de prevenção. Local e privado, em Python só com a biblioteca padrão, com interface escura premium de quadro de circuitos, disjuntores-pílula e acento amarelo elétrico neon.

> ⚠️ **Ressalva de segurança:** conteúdo educacional para entender e prevenir acidentes. Não é projeto elétrico, não substitui eletricista habilitado nem a norma ABNT NBR 5410. Nunca abra o quadro de distribuição nem trabalhe em circuito energizado: em qualquer dúvida, desligue o disjuntor geral e chame um profissional.

## O que ele faz

- **Potência e carga do disjuntor** — watts e percentual de uso, com nível de risco (baixo/médio/alto/crítico).
- **Referências educacionais** — bitola e disjuntor típicos para a corrente, sempre rotulados como referência, não projeto.
- **Alertas que importam** — sobrecarga, úmido sem DR, chuveiro, disjuntor superdimensionado para o fio.
- **Checklist de prevenção** — desligar, testar ausência de tensão, EPI, benjamim e sinais de parar.
- **Gráfico determinístico** — potência típica dos aparelhos da casa, gerado pelo próprio código.

## Demonstração (saída real, determinística e offline)

```console
$ ./bin/ara182 demo
ARA 182 · Eletricidade Segura — Chuveiro elétrico (circuito dedicado)
potência: 7040 W (220 V × 32 A)
carga do disjuntor: 80% (32 A num disjuntor de 40 A) · risco: baixo
bitola de referência educacional: 6 mm² · disjuntor de referência: 40 A
alertas:
  ! Carga com margem saudável em relação ao disjuntor informado.
  ! Chuveiro exige circuito dedicado (só ele), aterramento e DR; emenda malfeita aqui é causa clássica de incêndio.
checklist de prevenção:
  [ ] Desligue o disjuntor do circuito (e o geral, se for mexer no quadro — melhor: não mexa no quadro).
  [ ] Confirme ausência de tensão com chave teste ou multímetro antes de tocar em qualquer fio.
  [ ] Nunca trabalhe descalço, com mãos molhadas ou sobre piso úmido.
  [ ] Use ferramentas com cabo isolado e óculos de proteção.
  [ ] Não use benjamim/T em carga pesada: cada tomada tem limite, e adaptador não cria capacidade.
  [ ] Fio aquecendo, cheiro de queimado ou disjuntor desarmando são sinais de parar e chamar eletricista.
  [ ] Áreas molhadas (banheiro, cozinha, área externa) exigem proteção DR (diferencial residual).
⚠️ Conteúdo educacional para entender e prevenir acidentes. Não é projeto elétrico, não substitui eletricista habilitado nem a norma ABNT NBR 5410. Nunca abra quadro de distribuição nem trabalhe em circuito energizado: em qualquer dúvida, desligue o disjuntor geral e chame um profissional.
```

![Interface do ARA 182](assets/print.png)

![Gráfico do ARA 182](assets/grafico.svg)

## Como rodar

Pré-requisito: Python 3.12+ (só biblioteca padrão). Zero dependências — só a biblioteca padrão.

```console
./bin/ara182 demo                          # demonstração determinística
./bin/ara182 analisar exemplo/circuito.json   # comando principal no exemplo
./bin/ara182 grafico assets/grafico.svg    # regenera o gráfico (byte a byte)
./bin/ara182 serve                         # interface em http://127.0.0.1:1820
make check                                 # testes + gráfico + demo + exemplo
```

## Formato de entrada (JSON)

```json
{"circuito": "chuveiro", "tensao_v": 220, "corrente_a": 32, "disjuntor_a": 40, "ambiente": "umido", "tem_dr": true}
```

Campos: `circuito` (`iluminacao`, `tomadas`, `chuveiro`, `cozinha`), `tensao_v` (110/127/220/380), `corrente_a`, `disjuntor_a`, `ambiente` (`seco`/`umido`) e `tem_dr` (true/false). Veja `exemplo/circuito.json`.

## API local

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara182","porta":1820}` |
| `GET /api/demo` | resultado da demo em JSON |
| `POST /api/analisar` | mesmo JSON de entrada do comando `analisar` |

## Testes

```console
make test    # unittest (núcleo, gráfico e servidor)
make check   # testes + diff do gráfico + demo + exemplo
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:1820`, sem rede
externa, sem CDN, sem telemetria e sem dependências. Nada sai da sua
máquina; os dados de exemplo são fictícios e fixos.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
