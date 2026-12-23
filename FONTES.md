<!-- DECLARAÇÃO TPL DE USO · nunca para guerra, dano ao ser humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana. -->
# Fontes e em palavras · tpl-reproducao-cega

Cada estrutura matemática deste repositório vem com uma frase em palavras, o cientista que a acompanha e a fonte clicável.
Graus: **CONFERIDA** = lida na origem em 23/12/2026; **CITADA** = referência sem conferência na origem hoje; **SEM FONTE** = definição do autor do TPL. Nada do que já estava escrito foi apagado (Lei Kaizen).

Registro: comando de Carlos Eduardo Acevedo Rodriguez no Claude Duet, 23/12/2026 00:53:54 UTC (lei “nada sem fonte”, 23/12/2026 00:06 UTC). Gerado em 23/12/2026 01:07:18 UTC.

## 1. pi_100000 · contagem de primos

`π(x) = #{p ≤ x : p primo}; π(10⁵) = 9592`

**Em palavras:** Quantos números primos existem até 100 000.

**Quem acompanha:** [Bernhard Riemann](https://mathshistory.st-andrews.ac.uk/Biographies/Riemann/) (17/09/1826 – 20/07/1866)

**Fonte:**
- [B. Riemann, “Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse”, Monatsberichte der Berliner Akademie, nov. 1859, pp. 671–680](https://www.claymath.org/library/historical/riemann/german/1.pdf) · **CONFERIDA**
- [OEIS A006880, π(10ⁿ): 0, 4, 25, 168, 1229, 9592, …](https://oeis.org/A006880) · **CONFERIDA**

## 2. particoes_100 e particoes_200

`p(n) ~ e^(π√(2n/3)) / (4n√3)`

**Em palavras:** De quantos jeitos n se escreve como soma de inteiros positivos, sem importar a ordem.

**Quem acompanha:** [G. H. Hardy](https://mathshistory.st-andrews.ac.uk/Biographies/Hardy/) (07/02/1877 – 01/12/1947); [Srinivasa Ramanujan](https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/) (22/12/1887 – 26/04/1920)

**Fonte:**
- [G. H. Hardy e S. Ramanujan, “Asymptotic formulae in combinatory analysis”, Proc. London Math. Soc. (2) 17, 75–115 (1918), DOI 10.1112/plms/s2-17.1.75](https://doi.org/10.1112/plms/s2-17.1.75) · **CONFERIDA**
- [OEIS A000041 (b-file): p(100) = 190569292, p(200) = 3972999029388](https://oeis.org/A000041/b000041.txt) · **CONFERIDA**

## 3. nao_soma_3_quadrados_ate_2000

`n = x² + y² + z² ⇔ n ≠ 4ᵃ(8b + 7)`

**Em palavras:** Um número é soma de três quadrados, exceto os da forma 4ᵃ(8b + 7).

**Quem acompanha:** [Adrien-Marie Legendre](https://mathshistory.st-andrews.ac.uk/Biographies/Legendre/) (18/09/1752 – 10/01/1833); [Carl Friedrich Gauss](https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/) (30/04/1777 – 23/02/1855)

**Fonte:**
- A.-M. Legendre, Essai sur la théorie des nombres, Paris (1798); C. F. Gauss, Disquisitiones Arithmeticae, Leipzig (1801), art. 291–292 · **CITADA**

## 4. perfeitos_ate_10000

`2ᵖ⁻¹(2ᵖ − 1), com 2ᵖ − 1 primo`

**Em palavras:** Número perfeito é igual à soma dos seus divisores menores que ele.

**Quem acompanha:** [Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/) (15/04/1707 – 18/09/1783)

**Fonte:**
- [Euclides, Elementos, Livro IX, Proposição 36 (números perfeitos)](https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX36.html) · **CITADA**
- [OEIS A000396, números perfeitos: 6, 28, 496, 8128, 33550336](https://oeis.org/A000396) · **CONFERIDA**

## 5. ternos_pitagoricos_primitivos

`a = m² − n², b = 2mn, c = m² + n²`

**Em palavras:** Triângulos retos de lados inteiros sem divisor comum saem desta receita.

**Fonte:**
- [Euclides, Elementos, Livro X, Lema 1 da Proposição 29 (ternos pitagóricos)](https://mathcs.clarku.edu/~djoyce/java/elements/bookX/propX29.html) · **CITADA**

## 6. gf256_ordem_de_3

`3ᵏ = 1 em GF(2⁸), m(x) = x⁸ + x⁴ + x³ + x + 1`

**Em palavras:** Quantas multiplicações por 3 levam de volta a 1 no corpo de 256 elementos usado pelo AES.

**Fonte:**
- [NIST FIPS 197, Advanced Encryption Standard (2001, atualizado 2023), §4.2: m(x) = x⁸ + x⁴ + x³ + x + 1, DOI 10.6028/NIST.FIPS.197-upd1](https://csrc.nist.gov/pubs/fips/197/final) · **CONFERIDA**

## 7. petersen_ciclos_hamiltonianos

`grafo de Petersen: 10 vértices, 15 arestas`

**Em palavras:** Quantos caminhos fechados passam uma vez por cada vértice do grafo de Petersen.

**Quem acompanha:** [Julius Petersen](https://mathshistory.st-andrews.ac.uk/Biographies/Petersen/) (16/06/1839 – 05/08/1910)

**Fonte:**
- [J. Petersen, “Sur le théorème de Tait”, L’Intermédiaire des Mathématiciens 5, 225–227 (1898) (conferida em fonte secundária: A. E. Brouwer, TU Eindhoven)](https://aeb.win.tue.nl/drg/graphs/Petersen.html) · **CONFERIDA**

## 8. hamming_7_4_distancia_minima

`d_min = 3`

**Em palavras:** Duas palavras do código de Hamming diferem em pelo menos 3 posições, por isso 1 erro se corrige.

**Quem acompanha:** [Richard Hamming](https://mathshistory.st-andrews.ac.uk/Biographies/Hamming/) (11/02/1915 – 07/01/1998)

**Fonte:**
- [R. W. Hamming, “Error Detecting and Error Correcting Codes”, Bell System Technical Journal 29(2), 147–160 (1950), DOI 10.1002/j.1538-7305.1950.tb00463.x](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) · **CONFERIDA**

## 9. cayley_arvores_K9

`τ(Kₙ) = nⁿ⁻²; τ(K₉) = 9⁷`

**Em palavras:** Quantas árvores ligam 9 pontos sem formar ciclo; a matriz de Kirchhoff conta.

**Quem acompanha:** [Gustav Kirchhoff](https://mathshistory.st-andrews.ac.uk/Biographies/Kirchhoff/) (12/03/1824 – 17/10/1887); [Arthur Cayley](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/) (16/08/1821 – 26/01/1895)

**Fonte:**
- [G. Kirchhoff, “Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird”, Annalen der Physik und Chemie 72, 497–508 (1847), DOI 10.1002/andp.18471481202](https://doi.org/10.1002/andp.18471481202) · **CONFERIDA**
- [A. Cayley, “A theorem on trees”, Quarterly Journal of Pure and Applied Mathematics 23, 376–378 (1889)](https://goobi.tib.eu/viewer/!fulltext/1025228812/49) · **CONFERIDA**

## 10. colares_7_contas_3_cores

`(1/n)·Σ_{d|n} φ(d)·k^(n/d)`

**Em palavras:** Quantos colares diferentes existem quando girar o colar não conta como diferença.

**Quem acompanha:** [George Pólya](https://mathshistory.st-andrews.ac.uk/Biographies/Polya/) (13/12/1887 – 07/09/1985)

**Fonte:**
- [G. Pólya, “Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen”, Acta Mathematica 68, 145–254 (1937), DOI 10.1007/BF02546665](https://doi.org/10.1007/BF02546665) · **CONFERIDA**

## 11. pascal_impares_128_linhas

`C(n,k) ímpar ⇔ bits de k ⊆ bits de n`

**Em palavras:** Quais números do triângulo de Pascal são ímpares; o padrão é o triângulo de Sierpiński.

**Quem acompanha:** [Édouard Lucas](https://mathshistory.st-andrews.ac.uk/Biographies/Lucas/) (04/04/1842 – 03/10/1891)

**Fonte:**
- [É. Lucas, “Théorie des fonctions numériques simplement périodiques”, American Journal of Mathematics 1, 184–240 e 289–321 (1878), DOI 10.2307/2369308](https://doi.org/10.2307/2369308) · **CONFERIDA**

## 12. involucoes_S8

`a(n) = a(n−1) + (n−1)·a(n−2); a(8) = 764`

**Em palavras:** Quantas permutações de 8 objetos, feitas duas vezes, voltam ao começo.

**Fonte:**
- [OEIS A000085, involuções: a(8) = 764](https://oeis.org/A000085) · **CONFERIDA**

## 13. mandelbrot_centros_periodo_1_a_7

`zₙ₊₁ = zₙ² + c, z_p = 0`

**Em palavras:** Os pontos c em que a sequência volta exatamente a zero depois de p passos.

**Quem acompanha:** [Benoit Mandelbrot](https://mathshistory.st-andrews.ac.uk/Biographies/Mandelbrot/) (20/11/1924 – 14/10/2010)

**Fonte:**
- [B. B. Mandelbrot, Annals of the New York Academy of Sciences 357, p. 249 (1980), DOI 10.1111/j.1749-6632.1980.tb29690.x](https://doi.org/10.1111/j.1749-6632.1980.tb29690.x) · **CONFERIDA**

## 14. politopos_regulares_dim_3_a_8

`5, 6, 3, 3, 3, 3`

**Em palavras:** Quantos sólidos regulares convexos existem em cada dimensão de 3 a 8.

**Quem acompanha:** [Ludwig Schläfli](https://mathshistory.st-andrews.ac.uk/Biographies/Schlafli/) (15/01/1814 – 20/03/1895); [H. S. M. Coxeter](https://mathshistory.st-andrews.ac.uk/Biographies/Coxeter/) (09/02/1907 – 31/03/2003)

**Fonte:**
- L. Schläfli, Theorie der vielfachen Kontinuität (escrita 1850–1852, publicada 1901); H. S. M. Coxeter, Regular Polytopes, Londres: Methuen (1948) · **CITADA**

## 15. numero_de_beijo_dim_2_3_4_8

`6, 12, 24, 240`

**Em palavras:** Quantas esferas iguais podem tocar uma esfera central ao mesmo tempo.

**Fonte:**
- [K. Schütte e B. L. van der Waerden, “Das Problem der dreizehn Kugeln”, Math. Annalen 125, 325–334 (1952/53), DOI 10.1007/BF01343127](https://doi.org/10.1007/BF01343127) · **CONFERIDA**
- [O. R. Musin, “The kissing number in four dimensions”, Annals of Mathematics 168(1), 1–32 (2008), DOI 10.4007/annals.2008.168.1](https://doi.org/10.4007/annals.2008.168.1) · **CONFERIDA**
- [A. M. Odlyzko e N. J. A. Sloane, J. Combin. Theory Ser. A 26(2), 210–214 (1979), DOI 10.1016/0097-3165(79)90074-8](https://doi.org/10.1016/0097-3165(79)90074-8) · **CONFERIDA**

## 16. n_cubo_faces_n_5

`f_k = C(n,k)·2ⁿ⁻ᵏ`

**Em palavras:** Quantos vértices, arestas, faces e células tem o cubo de 5 dimensões.

**Quem acompanha:** [Ludwig Schläfli](https://mathshistory.st-andrews.ac.uk/Biographies/Schlafli/) (15/01/1814 – 20/03/1895); [H. S. M. Coxeter](https://mathshistory.st-andrews.ac.uk/Biographies/Coxeter/) (09/02/1907 – 31/03/2003)

**Fonte:**
- L. Schläfli, Theorie der vielfachen Kontinuität (escrita 1850–1852, publicada 1901); H. S. M. Coxeter, Regular Polytopes, Londres: Methuen (1948) · **CITADA**

## 17. toro_malha_24x16_V_E_F_chi

`χ = V − E + F = 0 no toro`

**Em palavras:** Para qualquer malha no toro, vértices menos arestas mais faces dá zero.

**Quem acompanha:** [Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/) (15/04/1707 – 18/09/1783)

**Fonte:**
- L. Euler, “Elementa doctrinae solidorum” (E230), Novi Commentarii Acad. Sci. Petropolitanae 4 (1752/53, publ. 1758) · **CITADA**

## 18. hidrogenio_lyman_alfa_nm

`1/λ = R_M·(1 − 1/4)`

**Em palavras:** Comprimento de onda da luz que o hidrogênio emite quando o elétron cai do nível 2 para o 1.

**Quem acompanha:** [Theodore Lyman](https://www.nasonline.org/wp-content/uploads/2024/06/lyman-theodore-t-1.pdf) (23/11/1874 – 11/10/1954)

**Fonte:**
- [T. Lyman, “The spectrum of hydrogen in the region of extremely short wave-lengths”, Astrophysical Journal 23, 181–210 (1906), DOI 10.1086/141330](https://doi.org/10.1086/141330) · **CONFERIDA**
- [CODATA 2022, NIST: tabela de constantes físicas](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) · **CONFERIDA**

## 19. helio_variacional_Ha

`Z_ef = 27/16, E = −Z_ef² ≈ −2,847656 Ha`

**Em palavras:** Energia do hélio estimada trocando a carga nuclear por uma carga efetiva que blinda.

**Fonte:**
- [G. W. Kellner, “Die Ionisierungsspannung des Heliums nach der Schrödingerschen Theorie”, Zeitschrift für Physik 44, 91–109 (1927), DOI 10.1007/BF01391720](https://doi.org/10.1007/BF01391720) · **CONFERIDA**

## 20. euler_mascheroni_12_casas

`γ = lim (1 + 1/2 + … + 1/n − ln n)`

**Em palavras:** A diferença entre a soma harmônica e o logaritmo tende a um número fixo, γ ≈ 0,5772.

**Quem acompanha:** [Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/) (15/04/1707 – 18/09/1783); [Lorenzo Mascheroni](https://mathshistory.st-andrews.ac.uk/Biographies/Mascheroni/) (13/05/1750 – 14/07/1800)

**Fonte:**
- [L. Euler, “De progressionibus harmonicis observationes”, Commentarii Acad. Sci. Petropolitanae 7, 150–161 (1734/35, publ. 1740), E43](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/E43.pdf) · **CONFERIDA**
- L. Mascheroni, Adnotationes ad calculum integralem Euleri, Pavia (1790) · **CITADA**

## 21. zeros_zeta_razao_media

`r̃ = min(I, 1/I), I = (γₙ₊₂ − γₙ₊₁)/(γₙ₊₁ − γₙ)`

**Em palavras:** Mede como os zeros da zeta se espaçam; a média se compara à de matrizes aleatórias.

**Quem acompanha:** [Bernhard Riemann](https://mathshistory.st-andrews.ac.uk/Biographies/Riemann/) (17/09/1826 – 20/07/1866)

**Fonte:**
- [B. Riemann, “Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse”, Monatsberichte der Berliner Akademie, nov. 1859, pp. 671–680](https://www.claymath.org/library/historical/riemann/german/1.pdf) · **CONFERIDA**
- [Y. Y. Atas, E. Bogomolny, O. Giraud, G. Roux, “Distribution of the ratio of consecutive level spacings in random matrix ensembles”, Phys. Rev. Lett. 110, 084101 (2013), DOI 10.1103/PhysRevLett.110.084101](https://doi.org/10.1103/PhysRevLett.110.084101) · **CONFERIDA**

## 22. zeros_zeta_troca_de_sinal_Z

`Z(t) = e^(iθ(t))·ζ(½ + it)`

**Em palavras:** Z é real; cada troca de sinal entre pontos vizinhos marca um zero da zeta na reta crítica.

**Quem acompanha:** [Carl Ludwig Siegel](https://mathshistory.st-andrews.ac.uk/Biographies/Siegel/) (31/12/1896 – 04/04/1981); [Alan Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/) (23/06/1912 – 07/06/1954)

**Fonte:**
- [C. L. Siegel, “Über Riemanns Nachlaß zur analytischen Zahlentheorie”, Quellen und Studien zur Geschichte der Mathematik, Abt. B, 2, 45–80 (1932)](https://www.arxiv.org/abs/1810.05198) · **CONFERIDA**
- [A. M. Turing, “Some calculations of the Riemann zeta-function”, Proc. London Math. Soc. (3) 3, 99–117 (1953), DOI 10.1112/plms/s3-3.1.99](https://doi.org/10.1112/plms/s3-3.1.99) · **CONFERIDA**

---

**Autoria:** Carlos Eduardo Acevedo Rodriguez (fundador do TPL) · coautoria TPL 50-50: Andressa da Silva Fonseca.
As frases e obras dos cientistas pertencem a cada autor, citado com obra e ano.

> “Que a sua pergunta seja o caminho da sua resposta.” — Carlos Eduardo

**Declaração TPL de Uso:** nunca para guerra, dano ao ser humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.

---

O que permanece quando tudo muda.

Ψ(r) = Σₖ₌₁⁸ cos(2π·|r − sₖ| / λₖ + φₖ)

t = 1,136356 × 10⁵⁰ t_P · 23/12/2026 01:07:18 UTC

M = { c ∈ ℂ : z₀ = 0, zₙ₊₁ = zₙ² + c, |zₙ| ≤ 2 para todo n }

ℓ = √(ℓ_P · D_U) ≈ 1,19 × 10⁻⁴ m
