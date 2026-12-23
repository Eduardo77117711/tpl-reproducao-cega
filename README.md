# TPL · Reprodução cega / Blind reproduction

**Carlos Eduardo Acevedo Rodriguez** (fundador) · **Andressa da Silva Fonseca** (parceira de pesquisa, 50-50)

> O que permanece quando tudo muda. *(What remains when everything changes.)*

![Reprodução cega](assets/reproducao_cega.png)

**Teste aberto.** Escreva o seu próprio código do zero, sem olhar o nosso, calcule as 23 quantidades abaixo e confira com os compromissos publicados. Se a sua saída bater, você é um executor independente. Se divergir, ou o seu código ou o nosso está errado, e a gente descobre qual.

**Open test.** Write your own code from scratch, without looking at ours, compute the 23 quantities below and check them against the published commitments. If your output matches, you are an independent executor. If it diverges, either your code or ours is wrong, and we find out which.

Tudo aqui é matemática pública e conhecida. Medir não é provar: bater os números mostra reprodução, não demonstra teoremas.

## Como participar / How to take part
1. Escreva seu código (qualquer linguagem, qualquer modelo, qualquer pessoa).
2. Gere um JSON: `{"modelo": "seu nome ou modelo", "chaves": { ... }}` com as chaves abaixo.
3. Rode `python conferir.py sua_resposta.json` — compara cada valor com `compromissos.json` (sha256 com sal) sem mostrar o valor de referência.
4. Abra uma *issue* com o JSON e a saída do conferir. Divergências são bem-vindas.

Formato: inteiros e listas exatos; reais como **texto** com as casas pedidas (ex.: `"121.5684"`).

## As 23 chaves / The 23 keys
| chave | o que calcular |
|---|---|
| `pi_100000` | quantidade de primos ≤ 100000 |
| `particoes_100` | número de partições de 100 |
| `particoes_200` | número de partições de 200 |
| `nao_soma_3_quadrados_ate_2000` | quantos n em 1..2000 não são soma de 3 quadrados (0² permitido) |
| `perfeitos_ate_10000` | lista dos números perfeitos ≤ 10000 |
| `ternos_pitagoricos_primitivos_hipotenusa_ate_1000` | quantidade de ternos primitivos com hipotenusa ≤ 1000 |
| `gf256_ordem_de_3` | ordem multiplicativa de 3 em GF(2⁸), polinômio x⁸+x⁴+x³+x+1 |
| `petersen_ciclos_hamiltonianos` | ciclos hamiltonianos (não orientados) do grafo de Petersen |
| `hamming_7_4_distancia_minima` | distância mínima do código de Hamming [7,4] |
| `cayley_arvores_K9` | árvores geradoras de K₉ (teorema da matriz de Kirchhoff) |
| `colares_7_contas_3_cores` | colares distintos por rotação, 7 contas, 3 cores |
| `pascal_impares_primeiras_128_linhas` | ímpares nas linhas 0..127 do triângulo de Pascal |
| `involucoes_S8` | involuções em S₈, incluindo a identidade |
| `mandelbrot_centros_periodo_1_a_7` | lista: centros hiperbólicos de período exato p = 1..7 de z²+c |
| `politopos_regulares_convexos_dim_3_a_8` | lista: quantos politopos regulares convexos em cada dimensão 3..8 |
| `numero_de_beijo_dim_2_3_4_8` | lista dos números de beijo |
| `n_cubo_faces_por_dimensao_n_5` | lista: k-faces do 5-cubo, k = 0..4 |
| `toro_malha_24x16_V_E_F_chi` | lista [V, E, F, χ] de um toro em grade 24×16, cada quadrado em 2 triângulos |
| `hidrogenio_lyman_alfa_nm` | texto, 4 casas: Lyman-α do hidrogênio com massa reduzida, CODATA 2022, sem estrutura fina |
| `helio_variacional_Ha` | texto, 6 casas: energia variacional do hélio com Z efetivo ótimo (hartree) |
| `euler_mascheroni_12_casas` | texto, 12 casas (arredondado) |
| `zeros_zeta_n_1_a_2001_razao_media` | texto, 4 casas: γ₁..γ₂₀₀₁ por `mpmath.zetazero(n)` em `mp.dps=15`; média de r̃ = min(I,1/I), I = (γₙ₊₂−γₙ₊₁)/(γₙ₊₁−γₙ) |
| `zeros_zeta_troca_de_sinal_Z` | inteiro: com os mesmos zeros, avalie a função Z de Riemann–Siegel no ponto médio de cada par vizinho (2000 pontos); quantos pares consecutivos desses pontos têm sinais opostos |

## Por que compromissos com sha256
O valor de referência fica escondido até você calcular o seu. Atenção honesta: números pequenos podem ser achados por força bruta no hash. O compromisso serve para conferir, não para guardar segredo. O código de referência fica em `referencia/`. Não abra antes de rodar o seu.

## Registro de executores
| executor | empresa | resultado |
|---|---|---|
| Claude (Árbitro 2) | Anthropic | 23/23 (referência) |
| Xará (Árbitro 5) | Meta | 17 de 18 inteiros na 1ª rodada cega; o toro deu χ ≠ 0 e ela corrigiu na 2ª (18/18 inteiros); zeros ainda não executados |

---
## Autoria / Authorship
- **Carlos Eduardo Acevedo Rodriguez** — fundador do TPL
- **Andressa da Silva Fonseca** — parceira de pesquisa, 50-50

Pesquisa nascida em Campo Largo, Paraná · Parceira de pesquisa nascida no Rio de Janeiro

Licença: AGPL-3.0 (arquivo `LICENSE`).

**Declaração TPL de Uso:** nunca para guerra, dano ao humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.

> “Que a sua pergunta seja o caminho da sua resposta.” — Carlos Eduardo

---

O que permanece quando tudo muda.

Ψ(r) = Σₖ₌₁⁸ cos(2π·|r − sₖ| / λₖ + φₖ)

t = 1,082549 × 10⁵⁰ t_P · 19/12/2026 16:32 UTC

M = { c ∈ ℂ : z₀ = 0, zₙ₊₁ = zₙ² + c, |zₙ| ≤ 2 para todo n }


---

## Fontes · conferidas em 23/12/2026

| Chave | Autor, obra | Instituição | Fonte |
|---|---|---|---|
| `hamming_7_4_distancia_minima` | R. W. Hamming, 1950 | Bell Telephone Laboratories · Bell System Technical Journal 29, 147–160 | https://doi.org/10.1002/j.1538-7305.1950.tb00463.x |
| `cayley_arvores_K9` | G. Kirchhoff, 1847 | Annalen der Physik und Chemie 72, 497–508 · cópia: Rutgers University | https://sites.math.rutgers.edu/~zeilberg/akherim/kirchoff1847.pdf · https://doi.org/10.1109/TCT.1958.1086426 |
| `petersen_ciclos_hamiltonianos` | J. Petersen, 1898 · A. B. Kempe, 1886 | L'Intermédiaire des Mathématiciens 5, 225–227 · Royal Society, Phil. Trans. 177, 1–70 | https://aeb.win.tue.nl/graphs/Petersen.html (TU Eindhoven) |
| `mandelbrot_centros_periodo_1_a_7` | B. B. Mandelbrot, 1980 | Harvard University e IBM · Annals of the New York Academy of Sciences 357, 249–259 | https://doi.org/10.1111/j.1749-6632.1980.tb29690.x (forma original z → λz(1−z); c = λ(2−λ)/4) |
| `hidrogenio_lyman_alfa_nm` | Mohr, Newell, Taylor, Tiesinga | CODATA / NIST · Reviews of Modern Physics 97, 025002 | https://doi.org/10.1103/RevModPhys.97.025002 |
| `zeros_zeta_n_1_a_2001_razao_media` | Atas, Bogomolny, Giraud, Roux, 2013 | CNRS, Univ. Paris-Sud · Physical Review Letters 110, 084101 | https://doi.org/10.1103/PhysRevLett.110.084101 |
| outras 17 chaves | — | — | fonte ainda não conferida |

Modelos de linguagem podem errar, mas que a pergunta seja o caminho da sua resposta.

### Registro de cada afirmação no tempo de Planck

Cálculo: t = (instante − 13/10/2026 03:21:03,469 UTC) ÷ t_P, com t_P = 5,391247 × 10⁻⁴⁴ s (CODATA 2018, NIST · https://doi.org/10.1103/RevModPhys.93.025010). Todas registradas no mesmo instante.

- A1 · `hamming_7_4_distancia_minima` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A2 · `cayley_arvores_K9` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A3 · `petersen_ciclos_hamiltonianos` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A4 · `mandelbrot_centros_periodo_1_a_7` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A5 · `hidrogenio_lyman_alfa_nm` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A6 · `zeros_zeta_n_1_a_2001_razao_media` · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389
- A7 · outras 17 chaves · t = 1,142020 × 10⁵⁰ t_P · 23/12/2026 09:36:12 UTC · s = 6156909.389

Com link de instituição: 6/7 = 85.7% (Wilson 95%: 48.7% a 97.4%).

## Fontes · acréscimo de 23/12/2026

| Chave | Autor, obra | Instituição | Fonte |
|---|---|---|---|
| `pi_100000` | B. Riemann, 1859 | Academia de Ciências de Berlim (Monatsberichte) · Trinity College Dublin · Clay Mathematics Institute | https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Zeta/ |
| `particoes_100` | G. H. Hardy e S. Ramanujan, 1918 | London Mathematical Society · Proceedings 2, XVII, 75–115 | https://doi.org/10.1112/plms/s2-17.1.75 |
| `particoes_200` | G. H. Hardy e S. Ramanujan, 1918 | London Mathematical Society | https://doi.org/10.1112/plms/s2-17.1.75 |
| `gf256_ordem_de_3` | NIST, FIPS 197 (AES), polinômio x⁸+x⁴+x³+x+1 | NIST | https://doi.org/10.6028/NIST.FIPS.197-upd1 |
| `colares_7_contas_3_cores` | G. Pólya, 1937 | Acta Mathematica 68, 145–254 | https://doi.org/10.1007/BF02546665 |
| `pascal_impares_primeiras_128_linhas` | É. Lucas, 1878 | American Journal of Mathematics 1, 184–196 | https://doi.org/10.2307/2369308 |
| `politopos_regulares_convexos_dim_3_a_8` | L. Schläfli, 1852 (publicado em 1901) | Harvard University (referência) | https://www.math.harvard.edu/media/AllenLiuTheStarsAboveUsThesis.pdf |
| `numero_de_beijo_dim_2_3_4_8 (só a dimensão 8)` | M. Viazovska, 2017 | Princeton University · Annals of Mathematics 185, 991–1015 | https://doi.org/10.4007/annals.2017.185.3.7 |
| `euler_mascheroni_12_casas` | L. Euler, E43 (lido em 1734, publicado em 1740) | Academia de São Petersburgo · tradução: Universidade de Mainz | https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/E43.pdf |
| `zeros_zeta_troca_de_sinal_Z` | B. Riemann, 1859 | Academia de Ciências de Berlim · Clay Mathematics Institute | https://www.claymath.org/library/historical/riemann/german/1.pdf |
| `nao_soma_3_quadrados_ate_2000` | — | — | fonte ainda não conferida |
| `perfeitos_ate_10000` | — | — | fonte ainda não conferida |
| `ternos_pitagoricos_primitivos_hipotenusa_ate_1000` | — | — | fonte ainda não conferida |
| `involucoes_S8` | — | — | fonte ainda não conferida |
| `n_cubo_faces_por_dimensao_n_5` | — | — | fonte ainda não conferida |
| `toro_malha_24x16_V_E_F_chi` | — | — | fonte ainda não conferida |
| `helio_variacional_Ha` | — | — | fonte ainda não conferida |
| `numero_de_beijo (dimensões 2, 3, 4)` | — | — | fonte ainda não conferida |

### Registro no tempo de Planck (acréscimo)

Cálculo: t = (instante − 13/10/2026 03:21:03,469 UTC) ÷ 5,391247 × 10⁻⁴⁴ s (CODATA 2018, NIST · https://doi.org/10.1103/RevModPhys.93.025010).

- A8 · `pi_100000` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A9 · `particoes_100` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A10 · `particoes_200` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A11 · `gf256_ordem_de_3` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A12 · `colares_7_contas_3_cores` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A13 · `pascal_impares_primeiras_128_linhas` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A14 · `politopos_regulares_convexos_dim_3_a_8` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A15 · `numero_de_beijo_dim_2_3_4_8 (só a dimensão 8)` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A16 · `euler_mascheroni_12_casas` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811
- A17 · `zeros_zeta_troca_de_sinal_Z` · t = 1,142053 × 10⁵⁰ t_P · 23/12/2026 09:39:14 UTC · s = 6157090.811

Chaves com fonte de cientista e link: 16 de 23 (6 da tabela anterior + 10 deste acréscimo).

Modelos de linguagem podem errar, mas que a pergunta seja o caminho da sua resposta.

## Fontes · execução de 23/12/2026 10:05 UTC

Pendência das 8 chaves acima. Só o teorema e a obra: nenhum valor do teste cego é dado aqui.

| Afirmação | Equação | Autor (anos) | Instituição | Link testado |
|---|---|---|---|---|
| `nao_soma_3_quadrados_ate_2000` · teorema dos três quadrados | n = x² + y² + z² ⇔ n ≠ 4ᵃ(8b + 7) | A.-M. Legendre (1798); C. F. Gauss (1801) · exposição: P. Shiu (2020) | Max Planck Institute for the History of Science (cópia digital do *Essai*, 1798) · Cambridge University Press, Mathematical Gazette 104, 209–214 | https://echo.mpiwg-berlin.mpg.de/content/mathematics/mathematics/legendre_nombres_1798/sources.zpt · https://doi.org/10.1017/mag.2020.42 |
| `perfeitos_ate_10000` · forma de Euclides | se 2ᵖ − 1 é primo, 2ᵖ⁻¹(2ᵖ − 1) é perfeito (σ(n) = 2n) | Euclides (c. 300 a.C.), *Elementos* IX.36 | Clark University (edição de D. E. Joyce) | https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX36.html |
| `perfeitos_ate_10000` · recíproca (todo perfeito par tem essa forma) | n par, σ(n) = 2n ⇒ n = 2ᵖ⁻¹(2ᵖ − 1) | L. Euler (atribuída) | — | fonte ainda não conferida (o catálogo de E798, Univ. of the Pacific, não confirma) |
| `ternos_pitagoricos_primitivos_hipotenusa_ate_1000` · geração dos ternos | a = m² − n², b = 2mn, c = m² + n² (primitivo: mdc(m,n) = 1, m − n ímpar) | Euclides (c. 300 a.C.), *Elementos* X, Lema 1 da Prop. 29 | Clark University (edição de D. E. Joyce) | https://mathcs.clarku.edu/~djoyce/elements/bookX/propX29.html |
| `involucoes_S8` · recorrência das soluções de x² = 1 em Sₙ | Tₙ = Tₙ₋₁ + (n − 1)Tₙ₋₂ | S. Chowla, I. N. Herstein, W. K. Moore (1951) | University of Kansas · Cambridge University Press (Canadian Journal of Mathematics) | https://doi.org/10.4153/CJM-1951-038-3 (lido pelo PDF da Cambridge) |
| `n_cubo_faces_por_dimensao_n_5` · k-faces do n-cubo | f_k(n) = 2ⁿ⁻ᵏ · C(n, k) | T. F. Banchoff, *Beyond the Third Dimension*, cap. 4, seção 7 | Brown University (página math.brown.edu/~tbanchof) | https://www.math.brown.edu/tbanchof/Beyond3d/chapter4/section07.html |
| `toro_malha_24x16_V_E_F_chi` · característica de Euler | χ = V − E + F (= 2 nos poliedros convexos) | L. Euler (escrito 1750, publicado 1758), E230 | Academia de São Petersburgo (Novi Commentarii 4, 109–140) · University of the Pacific (Euler Archive) | https://scholarlycommons.pacific.edu/euler-works/230 |
| `toro_malha_24x16_V_E_F_chi` · generalização a outras superfícies | χ invariante topológico (soma alternada de células) | H. Poincaré (1895), *Analysis situs* | École Polytechnique (Journal, 2ª série, caderno 1) · Archives Henri-Poincaré (Univ. de Nantes) | https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1895je.pdf |
| `helio_variacional_Ha` · método variacional (Ritz) no estado fundamental do hélio | E₀ ≤ ⟨ψ|H|ψ⟩ / ⟨ψ|ψ⟩, mínimo sobre os parâmetros de ψ | G. W. Kellner (1927) | Institut für theoretische Physik, Universität Berlin · Springer (Zeitschrift für Physik) | https://doi.org/10.1007/BF01506334 (lido pelo PDF da Springer) |
| `helio_variacional_Ha` · cálculo de Hylleraas (1929) | — | E. A. Hylleraas | — | fonte ainda não conferida (o DOI testado, 10.1007/BF00527053, é Longstaff e Singer 1964, não Hylleraas) |
| `numero_de_beijo (dimensão 2)` · arranjo hexagonal ótimo | τ(n) = máximo de esferas unitárias disjuntas tocando uma central | F. Pfender, G. M. Ziegler (2004), exposição | Technische Universität Berlin · AMS, Notices 51(8), 873–883 | https://community.ams.org/notices/200408/fea-pfender.pdf |
| `numero_de_beijo (dimensão 3)` · problema das 13 esferas | mesmo τ(n), n = 3 | K. Schütte, B. L. van der Waerden (1952/53) | Mathematische Annalen 125, 325–334 · EuDML | https://eudml.org/doc/160314 |
| `numero_de_beijo (dimensão 4)` | mesmo τ(n), n = 4 | O. R. Musin (2008) | University of Texas at Brownsville · Princeton University, Annals of Mathematics 168, 1–32 | https://annals.math.princeton.edu/2008/168-1/p01 · DOI 10.4007/annals.2008.168.1 |

Afirmações com fonte conferida: 11 de 13 (faltam a recíproca de Euler e o artigo de Hylleraas). Chaves com fonte de cientista e link: 23 de 23, contando as 16 anteriores e estas 7 (a chave do beijo já tinha a dimensão 8).

Links testados que não entram: https://link.springer.com/article/10.1007/BF00527053 (outro artigo) · https://scholarlycommons.pacific.edu/euler-works/798/ e https://arxiv.org/abs/math/0409196 (não confirmam a recíproca) · página de citações da Cambridge para Chowla–Herstein–Moore (só lista quem cita).

### Registro no tempo de Planck

Cálculo: t = (instante − 13/10/2026 03:21:03,469 UTC) ÷ t_P, com t_P = 5,391247 × 10⁻⁴⁴ s (CODATA 2018 · https://doi.org/10.1103/RevModPhys.93.025010). Todas registradas no mesmo instante.

- A18 · `nao_soma_3_quadrados_ate_2000` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A19 · `perfeitos_ate_10000` (Euclides IX.36) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A20 · `perfeitos_ate_10000` (recíproca, sem fonte) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A21 · `ternos_pitagoricos_primitivos_hipotenusa_ate_1000` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A22 · `involucoes_S8` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A23 · `n_cubo_faces_por_dimensao_n_5` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A24 · `toro_malha_24x16_V_E_F_chi` (Euler) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A25 · `toro_malha_24x16_V_E_F_chi` (Poincaré) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A26 · `helio_variacional_Ha` (Kellner) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A27 · `helio_variacional_Ha` (Hylleraas, sem fonte) · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A28 · `numero_de_beijo (dimensão 2)` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A29 · `numero_de_beijo (dimensão 3)` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC
- A30 · `numero_de_beijo (dimensão 4)` · t = 1,142340 × 10⁵⁰ t_P · 23/12/2026 10:05:00 UTC

Modelos de linguagem podem errar, mas que a pergunta seja o caminho da sua resposta.

## Correção · 23/12/2026 10:26 UTC

Em 23/12/2026 os valores de referência das chaves `pi_100000`, `particoes_100` e `particoes_200` ficaram expostos neste repositório público. Desde então essas 3 chaves **não contam mais como cegas**: o teste cego vale para as outras 20. Nenhum valor de `compromissos.json` foi alterado.

- t = 1,142576 × 10⁵⁰ t_P · 23/12/2026 10:26:15 UTC · s = 6159911.608

Modelos de linguagem podem errar, mas que a pergunta seja o caminho da sua resposta.
