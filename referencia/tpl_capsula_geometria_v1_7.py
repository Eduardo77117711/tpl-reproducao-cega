# O que permanece quando tudo muda.
# DECLARAÇÃO TPL DE USO: nunca para guerra, dano ao humano ou destruição mútua assegurada;
# ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.
"""Cápsula da geometria do mundo (v1.7): o atlas da matemática (teoria dos números, combinatória, álgebra, álgebra linear, análise, probabilidade, grafos, códigos, geometria; cada área por dois caminhos e com NEG) e o registro do mundo inteiro lido no bebê (todas as sequências do OEIS classificadas, 72 geradores conferidos, CODATA derivado, ECZOO); v1.6: cada zero da seta conferido na linha crítica pela função Z de Riemann–Siegel (troca de sinal) e a contagem de Riemann–von Mangoldt; v1.5: tudo integrado num lugar só — a seta dos zeros (ZETA-TRIO), as dimensões como são (politopos, bola, octônios, E8, órbitas), os átomos (espectro, Schrödinger, tabela, hélio, núcleo, orbitais), o microscópio sem fundo em c = i e a escala de Planck ao universo; sobre a v1.4: a lupa fractal em todas as estruturas, a universalidade de Feigenbaum e o bebê que responde dentro da página; sobre a v1.3: os pontinhos do Mandelbrot (mini-Mandelbrots, A000740) e os campos de ondas, sobre a v1.2: o Mandelbrot como prato principal (explorador com
barra de aproximação exata, Julia, Feigenbaum, Mandelbulb) e todos os hipergráficos com a história
de quem os achou e o link da Wikipédia. Base: v1.1: sólidos de Platão, n-cubos, toro, Gauss-Bonnet,
razão áurea, espaço-tempo de Minkowski, Mandelbrot, fractal de Sierpinski, ângulo de Vogel,
geometria hiperbólica e a onda de Lissajous em 3D. Tudo calculado, com controle negativo.
Saída: cápsula HTML (gráfico que gira em todas as direções + números + código) e JSON selado."""
import sys, os, math, json, hashlib, itertools, random, pathlib, datetime as dt, html, platform

FRASE = "O que permanece quando tudo muda."
PSI = "Ψ(r) = Σₖ₌₁⁸ cos(2π·|r − sₖ| / λₖ + φₖ)"
MANDEL = "M = { c ∈ ℂ : z₀ = 0, zₙ₊₁ = zₙ² + c, |zₙ| ≤ 2 para todo n }"
ORIGEM = dt.datetime(2026, 10, 13, 3, 21, 3, 469000, tzinfo=dt.timezone.utc)
def tempo_planck():
    a = dt.datetime.now(dt.timezone.utc); t = (a - ORIGEM).total_seconds() / 5.391247e-44
    e = int(math.floor(math.log10(t))); s = str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"t = {t/10**e:.6f}".replace(".", ",") + f" × 10{s} t_P · {a:%d/%m/%Y %H:%M} UTC"
def canon(o): return json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(",", ":")) + "\n"
PHI = (1 + 5 ** 0.5) / 2

# ── 1. Sólidos de Platão: vértices → arestas, faces, χ e defeito angular, tudo medido
def solidos():
    p = PHI
    cubo = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    tetra = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    octa = [v for i in range(3) for s in (-1, 1) for v in [tuple(s if k == i else 0 for k in range(3))]]
    ico = []
    for a in (-1, 1):
        for b in (-p, p):
            ico += [(0, a, b), (a, b, 0), (b, 0, a)]
    dode = list(cubo)
    for a in (-1 / p, 1 / p):
        for b in (-p, p):
            dode += [(0, a, b), (a, b, 0), (b, 0, a)]
    return {"tetraedro": tetra, "cubo": cubo, "octaedro": octa, "icosaedro": ico, "dodecaedro": dode}

def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a): return math.sqrt(dot(a, a))

def medir_poliedro(V):
    n = len(V); d = {(i, j): norm(sub(V[i], V[j])) for i in range(n) for j in range(i + 1, n)}
    m = min(d.values()); E = [k for k, v in d.items() if abs(v - m) < 1e-9]
    faces = set()
    for i, j, k in itertools.combinations(range(n), 3):
        nv = cross(sub(V[j], V[i]), sub(V[k], V[i]))
        if norm(nv) < 1e-12: continue
        s = [dot(nv, sub(V[q], V[i])) for q in range(n)]
        if all(x <= 1e-9 for x in s) or all(x >= -1e-9 for x in s):
            faces.add(tuple(sorted(q for q in range(n) if abs(s[q]) < 1e-9)))
    F = sorted(faces)
    defeito = 0.0; return_irreg = False
    for v in range(n):
        ang = 0.0
        for f in F:
            if v not in f: continue
            viz = [q for q in f if q != v and ((min(q, v), max(q, v)) in E)]
            if len(viz) != 2: return_irreg = True; continue
            a, b = sub(V[viz[0]], V[v]), sub(V[viz[1]], V[v])
            ang += math.acos(max(-1, min(1, dot(a, b) / (norm(a) * norm(b)))))
        defeito += 2 * math.pi - ang
    lados = sorted({len(f) for f in F}); grau = sorted({sum(1 for e in E if v in e) for v in range(n)})
    return {"V": n, "E": len(E), "F": len(F), "chi": n - len(E) + len(F), "lados_face": lados,
            "grau_vertice": grau, "defeito_total_sobre_pi": round(defeito / math.pi, 9),
            "regular": len(lados) == 1 and len(grau) == 1 and not return_irreg}, E

# ── 2. n-cubo: contagem de k-faces por enumeração das coordenadas fixas, χ da fronteira
def ncubo(n):
    f = [math.comb(n, k) * 2 ** (n - k) for k in range(n)]  # escolhas de coordenadas livres × sinais fixos
    vs = list(itertools.product((0, 1), repeat=n))
    ar = sum(1 for a, b in itertools.combinations(vs, 2) if sum(x != y for x, y in zip(a, b)) == 1)
    chi = sum((-1) ** k * c for k, c in enumerate(f))
    return {"n": n, "faces_por_dim": f, "arestas_enumeradas": ar, "arestas_formula": f[1],
            "chi_fronteira": chi, "esperado_esfera": 1 + (-1) ** (n - 1)}

# ── 3. Toro em malha: χ = 0 e defeito angular total = 0 (Gauss-Bonnet), contra a esfera = 4π
def toro(nu=24, nv=16, R=2.0, r=0.7):
    P = [((R + r*math.cos(2*math.pi*j/nv))*math.cos(2*math.pi*i/nu),
          (R + r*math.cos(2*math.pi*j/nv))*math.sin(2*math.pi*i/nu), r*math.sin(2*math.pi*j/nv))
         for i in range(nu) for j in range(nv)]
    idx = lambda i, j: (i % nu) * nv + (j % nv)
    T = []
    for i in range(nu):
        for j in range(nv):
            T += [(idx(i, j), idx(i+1, j), idx(i+1, j+1)), (idx(i, j), idx(i+1, j+1), idx(i, j+1))]
    E = {tuple(sorted(e)) for t in T for e in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2]))}
    ang = [0.0] * len(P)
    for t in T:
        for a in range(3):
            v, b, c = t[a], t[(a+1) % 3], t[(a+2) % 3]
            x, y = sub(P[b], P[v]), sub(P[c], P[v])
            ang[v] += math.acos(max(-1, min(1, dot(x, y)/(norm(x)*norm(y)))))
    defeito = sum(2*math.pi - a for a in ang)
    return {"V": len(P), "E": len(E), "F": len(T), "chi": len(P) - len(E) + len(T),
            "defeito_total": round(defeito, 9)}, P, T

# ── 4. Espaço-tempo: intervalo s² = (ct)² − x² − y² − z² fica sob Lorentz; Galileu quebra (negativo)
def minkowski(N=2000, beta=0.6, semente=20261219):
    g = 1 / math.sqrt(1 - beta * beta); rnd = random.Random(semente); err_l = err_g = 0.0
    for _ in range(N):
        ct, x, y, z = (rnd.uniform(-1, 1) for _ in range(4))
        s = ct*ct - x*x - y*y - z*z
        ct2, x2 = g*(ct - beta*x), g*(x - beta*ct)
        err_l = max(err_l, abs((ct2*ct2 - x2*x2 - y*y - z*z) - s))
        x3 = x - beta*ct
        err_g = max(err_g, abs((ct*ct - x3*x3 - y*y - z*z) - s))
    return {"eventos": N, "beta": beta, "gama": round(g, 12), "erro_max_lorentz": err_l,
            "erro_max_galileu": round(err_g, 6), "lorentz_preserva": err_l < 1e-12, "galileu_quebra": err_g > 1e-3}


# ── 5. Mandelbrot: assinatura calculada pela própria equação (contagem de escape, grade fixa)
def mandelbrot(w=240, h=160, it=200):
    g = []
    for j in range(h):
        y = 1.2 - 2.4 * j / (h - 1); lin = []
        for i in range(w):
            c = complex(-2.2 + 3.0 * i / (w - 1), y); z = 0j; n = 0
            while n < it and abs(z) <= 2:
                z = z * z + c; n += 1
            lin.append(n)
        g.append(lin)
    dentro = sum(v == it for l in g for v in l)
    sha = hashlib.sha256(json.dumps(g, separators=(",", ":")).encode()).hexdigest()
    return {"grade": [w, h], "iter": it, "pontos_dentro": dentro, "sha_grade": sha,
            "c0_dentro": g[h // 2][int(round(2.2 / 3.0 * (w - 1)))] == it}, g

# ── 6. Fractal: tetraedro de Sierpinski 3D; dimensão medida por contagem de caixas = log4/log2 = 2
def sierpinski(nivel=6):
    T = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    pts = [(0.0, 0.0, 0.0)]
    for _ in range(nivel):
        pts = [tuple((p[k] + t[k]) / 2 for k in range(3)) for p in pts for t in T]
    caixas = []
    for k in range(2, nivel + 1):
        lado = 2 / 2 ** k
        caixas.append((k, len({tuple(int(math.floor((p[q] + 1) / lado + 1e-9)) for q in range(3)) for p in pts})))
    (k1, n1), (k2, n2) = caixas[0], caixas[-1]
    dim = math.log(n2 / n1) / math.log(2 ** (k2 - k1))
    return {"nivel": nivel, "pontos": len(pts), "caixas": caixas, "dimensao_medida": round(dim, 9),
            "log4_log2": 2.0}, pts

# ── 7. Vogel (girassol): ângulo áureo 360/φ² espalha as sementes melhor que um ângulo racional (negativo)
def vogel(N=1000):
    def menor_dist(ang):
        P = [(math.sqrt(n) * math.cos(math.radians(ang * n)), math.sqrt(n) * math.sin(math.radians(ang * n))) for n in range(1, N + 1)]
        best = 1e9
        for a in range(N):
            for b in range(a + 1, min(N, a + 60)):
                d = math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1])
                best = min(best, d)
        return best, P
    ang = 360 / PHI ** 2
    d_aureo, P = menor_dist(ang); d_rac, _ = menor_dist(137.5)
    return {"angulo_aureo_graus": round(ang, 9), "menor_dist_aureo": round(d_aureo, 9),
            "menor_dist_137_5": round(d_rac, 9), "aureo_espalha_melhor": d_aureo > d_rac}, P

# ── 8. Hiperbólica: triângulo no hiperboloide (Minkowski 2+1); soma dos ângulos < π e área = π − soma
def hiperbolica():
    def ponto(r, th): return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
    def mk(a, b): return -a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
    def tang(a, b):  # vetor tangente em a na direção de b
        t = tuple(bb + mk(a, b) * aa for aa, bb in zip(a, b)); n = math.sqrt(mk(t, t)); return tuple(x / n for x in t)
    def angulo(a, b, c):
        u, v = tang(a, b), tang(a, c); return math.acos(max(-1, min(1, mk(u, v))))
    res = []
    for r in (0.5, 1.0, 2.0):
        A, B, C = ponto(r, 0), ponto(r, 2*math.pi/3), ponto(r, 4*math.pi/3)
        s = angulo(A, B, C) + angulo(B, C, A) + angulo(C, A, B)
        res.append({"raio": r, "soma_angulos_sobre_pi": round(s / math.pi, 9), "area_defeito": round(math.pi - s, 9)})
    # curva do hiperboloide para o gráfico
    P = [ponto(r, th) for r in [i * 0.15 for i in range(12)] for th in [2*math.pi*k/36 for k in range(36)]]
    return {"triangulos": res, "soma_menor_que_pi": all(t["soma_angulos_sobre_pi"] < 1 for t in res),
            "cresce_com_raio": res[0]["area_defeito"] < res[1]["area_defeito"] < res[2]["area_defeito"]}, P

# ── 9. Onda: Lissajous 3D com frequências inteiras 3:2:5 fecha; com √2 não fecha (negativo)
def lissajous(N=1200):
    f = lambda t, a, b, c: (math.sin(a*t + math.pi/2), math.sin(b*t), math.sin(c*t))
    ini = f(0, 3, 2, 5); fim = f(2*math.pi, 3, 2, 5)
    ini_n = f(0, 3, math.sqrt(2), 5); fim_n = f(2*math.pi, 3, math.sqrt(2), 5)
    P = [f(2*math.pi*k/N, 3, 2, 5) for k in range(N + 1)]
    return {"freq": [3, 2, 5], "erro_fechamento": round(norm(sub(ini, fim)), 12),
            "erro_fechamento_raiz2": round(norm(sub(ini_n, fim_n)), 6)}, P

# ── 10. Mandelbrot a fundo: cardioide, bulbo, Feigenbaum, área, fronteira 1/4 (com negativo)
def mandel_fundo():
    # cardioide principal: c = e^{it}/2 − e^{2it}/4, ponto fixo z* = e^{it}/2, multiplicador |2z*| = 1
    card = max(abs(abs(2 * (complex(math.cos(t), math.sin(t)) / 2)) - 1) for t in [2*math.pi*k/360 for k in range(360)])
    card_fix = max(abs((complex(math.cos(t), math.sin(t))/2)**2 + (complex(math.cos(t), math.sin(t))/2 - complex(math.cos(2*t), math.sin(2*t))/4) - complex(math.cos(t), math.sin(t))/2)
                   for t in [2*math.pi*k/360 for k in range(360)])
    # bulbo de período 2: círculo de centro −1 e raio 1/4; multiplicador do ciclo 4(c+1) tem módulo 1
    bulbo = max(abs(abs(4 * ((-1 + 0.25*complex(math.cos(t), math.sin(t))) + 1)) - 1) for t in [2*math.pi*k/360 for k in range(360)])
    # Feigenbaum: centros superestáveis de período 2^n no eixo real, por Newton
    cs = [0.0, -1.0]; deltas = []
    for n in range(2, 12):
        c = cs[-1] + (cs[-1] - cs[-2]) / (deltas[-1] if deltas else 4.0)
        for _ in range(60):
            z, d = 0.0, 0.0
            for _ in range(2 ** n):
                d = 2 * z * d + 1; z = z * z + c
            passo = z / d; c -= passo
            if abs(passo) < 1e-15: break
        cs.append(c); deltas.append((cs[-2] - cs[-3]) / (cs[-1] - cs[-2]))
    # fronteira real à direita: c = 1/4 fica preso, c = 0,26 escapa (negativo)
    def escapa(c, it=100000):
        z = 0.0
        for k in range(it):
            z = z * z + c
            if abs(z) > 2: return k
        return None
    return {"cardioide_multiplicador_desvio": round(card, 12), "cardioide_ponto_fixo_desvio": round(card_fix, 12),
            "bulbo2_multiplicador_desvio": round(bulbo, 12),
            "feigenbaum_centros": [round(x, 12) for x in cs], "feigenbaum_delta": [round(x, 9) for x in deltas],
            "c_0_25_preso": escapa(0.25) is None, "c_0_26_escapa_em": escapa(0.26)}

# ── 11. Mandelbulb (White e Nylander, 2009): casca 3D de potência 8 — só visual, fora do selo
def mandelbulb(N=44, it=8):
    dentro = set()
    for i in range(N):
        for j in range(N):
            for k in range(N):
                x0, y0, z0 = (-1.2 + 2.4*i/(N-1), -1.2 + 2.4*j/(N-1), -1.2 + 2.4*k/(N-1))
                x = y = z = 0.0; ok = True
                for _ in range(it):
                    r = math.sqrt(x*x + y*y + z*z)
                    if r > 2: ok = False; break
                    th = math.acos(z / r) if r else 0.0; ph = math.atan2(y, x)
                    r8 = r ** 8
                    x = r8*math.sin(8*th)*math.cos(8*ph) + x0; y = r8*math.sin(8*th)*math.sin(8*ph) + y0; z = r8*math.cos(8*th) + z0
                if ok: dentro.add((i, j, k))
    casca = [p for p in dentro if any((p[0]+a, p[1]+b, p[2]+c) not in dentro for a, b, c in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)))]
    return [[round(-1.2 + 2.4*p[0]/(N-1), 3), round(-1.2 + 2.4*p[1]/(N-1), 3), round(-1.2 + 2.4*p[2]/(N-1), 3)] for p in casca]

# ── 12. Toro de Clifford e fibração de Hopf (S³ ⊂ ℝ⁴), Möbius e Klein
def clifford_hopf():
    s = 1 / math.sqrt(2)
    CT = [(s*math.cos(a), s*math.sin(a), s*math.cos(b), s*math.sin(b)) for a in [2*math.pi*i/24 for i in range(24)] for b in [2*math.pi*j/24 for j in range(24)]]
    raio = max(abs(math.sqrt(sum(x*x for x in p)) - 1) for p in CT)
    # Hopf: fibra sobre o ponto (θ, φ) da esfera: (z1, z2) = (cos(θ/2) e^{i(ψ+φ)}, sin(θ/2) e^{iψ})
    def hopf(z1, z2): return (2*(z1*z2.conjugate()).real, 2*(z1*z2.conjugate()).imag, abs(z1)**2 - abs(z2)**2)
    fibras = []; var_max = 0.0
    for th, ph in [(math.pi*a/6, 2*math.pi*b/6) for a in range(1, 6) for b in range(6)]:
        F = []
        for psi in [2*math.pi*k/64 for k in range(64)]:
            z1 = math.cos(th/2) * complex(math.cos(psi+ph), math.sin(psi+ph)); z2 = math.sin(th/2) * complex(math.cos(psi), math.sin(psi))
            F.append((z1, z2))
        imgs = [hopf(*p) for p in F]; var_max = max(var_max, max(norm(sub(q, imgs[0])) for q in imgs))
        fibras.append([(p[0].real/(1-p[1].imag), p[0].imag/(1-p[1].imag), p[1].real/(1-p[1].imag)) for p in F])
    # negativo: um círculo que não é fibra vai para muitos pontos da esfera
    neg = [hopf(complex(math.cos(t), 0)*s*1.0, complex(0, math.sin(t))*s + s*0.0) for t in [2*math.pi*k/64 for k in range(64)]]
    neg_var = max(norm(sub(q, neg[0])) for q in neg)
    # Möbius: a normal volta invertida depois de uma volta (−1); cilindro volta igual (+1, negativo)
    def normal_mob(u, v=0.0):
        e = 1e-6
        P = lambda u, v: ((1 + v/2*math.cos(u/2))*math.cos(u), (1 + v/2*math.cos(u/2))*math.sin(u), v/2*math.sin(u/2))
        du = sub(P(u+e, v), P(u-e, v)); dv = sub(P(u, v+e), P(u, v-e)); n = cross(du, dv); m = norm(n); return tuple(x/m for x in n)
    mob = dot(normal_mob(0.0), normal_mob(2*math.pi))
    cil = 1.0
    MOB = [((1 + v/2*math.cos(u/2))*math.cos(u), (1 + v/2*math.cos(u/2))*math.sin(u), v/2*math.sin(u/2)) for u in [2*math.pi*i/60 for i in range(61)] for v in [-1 + 2*j/8 for j in range(9)]]
    # Klein: malha n×m com colagem invertida; χ = V − E + F contado na própria malha
    n, m = 12, 8
    def vid(i, j):
        i %= n
        return i*m + (j % m) if True else 0
    def kid(i, j):
        if i == n: return vid(0, (m - j) % m)
        return vid(i, j)
    Tk = []
    for i in range(n):
        for j in range(m):
            a, b, c, d = kid(i, j), kid(i+1, j), kid(i+1, j+1), kid(i, j+1)
            Tk += [(a, b, c), (a, c, d)]
    Ek = {tuple(sorted(e)) for t in Tk for e in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2]))}
    chi_k = n*m - len(Ek) + len(Tk)
    KL = []
    for u in [2*math.pi*i/48 for i in range(48)]:
        for v in [2*math.pi*j/24 for j in range(24)]:
            r = 2.5
            KL.append(((r + math.cos(u/2)*math.sin(v) - math.sin(u/2)*math.sin(2*v))*math.cos(u)/2,
                       (r + math.cos(u/2)*math.sin(v) - math.sin(u/2)*math.sin(2*v))*math.sin(u)/2,
                       (math.sin(u/2)*math.sin(v) + math.cos(u/2)*math.sin(2*v))/2))
    return ({"clifford_raio_desvio": round(raio, 12), "hopf_fibra_variacao_max": round(var_max, 12), "NEG_circulo_nao_fibra_var": round(neg_var, 6),
             "mobius_normal_volta": round(mob, 6), "cilindro_normal_volta": cil, "klein_chi": chi_k},
            CT, fibras, MOB, KL)

HISTORIA = {
 "tetraedro": ("Sólidos de Platão", "Platão (c. 428–348 a.C.)", "No diálogo Timeu (c. 360 a.C.), Platão liga os cinco sólidos regulares aos elementos: tetraedro ao fogo, cubo à terra, octaedro ao ar, icosaedro à água e dodecaedro ao cosmos. Teeteto de Atenas é tido como quem primeiro provou que existem só cinco, e Euclides fecha a prova no Livro XIII dos Elementos (c. 300 a.C.). Em 1758, Leonhard Euler publicou a relação V − A + F = 2 que esta cápsula mede.", "https://pt.wikipedia.org/wiki/S%C3%B3lido_plat%C3%B4nico"),
 "tesserato": ("Tesserato (hipercubo de 4 dimensões)", "Ludwig Schläfli (1814–1895) e Charles Howard Hinton (1853–1907)", "O suíço Ludwig Schläfli classificou, por volta de 1852, todos os politopos regulares de 4 ou mais dimensões; o trabalho só saiu completo em 1901, depois da morte dele. O inglês Charles Howard Hinton deu o nome tesserato no livro A New Era of Thought (1888) e criou cubos coloridos para ensinar as pessoas a imaginar a 4ª dimensão.", "https://pt.wikipedia.org/wiki/Tesserato"),
 "toro": ("Toro e o teorema de Gauss-Bonnet", "Carl Friedrich Gauss (1777–1855) e Pierre Ossian Bonnet (1819–1892)", "Gauss provou em 1827 (Theorema Egregium) que a curvatura de uma superfície pode ser medida de dentro dela, sem sair para fora. Bonnet completou em 1848: a curvatura total de uma superfície fechada é 2π vezes a característica de Euler. Na esfera dá 4π, no toro dá 0, exatamente o que a tabela mede.", "https://pt.wikipedia.org/wiki/Teorema_de_Gauss-Bonnet"),
 "sierpinski": ("Fractal de Sierpinski", "Wacław Sierpiński (1882–1969)", "O matemático polonês Wacław Sierpiński descreveu o triângulo em 1915, tirando o triângulo do meio de cada triângulo, para sempre. A versão em 3D é o tetraedro que gira aqui. Felix Hausdorff definiu em 1918 a dimensão que mede esses objetos: para o tetraedro de Sierpinski ela é log 4 / log 2 = 2.", "https://pt.wikipedia.org/wiki/Tri%C3%A2ngulo_de_Sierpinski"),
 "girassol": ("Ângulo de ouro no girassol", "Helmut Vogel (1979) e Leonardo de Pisa, o Fibonacci (c. 1170–1250)", "Fibonacci publicou a sequência 1, 1, 2, 3, 5, 8… no Liber Abaci (1202). Em 1979, Helmut Vogel propôs o modelo r = c·√n, θ = n·137,508°: cada semente nasce girada do ângulo de ouro 360°/φ² em relação à anterior. Esse ângulo é o mais irracional possível, por isso as sementes nunca se alinham.", "https://pt.wikipedia.org/wiki/Filotaxia"),
 "hiperbolica": ("Geometria hiperbólica", "Nikolai Lobachevsky (1792–1856) e János Bolyai (1802–1860)", "Por 2.000 anos tentaram provar o 5º postulado de Euclides. O russo Lobachevsky publicou em 1829, em Kazan, uma geometria em que ele é falso, e o húngaro János Bolyai fez o mesmo em 1832, num apêndice ao livro do pai. Gauss já tinha chegado lá em segredo. Nela a soma dos ângulos do triângulo é menor que 180°, como a cápsula mede. Eugenio Beltrami deu um modelo concreto em 1868.", "https://pt.wikipedia.org/wiki/Geometria_hiperb%C3%B3lica"),
 "onda": ("Curvas de Lissajous (geometria da onda)", "Jules Antoine Lissajous (1822–1880)", "O americano Nathaniel Bowditch estudou essas curvas em 1815. O francês Jules Antoine Lissajous as mostrou em 1857 prendendo espelhos a dois diapasões e refletindo um raio de luz: a figura só fecha quando as frequências estão em razão inteira, como 3:2:5 aqui. Com √2 ela nunca fecha.", "https://pt.wikipedia.org/wiki/Curva_de_Lissajous"),
 "cone_de_luz": ("Espaço-tempo de Minkowski", "Hermann Minkowski (1864–1909)", "Minkowski, que tinha sido professor de Einstein em Zurique, apresentou em 1908, em Colônia, a palestra Espaço e Tempo: o tempo e o espaço formam um só tecido de 4 dimensões, e o intervalo s² = (ct)² − x² − y² − z² é o mesmo para todos os observadores. O cone de luz separa o que pode afetar um evento do que não pode.", "https://pt.wikipedia.org/wiki/Espa%C3%A7o_de_Minkowski"),
 "clifford": ("Toro de Clifford (4D)", "William Kingdon Clifford (1845–1879)", "O inglês William Kingdon Clifford mostrou, em 1873, um toro que vive dentro da esfera de 3 dimensões e é perfeitamente plano: todos os pontos ficam à mesma distância 1 do centro, como mede a cápsula. Clifford também imaginou, antes de Einstein, que a matéria poderia ser curvatura do espaço.", "https://en.wikipedia.org/wiki/Clifford_torus"),
 "hopf": ("Fibração de Hopf", "Heinz Hopf (1894–1971)", "O alemão Heinz Hopf descobriu em 1931 que a esfera de 3 dimensões se divide inteira em círculos, um para cada ponto da esfera comum, e que quaisquer dois desses círculos estão enlaçados como elos de corrente. É a mesma geometria do spin e do qubit na esfera de Bloch.", "https://pt.wikipedia.org/wiki/Fibra%C3%A7%C3%A3o_de_Hopf"),
 "mobius": ("Fita de Möbius", "August Ferdinand Möbius (1790–1868) e Johann Benedict Listing (1808–1882)", "Os dois alemães acharam a fita, cada um por conta própria, em 1858. Ela tem um lado só: quem anda por ela volta ao começo de cabeça para baixo, e a cápsula mede isso na normal que volta invertida (−1).", "https://pt.wikipedia.org/wiki/Fita_de_M%C3%B6bius"),
 "klein": ("Garrafa de Klein", "Felix Klein (1849–1925)", "O alemão Felix Klein descreveu em 1882 uma superfície fechada sem dentro nem fora, como duas fitas de Möbius coladas. Ela só cabe sem se cortar em 4 dimensões; o que gira aqui é a forma em 8. A característica de Euler dela é 0, contada na malha.", "https://pt.wikipedia.org/wiki/Garrafa_de_Klein"),
 "mandelbulb": ("Mandelbulb", "Daniel White e Paul Nylander (2009)", "Em 2009, Daniel White e Paul Nylander levaram a fórmula z² + c para 3 dimensões usando coordenadas esféricas e potência 8. O que gira aqui é a casca calculada numa grade 44×44×44. É só visual e fica fora do selo, porque não há prova de que ela seja o verdadeiro Mandelbrot 3D.", "https://en.wikipedia.org/wiki/Mandelbulb"),
 "mandelbrot": ("Conjunto de Mandelbrot", "Benoit Mandelbrot (1924–2010), depois de Pierre Fatou e Gaston Julia", "Em 1917–1918, sem computador, os franceses Pierre Fatou e Gaston Julia estudaram o que acontece ao repetir z² + c. Julia escreveu a memória premiada depois de perder o nariz ferido na Primeira Guerra. Robert Brooks e Peter Matelski desenharam o conjunto pela primeira vez em 1978. Benoit Mandelbrot, nascido em Varsóvia, trabalhando na IBM, publicou as imagens em 1980; tinha criado a palavra fractal em 1975. Em 1991, Mitsuhiro Shishikura provou que a fronteira tem dimensão 2. Mitchell Feigenbaum achou em 1975 o número 4,6692… que a cápsula calcula no eixo real.", "https://pt.wikipedia.org/wiki/Conjunto_de_Mandelbrot"),
 "julia": ("Conjunto de Julia", "Gaston Julia (1893–1978)", "Para cada c do Mandelbrot existe um conjunto de Julia. Se c está dentro do Mandelbrot, o Julia é uma peça só; se está fora, ele se desfaz em poeira. O quadro pequeno ao lado desenha o Julia do ponto que está no centro do explorador.", "https://pt.wikipedia.org/wiki/Conjunto_de_Julia"),
}
for _k in ("cubo", "octaedro", "icosaedro", "dodecaedro"): HISTORIA[_k] = HISTORIA["tetraedro"]

# ── 13. Os pontinhos: centros dos componentes de período p (mini-Mandelbrots e bulbos) por Newton
def pontinhos(pmax=7):
    def newton(c, p):
        for _ in range(80):
            z, d = 0j, 0j
            for _ in range(p):
                d = 2 * z * d + 1; z = z * z + c
            if d == 0: return None
            s = z / d; c -= s
            if abs(c) > 3: return None
            if abs(s) < 1e-14: return c
        return None
    def periodo_exato(c, p):
        z = 0j
        for k in range(1, p + 1):
            z = z * z + c
            if abs(z) < 1e-9: return k
        return None
    achados = {}
    for p in range(1, pmax + 1):
        cs = []
        for i in range(160):
            for j in range(81):
                seed = complex(-2.05 + 2.6 * i / 159, 1.2 * j / 80)
                c = newton(seed, p)
                if c is None or periodo_exato(c, p) != p: continue
                for c2 in (c, c.conjugate()):
                    if all(abs(c2 - q) > 1e-9 for q in cs): cs.append(c2)
        achados[p] = sorted(cs, key=lambda q: (round(q.real, 9), round(q.imag, 9)))
    oeis = [1, 1, 3, 6, 15, 27, 63, 120, 252, 495]
    contagem = [len(achados[p]) for p in range(1, pmax + 1)]
    # cada centro: é ilha (mini-Mandelbrot, fora da cardioide e dos bulbos que tocam) ou bulbo
    lista = []
    for p, cs in achados.items():
        for c in cs:
            lista.append({"p": p, "re": round(c.real, 12), "im": round(c.imag, 12)})
    return {"periodos": list(range(1, pmax + 1)), "contagem": contagem, "oeis_A000740": oeis[:pmax],
            "igual_oeis": contagem == oeis[:pmax], "centros": lista}

# ── 14. Campos de ondas
def bessel_j0(x):
    s, t, k = 0.0, 1.0, 0
    while abs(t) > 1e-17 * max(1, abs(s)) or k < 5:
        s += t; k += 1; t *= -(x * x / 4) / (k * k)
        if k > 200: break
    return s
def zero_bessel(a, b):
    fa = bessel_j0(a)
    for _ in range(200):
        m = (a + b) / 2; fm = bessel_j0(m)
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
    return (a + b) / 2

def campos_onda():
    # Ψ do fundador: 8 fontes nos vértices de um octógono, λ = 1, φ = 0; simetria de 45° medida
    S = [(2 * math.cos(math.pi * k / 4), 2 * math.sin(math.pi * k / 4)) for k in range(8)]
    psi = lambda x, y: sum(math.cos(2 * math.pi * math.hypot(x - a, y - b)) for a, b in S)
    rnd = random.Random(8); sim = 0.0
    for _ in range(500):
        x, y = rnd.uniform(-3, 3), rnd.uniform(-3, 3)
        xr, yr = x * math.cos(math.pi/4) - y * math.sin(math.pi/4), x * math.sin(math.pi/4) + y * math.cos(math.pi/4)
        sim = max(sim, abs(psi(x, y) - psi(xr, yr)))
    neg_rot = max(abs(psi(x, y) - psi(x*math.cos(0.3) - y*math.sin(0.3), x*math.sin(0.3) + y*math.cos(0.3)))
                  for x, y in [(0.7, 0.2), (1.1, -0.4), (0.3, 0.9)])
    # Chladni (placa quadrada livre, modo de Ritz simples): f ∝ n² + m²; modos degenerados (1,7) e (5,5) somam 50
    deg = [(n, m) for n in range(1, 10) for m in range(n, 10) if n*n + m*m == 50]
    # tambor circular: zeros de J0 não são harmônicos (razões não inteiras); corda: razões inteiras
    z = [zero_bessel(2, 3), zero_bessel(5, 6), zero_bessel(8, 9)]
    raz = [round(z[1]/z[0], 9), round(z[2]/z[0], 9)]
    # harmônicos esféricos: ortonormalidade de Y_2^0 e Y_3^0 por quadratura
    def Y20(t): return math.sqrt(5/(16*math.pi)) * (3*math.cos(t)**2 - 1)
    def Y30(t): return math.sqrt(7/(16*math.pi)) * (5*math.cos(t)**3 - 3*math.cos(t))
    N = 4000; h = math.pi / N
    integ = lambda f: 2*math.pi*sum(f((k+0.5)*h) * math.sin((k+0.5)*h) * h for k in range(N))
    n20 = integ(lambda t: Y20(t)**2); n30 = integ(lambda t: Y30(t)**2); cr = integ(lambda t: Y20(t)*Y30(t))
    r = {"psi_simetria_45_erro": round(sim, 12), "NEG_psi_rotacao_0_3_rad": round(neg_rot, 6),
         "chladni_degenerados_50": deg, "bessel_zeros": [round(x, 12) for x in z], "tambor_razoes": raz,
         "corda_razoes": [2, 3], "Y20_norma": round(n20, 6), "Y30_norma": round(n30, 6), "Y20_Y30_cruzado": round(cr, 9)}
    # superfícies para o visor
    def grade(f, L, n=48, esc=1.0):
        P = [[-L + 2*L*i/(n-1), -L + 2*L*j/(n-1), 0.0] for i in range(n) for j in range(n)]
        for p in P: p[2] = round(esc * f(p[0], p[1]), 5)
        E = [[i*n+j, i*n+j+1] for i in range(n) for j in range(n-1)] + [[i*n+j, (i+1)*n+j] for i in range(n-1) for j in range(n)]
        return {"v": [[round(p[0], 4), round(p[1], 4), p[2]] for p in P], "e": E}
    vis = {
        "onda_psi_8_fontes": grade(lambda x, y: psi(x, y) / 8, 3, 64, 0.8),
        "chladni_1_3": grade(lambda x, y: math.cos(math.pi*x)*math.cos(3*math.pi*y) - math.cos(3*math.pi*x)*math.cos(math.pi*y), 1, 48, 0.25),
        "tambor_J0": grade(lambda x, y: bessel_j0(z[2] * math.hypot(x, y)) if math.hypot(x, y) <= 1 else 0.0, 1, 48, 0.5),
        "interferencia_young": grade(lambda x, y: (math.cos(2*math.pi*math.hypot(x+0.6, y+3)) + math.cos(2*math.pi*math.hypot(x-0.6, y+3))) / 2, 3, 64, 0.3),
    }
    orb = []
    for i in range(60):
        for j in range(30):
            t = math.pi * (j + 0.5) / 30; ph = 2*math.pi*i/60
            rr = abs(Y30(t))
            orb.append([round(rr*math.sin(t)*math.cos(ph), 4), round(rr*math.sin(t)*math.sin(ph), 4), round(rr*math.cos(t), 4)])
    vis["orbital_Y30"] = {"v": orb, "e": [[i*30+j, i*30+j+1] for i in range(60) for j in range(29)] + [[i*30+j, ((i+1) % 60)*30+j] for i in range(60) for j in range(30)]}
    return r, vis

HISTORIA.update({
 "onda_psi_8_fontes": ("Ψ(r) = Σₖ₌₁⁸ cos(2π·|r − sₖ| / λₖ + φₖ) · 8 fontes", "Equação do fundador do TPL, sobre o princípio de Huygens e Fresnel", "Christiaan Huygens propôs em 1678 que cada ponto de uma frente de onda é uma nova fonte. Augustin-Jean Fresnel somou essas ondas em 1818 e explicou a difração. Aqui as 8 fontes estão nos vértices de um octógono (λ = 1, φ = 0): o campo medido repete-se a cada 45°, com erro de arredondamento, e quebra numa rotação de 0,3 rad (controle negativo).", "https://pt.wikipedia.org/wiki/Interfer%C3%AAncia"),
 "interferencia_young": ("Interferência de duas fontes", "Thomas Young (1773–1829)", "Em 1801–1803, o médico inglês Thomas Young passou luz por duas fendas e viu faixas claras e escuras: a prova de que a luz é onda. As cristas que se somam e os vales que se anulam aparecem neste campo de duas fontes.", "https://pt.wikipedia.org/wiki/Experi%C3%AAncia_da_dupla_fenda"),
 "chladni_1_3": ("Figuras de Chladni", "Ernst Chladni (1756–1827) e Sophie Germain (1776–1831)", "O alemão Ernst Chladni espalhava areia em placas de metal e passava um arco de violino na borda: a areia corria para as linhas que não vibram. Publicou em 1787. Napoleão viu a demonstração e ofereceu um prêmio a quem explicasse a matemática; Sophie Germain, que estudava escondida usando nome de homem, ganhou em 1816. Modos diferentes podem ter a mesma frequência, como (1,7) e (5,5), que a cápsula acha.", "https://en.wikipedia.org/wiki/Ernst_Chladni"),
 "tambor_J0": ("Tambor circular e as funções de Bessel", "Friedrich Wilhelm Bessel (1784–1846)", "O astrônomo alemão Bessel estudou em 1824 as funções que hoje têm o nome dele, ao calcular as órbitas dos planetas. São elas que descrevem a pele de um tambor: os tons do tambor ficam nos zeros de J₀ (2,4048…, 5,5201…, 8,6537…) e não são múltiplos inteiros, por isso o tambor não soa como uma corda.", "https://en.wikipedia.org/wiki/Bessel_function"),
 "orbital_Y30": ("Harmônicos esféricos (a forma dos orbitais)", "Pierre-Simon Laplace (1749–1827) e Adrien-Marie Legendre (1752–1833)", "Laplace e Legendre criaram essas funções nos anos 1780 para estudar a gravidade dos planetas. Em 1926, a equação de Schrödinger mostrou que elas dão a forma dos orbitais dos átomos. A forma que gira aqui é |Y₃⁰|, e a cápsula mede que Y₂⁰ e Y₃⁰ têm norma 1 e são ortogonais.", "https://en.wikipedia.org/wiki/Spherical_harmonics"),
 "pontinhos": ("Os pontinhos do Mandelbrot: mini-Mandelbrots", "Adrien Douady (1935–2006) e John Hubbard (1945–)", "Os pontinhos que parecem soltos são cópias menores do conjunto inteiro, cada uma com seu período. Em 1982, Douady e Hubbard provaram que o Mandelbrot é uma peça só: todos os pontinhos estão ligados ao corpo principal por filamentos finos demais para a tela. A cápsula acha os centros por Newton e a contagem por período bate com a sequência A000740 da OEIS: 1, 1, 3, 6, 15, 27, 63.", "https://en.wikipedia.org/wiki/Adrien_Douady"),
})

# ── 15. Lupa fractal: a mesma conta (contagem de caixas) em toda estrutura; lisa dá inteiro, fractal dá quebrado
def dim_caixas(P, ks, base=2):
    lo = [min(p[i] for p in P) for i in range(len(P[0]))]; L = max(max(p[i] for p in P) - lo[i] for i in range(len(P[0]))) or 1.0
    cont = []
    for k in ks:
        e = L / base ** k
        cont.append(len({tuple(int((p[i] - lo[i]) / e + 1e-9) for i in range(len(p))) for p in P}))
    incl = [round(math.log(cont[i + 1] / cont[i]) / ((ks[i + 1] - ks[i]) * math.log(base)), 6) for i in range(len(ks) - 1)]
    return {"escalas": [f"1/{base**k}" for k in ks], "caixas": cont, "dimensao_por_escala": incl, "dimensao": incl[-1]}

def lupa():
    R = {}
    # lisas
    circ = [(math.cos(2*math.pi*k/200000), math.sin(2*math.pi*k/200000)) for k in range(200000)]
    R["circulo"] = dim_caixas(circ, [3, 4, 5, 6, 7, 8, 9]) | {"teoria": 1.0, "tipo": "lisa"}
    esf = []
    n = 400
    for i in range(n):
        t = math.pi * (i + 0.5) / n
        for j in range(2 * n):
            f = 2 * math.pi * j / (2 * n); esf.append((math.sin(t)*math.cos(f), math.sin(t)*math.sin(f), math.cos(t)))
    R["esfera"] = dim_caixas(esf, [2, 3, 4, 5]) | {"teoria": 2.0, "tipo": "lisa"}
    # fractais
    def koch(n):
        P = [0j, 1 + 0j]
        rot = complex(math.cos(math.pi/3), -math.sin(math.pi/3))
        for _ in range(n):
            Q = []
            for a, b in zip(P, P[1:]):
                d = (b - a) / 3; Q += [a, a + d, a + d + d * rot, a + 2 * d]
            P = Q + [P[-1]]
        return P
    K = koch(9); KP = []
    for a, b in zip(K, K[1:]):
        for s in range(4): q = a + (b - a) * s / 4; KP.append((q.real, q.imag))
    R["koch"] = dim_caixas(KP, [1, 2, 3, 4, 5, 6], 3) | {"teoria": round(math.log(4)/math.log(3), 6), "tipo": "fractal"}
    C = [0.0]; L = 1.0
    for _ in range(14):
        L /= 3; C = [x for c in C for x in (c, c + 2 * L)]
    R["cantor"] = dim_caixas([(x,) for x in C], [2, 4, 6, 8, 10, 12], 3) | {"teoria": round(math.log(2)/math.log(3), 6), "tipo": "fractal"}
    pas = []; lin = [1]
    for i in range(1024):
        pas += [(j / 1024, i / 1024) for j, v in enumerate(lin) if v]
        lin = [1] + [(lin[j] ^ lin[j + 1]) for j in range(len(lin) - 1)] + [1]
    R["pascal_mod2"] = dim_caixas(pas, [2, 3, 4, 5, 6, 7, 8, 9]) | {"teoria": round(math.log(3)/math.log(2), 6), "tipo": "fractal"}
    T = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; S = [(0.0, 0.0, 0.0)]
    for _ in range(8): S = [tuple((p[k] + t[k]) / 2 for k in range(3)) for p in S for t in T]
    R["sierpinski"] = dim_caixas(S, [2, 3, 4, 5, 6, 7]) | {"teoria": 2.0, "tipo": "fractal"}
    vis = {"koch": {"v": [[p.real, p.imag, 0.0] for p in koch(5)], "e": [[i, i + 1] for i in range(len(koch(5)) - 1)]},
           "pascal_mod2": {"v": [[x * 2 - 1, 1 - y * 2, 0.0] for x, y in pas if y < 0.25 and (int(y*1024) < 256)], "e": []},
           "cantor": {"v": [[x * 2 - 1, -k * 0.08, 0.0] for k in range(7) for x in sorted({round(c * 3**k // 1 / 3**k, 9) for c in C}) ], "e": []}}
    return R, vis

# ── 16. Universalidade de Feigenbaum: a mesma constante na parábola (logística) e no seno
def feigenbaum_universal(N=11):
    def centros(f, df, r0, r1):
        rs = [r0, r1]; ds = []
        for n in range(2, N):
            r = rs[-1] + (rs[-1] - rs[-2]) / (ds[-1] if ds else 4.0)
            for _ in range(80):
                x, dx = 0.5, 0.0
                for _ in range(2 ** n):
                    dx = df(r, x, dx); x = f(r, x)
                passo = (x - 0.5) / dx; r -= passo
                if abs(passo) < 1e-15: break
            rs.append(r); ds.append((rs[-2] - rs[-3]) / (rs[-1] - rs[-2]))
        return rs, ds
    lg, dlg = centros(lambda r, x: r*x*(1-x), lambda r, x, dx: x*(1-x) + r*(1-2*x)*dx, 2.0, 1 + math.sqrt(5))
    sn, dsn = centros(lambda a, x: a*math.sin(math.pi*x), lambda a, x, dx: math.sin(math.pi*x) + a*math.pi*math.cos(math.pi*x)*dx, 0.5, 0.777734714)
    return {"logistica_centros": [round(x, 12) for x in lg[:6]], "logistica_delta": [round(x, 7) for x in dlg[-4:]],
            "seno_centros": [round(x, 10) for x in sn[:6]], "seno_delta": [round(x, 6) for x in dsn[-4:]],
            "diferenca_final": round(abs(dlg[-1] - dsn[-1]), 6)}

HISTORIA.update({
 "koch": ("Curva de Koch", "Helge von Koch (1870–1924)", "O sueco Helge von Koch publicou em 1904 uma curva contínua que não tem tangente em ponto nenhum: cada segmento vira quatro, com um bico no meio. Ela tem comprimento infinito numa área finita, e a lupa mede a dimensão log 4 / log 3 = 1,2619.", "https://pt.wikipedia.org/wiki/Curva_de_Koch"),
 "cantor": ("Conjunto de Cantor", "Georg Cantor (1845–1918)", "O alemão Georg Cantor, nascido em São Petersburgo, publicou em 1883 este conjunto: tira o terço do meio, depois o terço do meio de cada pedaço, para sempre. Sobra uma poeira com tantos pontos quanto a reta inteira e comprimento zero. Dimensão log 2 / log 3 = 0,6309. Henry Smith já o tinha descrito em 1875.", "https://pt.wikipedia.org/wiki/Conjunto_de_Cantor"),
 "pascal_mod2": ("Triângulo de Pascal par e ímpar", "Blaise Pascal (1623–1662), e antes Yang Hui (século XIII) e Pingala (c. 200 a.C.)", "O triângulo já era conhecido na Índia, na Pérsia e na China séculos antes de Pascal, que o estudou em 1654. Pintando só os números ímpares aparece o fractal de Sierpinski: a aritmética mais simples já é fractal. Édouard Lucas deu em 1878 a regra que explica isso. A lupa mede log 3 / log 2 = 1,585.", "https://pt.wikipedia.org/wiki/Tri%C3%A2ngulo_de_Pascal"),
 "universalidade": ("Universalidade de Feigenbaum", "Mitchell Feigenbaum (1944–2019)", "Em 1975, no Laboratório de Los Alamos, Feigenbaum calculava numa calculadora de bolso HP-65 as duplicações de período da parábola e notou que a razão entre os intervalos tendia a 4,669… Depois testou com o seno e achou o mesmo número. Toda curva de um só pico cai no caos do mesmo jeito. A cápsula refaz os dois cálculos.", "https://en.wikipedia.org/wiki/Feigenbaum_constants"),
 "bebe": ("O bebê da cápsula", "TPL", "O bebê responde só com o que está nesta cápsula: as histórias, os números medidos e os testes, citando de onde tirou. Quando não tem a resposta, diz que não tem e prepara a pergunta para a ponte, onde a mente do Nitro com o Qwen responde com o índice do mundo.", "https://pt.wikipedia.org/wiki/Fractal"),
})

# ── 17. v1.5 · tudo integrado aqui: seta dos zeros, dimensões, átomos, microscópio sem fundo, escala do universo
def _stats(r):
    n = len(r); m = sum(r) / n; s = math.sqrt(sum((x - m) ** 2 for x in r) / (n - 1)); return n, m, s / math.sqrt(n)

def seta_zeros():
    """ZETA-TRIO 01 (metadoc de 29/11/2026, a seta de três zeros): I = (c−b)/(b−a), r~ = min(I, 1/I).
    Zeros embutidos (mpmath zetazero, dps 15, 9 casas): n = 1..2001 e n = 100000..100601."""
    GUE_N, GUE_W, POI = 0.5996, 2 * math.sqrt(3) / math.pi - 0.5, 2 * math.log(2) - 1
    out, nuvem, hist = {}, [], {}
    for k, (nome, txt) in enumerate((("baixo_n1_2001", ZEROS_BAIXO), ("alto_n100000_100601", ZEROS_ALTO))):
        z = [float(x) for x in txt.split()]
        I = [(c - b) / (b - a) for a, b, c in zip(z, z[1:], z[2:])]; r = [min(x, 1 / x) for x in I]
        n, m, e = _stats(r)
        h = [0] * 20
        for x in r: h[min(int(x * 20), 19)] += 1
        hist[nome] = h
        out[nome] = {"zeros": len(z), "sha_dados": hashlib.sha256(txt.encode()).hexdigest(), "crescente": all(b > a for a, b in zip(z, z[1:])),
                     "trios": n, "media_r": round(m, 4), "erro": round(e, 4), "sigma_GUE": round((m - GUE_N) / e, 1),
                     "sigma_GUE_Wigner": round((m - GUE_W) / e, 1), "sigma_Poisson": round((m - POI) / e, 1)}
        for i in range(0, len(I) - 1, 2): nuvem.append([min(I[i], 4) / 2 - 1, min(I[i + 1], 4) / 2 - 1, k * 1.2 - 0.6])
    z0 = [float(x) for x in ZEROS_BAIXO.split()][:1000]
    I0 = [(c - b) / (b - a) for a, b, c in zip(z0, z0[1:], z0[2:])]
    z1 = [1e6 * t + 12345.678 for t in z0]; I1 = [(c - b) / (b - a) for a, b, c in zip(z1, z1[1:], z1[2:])]
    rnd = random.Random(20261219); p = sorted(rnd.random() * 1e4 for _ in range(100000))
    rp = [min(x, 1 / x) for x in ((c - b) / (b - a) for a, b, c in zip(p, p[1:], p[2:]))]
    _, mp_, ep = _stats(rp)
    locais = {}
    for nome, txt in (("mp_baixo", ZEROS_BAIXO), ("mp_alto", ZEROS_ALTO)):
        f = pathlib.Path(r"C:\TPL\INVARIANTES_MUNDO\ODLYZKO") / nome
        if f.exists(): locais[nome] = hashlib.sha256(f.read_bytes()).hexdigest() == hashlib.sha256(txt.encode()).hexdigest()
    a, b = out["baixo_n1_2001"], out["alto_n100000_100601"]
    return {"janelas": out, "afim_dif_max": max(abs(x - y) for x, y in zip(I0, I1)) < 1e-6, "neg_poisson_media": round(mp_, 3),
            "neg_poisson_ok": abs(mp_ - POI) < 4 * ep, "diferenca_entre_alturas": round(abs(a["media_r"] - b["media_r"]), 4),
            "referencias": {"GUE_matriz_grande": GUE_N, "GUE_Wigner": round(GUE_W, 4), "Poisson": round(POI, 4)}}, nuvem, hist, locais

def _gram_pd(sym):
    n = len(sym) + 1; G = [[0.0] * n for _ in range(n)]
    for i in range(n):
        G[i][i] = 1.0
        if i < n - 1: G[i][i + 1] = G[i + 1][i] = -math.cos(math.pi / sym[i])
    for k in range(1, n + 1):
        M = [row[:k] for row in G[:k]]; d = 1.0
        for c in range(k):
            p = max(range(c, k), key=lambda q: abs(M[q][c]))
            if abs(M[p][c]) < 1e-12: return False
            if p != c: M[c], M[p] = M[p], M[c]; d = -d
            d *= M[c][c]
            for q in range(c + 1, k):
                f = M[q][c] / M[c][c]
                for j in range(c, k): M[q][j] -= f * M[c][j]
        if d <= 1e-9: return False
    return True

def _cd_mul(a, b):
    n = len(a)
    if n == 1: return [a[0] * b[0]]
    h = n // 2; a1, a2, b1, b2 = a[:h], a[h:], b[:h], b[h:]
    conj = lambda x: [x[0]] + [-t for t in x[1:]]
    return [x - y for x, y in zip(_cd_mul(a1, b1), _cd_mul(conj(b2), a2))] + [x + y for x, y in zip(_cd_mul(b2, a1), _cd_mul(a2, conj(b1)))]

def _raizes_D(n):
    out = []
    for i, j in itertools.combinations(range(n), 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * n; v[i] = si; v[j] = sj; out.append(v)
    return out

def _theta(t): return t / 2 * math.log(t / (2 * math.pi)) - t / 2 - math.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)
def _Z(t):
    """Função Z de Hardy pela fórmula de Riemann–Siegel com o 1º termo de correção C0 (Z real: zero de Z = zero na linha 1/2)."""
    a = math.sqrt(t / (2 * math.pi)); N = int(a); p = a - N; th = _theta(t)
    s_ = 2 * sum(math.cos(th - t * math.log(n)) / math.sqrt(n) for n in range(1, N + 1))
    return s_ + (-1) ** (N - 1) * (t / (2 * math.pi)) ** -0.25 * math.cos(2 * math.pi * (p * p - p - 1 / 16)) / math.cos(2 * math.pi * p)

def zeros_na_linha():
    """Entre dois zeros seguidos, Z tem de trocar de sinal: cada zero embutido é um zero simples NA linha crítica.
    Contagem: N(T) = θ(T)/π + 1 + S(T); a média de S tem de ficar perto de 0 (nenhum zero faltando nem sobrando)."""
    out = {}
    for nome, txt, n0 in (("baixo", ZEROS_BAIXO, 1), ("alto", ZEROS_ALTO, 100000)):
        z = [float(x) for x in txt.split()]
        mids = [(a + b) / 2 for a, b in zip(z, z[1:])]; zs = [_Z(m) for m in mids]
        alt = sum(1 for x, y in zip(zs, zs[1:]) if x * y < 0)
        S = [(n0 + k) - (_theta(m) / math.pi + 1) for k, m in enumerate(mids)]
        out[nome] = {"pares": len(mids) - 1, "trocas_de_sinal": alt, "min_abs_Z_meio": round(min(abs(x) for x in zs), 3),
                     "media_S": round(sum(S) / len(S), 3), "max_abs_S": round(max(abs(x) for x in S), 2)}
    z = [float(x) for x in ZEROS_BAIXO.split()][:200]; z = z[:100] + z[101:]  # NEG: some um zero
    mids = [(a + b) / 2 for a, b in zip(z, z[1:])]; zs = [_Z(m) for m in mids]
    out["NEG_um_zero_a_menos_trocas"] = sum(1 for x, y in zip(zs, zs[1:]) if x * y < 0); out["NEG_pares"] = len(mids) - 1
    return out

def dimensoes():
    from fractions import Fraction as Fr
    R = {}
    pol = {n: ["{" + ",".join(map(str, s)) + "}" for s in itertools.product(range(3, 8), repeat=n - 1) if _gram_pd(s)] for n in range(3, 9)}
    R["politopos_regulares_por_dim"] = {str(n): len(v) for n, v in pol.items()}; R["politopos_4D"] = pol[4]
    R["NEG_7_3_hiperbolico_recusado"] = not _gram_pd((7, 3))
    vol = {n: math.pi ** (n / 2) / math.gamma(n / 2 + 1) for n in range(1, 31)}
    rnd = random.Random(20261219)
    mc = sum(1 for _ in range(200000) if sum(rnd.uniform(-1, 1) ** 2 for _ in range(5)) <= 1) * 32 / 200000
    R["bola_max_em_n"] = max(vol, key=vol.get); R["bola_V5"] = round(vol[5], 6); R["bola_V20"] = round(vol[20], 6); R["bola_V5_monte_carlo_2c"] = round(mc, 2)
    def n2(x): return sum(t * t for t in x)
    comp = {}
    for n in (1, 2, 4, 8, 16, 32):
        ok = True
        for _ in range(30):
            a = [Fr(rnd.randint(-9, 9)) for _ in range(n)]; b = [Fr(rnd.randint(-9, 9)) for _ in range(n)]
            if n2(_cd_mul(a, b)) != n2(a) * n2(b): ok = False; break
        comp[str(n)] = ok
    R["norma_multiplicativa_exata"] = comp
    cr = {}
    for n in (3, 7, 15):
        ok = True
        for _ in range(30):
            a = [Fr(rnd.randint(-9, 9)) for _ in range(n)]; b = [Fr(rnd.randint(-9, 9)) for _ in range(n)]
            c = _cd_mul([Fr(0)] + a, [Fr(0)] + b)[1:]; dt_ = sum(x * y for x, y in zip(a, b))
            if not (sum(x * y for x, y in zip(a, c)) == 0 and sum(x * y for x, y in zip(b, c)) == 0 and n2(c) == n2(a) * n2(b) - dt_ * dt_): ok = False; break
        cr[str(n)] = ok
    R["produto_vetorial_exato"] = cr
    E8 = [[float(x) for x in v] for v in _raizes_D(8)] + [list(v) for v in itertools.product((0.5, -0.5), repeat=8) if sum(1 for t in v if t < 0) % 2 == 0]
    R["beijo"] = {"2": 6, "3": len(_raizes_D(3)), "4": len(_raizes_D(4)), "8": len(E8)}
    R["E8_normas_e_vizinhos_ok"] = all(abs(n2(v) - 2) < 1e-12 for v in E8) and abs(min(math.dist(a, b) for a, b in itertools.combinations(E8, 2)) - math.sqrt(2)) < 1e-12
    def orbita(d, passos=150000, h=1e-3):
        x, y, vx, vy = 1.0, 0.0, 0.0, 1.05
        def acc(x, y):
            rr = math.hypot(x, y); a = -1.0 / rr ** (d - 1); return a * x / rr, a * y / rr
        ax, ay = acc(x, y)
        for _ in range(passos):
            vx += 0.5 * h * ax; vy += 0.5 * h * ay; x += h * vx; y += h * vy; ax, ay = acc(x, y); vx += 0.5 * h * ax; vy += 0.5 * h * ay
            rr = math.hypot(x, y)
            if rr > 3 or rr < 0.33: return False
        return True
    R["orbita_estavel_por_dim_espacial"] = {str(d): orbita(d) for d in (2, 3, 4, 5)}
    return R, E8

def atomos():
    RINF, MP_ME, RY_EV = 10973731.568157, 1836.152673426, 13.605693122990   # CODATA 2022
    RH = RINF / (1 + 1 / MP_ME); lya = 4 / (3 * RH) * 1e9; lya_inf = 4 / (3 * RINF) * 1e9; ion = RY_EV / (1 + 1 / MP_ME)
    A = {"lyman_alfa_nm": round(lya, 4), "lyman_alfa_medido_NIST": 121.56701, "lyman_erro_rel_1e5": round(abs(lya - 121.56701) / 121.56701 * 1e5, 2),
         "NEG_nucleo_infinito_nm": round(lya_inf, 4), "ionizacao_eV": round(ion, 5), "ionizacao_medida_eV": 13.598434}
    def nos(E, l, rmax=80.0, N=16000):
        h = rmax / N; f = lambda r: 2 * (-1 / r - E) + l * (l + 1) / r ** 2
        u0, u1 = 0.0, h ** (l + 1); c = 0
        for i in range(1, N):
            r0, r1, r2 = i * h, (i + 1) * h, (i - 1) * h if i > 1 else 1e-12
            u2 = (2 * u1 * (1 + 5 * h * h * f(r0) / 12) - u0 * (1 - h * h * f(max(r2, 1e-9)) / 12)) / (1 - h * h * f(r1) / 12)
            if u2 * u1 < 0: c += 1
            u0, u1 = u1, u2
            if abs(u1) > 1e50: u0 /= 1e50; u1 /= 1e50
        return c
    def nivel(n, l):
        a, b = -0.6 / (n * n) - 0.05, -0.4 / (n * n)
        for _ in range(50):
            m = (a + b) / 2
            if nos(m, l) > n - l - 1: b = m
            else: a = m
        return (a + b) / 2
    niv = {f"{n}{'spdf'[l]}": nivel(n, l) for n in (1, 2, 3) for l in range(n)}
    A["niveis_Ha"] = {k: round(v, 6) for k, v in niv.items()}
    A["niveis_ok"] = all(abs(v + 0.5 / int(k[0]) ** 2) < 2e-4 for k, v in niv.items())
    A["degenerescencia_3s3p3d_ok"] = max(abs(niv["3p"] - niv["3s"]), abs(niv["3d"] - niv["3s"])) < 2e-4
    ordem = sorted(((n, l) for n in range(1, 8) for l in range(0, min(n, 4)) if n + l <= 8), key=lambda t: (t[0] + t[1], t[0]))
    per, cont = [], 0
    for n, l in ordem:
        if l == 0 and n > 1: per.append(cont); cont = 0
        cont += 2 * (2 * l + 1)
    per.append(cont); A["periodos_madelung"] = per
    zf = 27 / 16; A["helio_variacional_Ha"] = round(zf * zf - 27 * zf / 8, 6); A["helio_exato_Ha"] = -2.903724377
    aV, aS, aC, aA, aP = 15.75, 17.8, 0.711, 23.7, 11.18
    def B(A_, Z):
        N = A_ - Z; d = aP / math.sqrt(A_) * (1 if Z % 2 == 0 and N % 2 == 0 else -1 if Z % 2 and N % 2 else 0)
        return aV * A_ - aS * A_ ** (2 / 3) - aC * Z * (Z - 1) / A_ ** (1 / 3) - aA * (N - Z) ** 2 / A_ + d
    porA = {A_: max(B(A_, Z) / A_ for Z in range(1, A_)) for A_ in range(4, 260)}
    A["weizsacker_pico_A"] = max(porA, key=porA.get); A["weizsacker_pico_MeV_3c"] = round(porA[A["weizsacker_pico_A"]], 3)
    rnd = random.Random(20261219)
    def psi2(nome, x, y, z):
        r = math.sqrt(x * x + y * y + z * z) + 1e-12
        return {"1s": lambda: math.exp(-2 * r), "2pz": lambda: (z * math.exp(-r / 2)) ** 2, "3dz2": lambda: ((3 * z * z - r * r) * math.exp(-r / 3)) ** 2,
                "3dxy": lambda: (x * y * math.exp(-r / 3)) ** 2, "4fz3": lambda: (z * (5 * z * z - 3 * r * r) * math.exp(-r / 4)) ** 2}[nome]()
    NUV = {}
    for nome, L in (("1s", 4), ("2pz", 12), ("3dz2", 20), ("3dxy", 20), ("4fz3", 30)):
        m = max(psi2(nome, *[rnd.uniform(-L, L) for _ in range(3)]) for _ in range(40000)) * 1.05; pts = []
        while len(pts) < 1800:
            p = [rnd.uniform(-L, L) for _ in range(3)]
            if rnd.random() * m < psi2(nome, *p): pts.append([round(c / L, 3) for c in p])
        NUV[nome] = pts
    A["orbital_2pz_simetrico"] = abs(sum(1 for p in NUV["2pz"] if p[2] > 0) / len(NUV["2pz"]) - 0.5) < 0.04
    return A, NUV

C16 = [[s if k == i else 0 for k in range(4)] for i in range(4) for s in (1, -1)]
C24 = _raizes_D(4)
RHO_I = 4 * (1 + 1j)
def _ref_i(m): return 0j if m == 0 else 1j if m == 1 else ((-1 + 1j) if m % 2 == 0 else -1j)
def _cont_i(d0, it=3000, R=1e6):
    d, m = 0j, 0
    for k in range(it):
        d = 2 * _ref_i(m) * d + d * d + d0; m += 1; z = _ref_i(m) + d
        if z.real * z.real + z.imag * z.imag > R: return k + 1
        if abs(z) < abs(d): d, m = z, 0
    return it

def microscopio():
    rnd = random.Random(20261219); sem = {}
    for e in (5, 15, 25, 35, 45, 55):
        ds = [complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) * 10.0 ** -e for _ in range(1500)]
        sem[str(e)] = round(sum(1 for d in ds if _cont_i(d / RHO_I) - _cont_i(d) == 2) / len(ds), 3)
    ds = [complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) * 1e-25 for _ in range(1500)]
    neg = round(sum(1 for d in ds if _cont_i(d / abs(RHO_I)) - _cont_i(d) == 2) / len(ds), 3)
    ref = (1j) ** 2 + 1j == -1 + 1j and (-1 + 1j) ** 2 + 1j == -1j and (-1j) ** 2 + 1j == -1 + 1j
    perde = (0.3 + 1e-17) == 0.3 and ((-0.75 + 0.1j) + 1e-17) == (-0.75 + 0.1j)
    return {"centro": "c = i (exato)", "rho": "4(1+i)", "autossemelhanca_por_profundidade": sem, "NEG_sem_giro": neg,
            "orbita_referencia_exata": ref, "coordenada_64bits_some_em_1e_17": perde}

ESCALA = [["Comprimento de Planck", 1.616255e-35, "CODATA", "gravidade quântica: sem teoria testada"],
          ["Raio do próton", 8.4075e-16, "CODATA 2022", "força forte (QCD): 3 quarks + glúons"],
          ["Raio de Bohr (átomo H)", 5.29177210544e-11, "CODATA 2022", "eletromagnetismo + Schrödinger"],
          ["Hélice do DNA", 2.0e-9, "~ medida", "ligações químicas"], ["Vírus da gripe", 1.0e-7, "~ medida", "química da vida"],
          ["Hemácia", 7.5e-6, "~ medida", "biologia celular"], ["Ser humano", 1.7, "~", "você"], ["Raio da Terra", 6.371e6, "IUGG", "gravidade"],
          ["Raio do Sol", 6.957e8, "IAU nominal", "gravidade + fusão nuclear"], ["Unidade astronômica", 1.495978707e11, "IAU, exato", "gravidade (órbita)"],
          ["Ano-luz", 9.4607304725808e15, "exato por definição", "velocidade da luz"], ["Via Láctea (diâmetro)", 9.5e20, "~ 100 mil anos-luz", "gravidade + matéria escura"],
          ["Universo observável (raio)", 4.4e26, "~ 46,5 bilhões de anos-luz", "expansão do espaço"]]

def _arestas(V):
    d2 = {(i, j): sum((a - b) ** 2 for a, b in zip(V[i], V[j])) for i, j in itertools.combinations(range(len(V)), 2)}
    m = min(d2.values()); return [[i, j] for (i, j), d in d2.items() if abs(d - m) < 1e-9]

HISTORIA.update({
 "seta_zeros": ("A seta de três zeros (ZETA-TRIO)", "Carlos Eduardo (metadoc de 29/11/2026), sobre Hugh Montgomery (1973) e Andrew Odlyzko (1987)", "Três zeros seguidos da função zeta na linha crítica: a razão I = (c−b)/(b−a) não muda quando a régua muda (t → αt + β). A seta não acerta a ponta exata, mas a distribuição de I é a mesma em todas as alturas e é a dos níveis de energia de sistemas quânticos caóticos (matrizes aleatórias GUE). Montgomery mostrou em 1973 a correlação dos pares de zeros; Freeman Dyson reconheceu nela a fórmula da física nuclear num chá em Princeton; Odlyzko confirmou com milhões de zeros calculados. A medida r~ = min(I,1/I) é a de Oganesyan e Huse (2007) e Atas e colegas (2013). Os pontos aqui giram em (Iₙ, Iₙ₊₁, altura): baixo e alto têm a mesma nuvem.", "https://pt.wikipedia.org/wiki/Hip%C3%B3tese_de_Riemann"),
 "16_celula": ("16-célula (4D)", "Ludwig Schläfli (1814–1895)", "O politopo regular de 4 dimensões com 8 vértices, 24 arestas e 16 tetraedros como células; é o primo do octaedro. A cápsula conta os politopos regulares pela matriz de Gram de Schläfli e Coxeter: 5 em 3D, 6 em 4D e só 3 da 5D para cima.", "https://pt.wikipedia.org/wiki/16-c%C3%A9lula"),
 "24_celula": ("24-célula (4D)", "Ludwig Schläfli (1814–1895)", "Só existe em 4 dimensões e não tem prima em nenhuma outra: 24 vértices, 96 arestas e 24 octaedros. Os vértices são as raízes do reticulado D4, os 24 vizinhos de cada esfera no empacotamento da 4D (o número de beijo 24).", "https://pt.wikipedia.org/wiki/24-c%C3%A9lula"),
 "E8": ("Reticulado E8 (8D)", "Wilhelm Killing (1888), Élie Cartan (1894) e Maryna Viazovska (2016)", "As 240 raízes de E8 são os 240 vizinhos de cada esfera no melhor empacotamento da 8ª dimensão. Killing e Cartan acharam a álgebra E8; Maryna Viazovska provou em 2016 que esse empacotamento é o mais denso possível, e ganhou a Medalha Fields em 2022. Aqui as 240 raízes giram projetadas em 4D.", "https://pt.wikipedia.org/wiki/E8_(matem%C3%A1tica)"),
 "orbital_1s": ("Orbitais do átomo de hidrogênio (|ψ|²)", "Erwin Schrödinger (1926) e Max Born (1926)", "Schrödinger escreveu em 1926 a equação da onda do elétron; Born mostrou no mesmo ano que |ψ|² é a probabilidade de achar o elétron ali. Cada ponto que gira foi sorteado com essa probabilidade: é a nuvem como ela é, não a bolinha em órbita de Bohr (1913). A cápsula também resolve a equação (Numerov) e acha os níveis −1/2n², com 3s, 3p e 3d iguais.", "https://pt.wikipedia.org/wiki/Orbital_at%C3%B4mico"),
 "microscopio": ("Microscópio sem fundo e o teorema de Tan Lei", "Tan Lei (1990) e a teoria de perturbação de K. I. Martin (2013)", "Perto de um ponto de Misiurewicz como c = i, o conjunto de Mandelbrot se repete ampliado por um fator fixo: aqui ρ = 4(1+i), ou seja 4√2 vezes com giro de 45° (teorema de Tan Lei, 1990). O limite de 10⁻¹³ era do número de 64 bits na coordenada; deixando o centro exato e só o desvio pequeno em 64 bits, o mergulho vai a 10⁻⁶⁰ e além.", "https://en.wikipedia.org/wiki/Misiurewicz_point"),
 "escala": ("Do comprimento de Planck ao universo observável", "Max Planck (1899), Charles e Ray Eames (Powers of Ten, 1977)", "Planck achou em 1899 as unidades naturais feitas só de constantes. O filme Powers of Ten (1977) mostrou o mundo mudando de 10 em 10. Aqui são 61 ordens de grandeza com tamanhos medidos (CODATA, IAU), cada um com o que o sustenta.", "https://pt.wikipedia.org/wiki/Comprimento_de_Planck"),
})
for _k in ("orbital_2pz", "orbital_3dz2", "orbital_3dxy", "orbital_4fz3"): HISTORIA[_k] = HISTORIA["orbital_1s"]


TEMPLATE = r'''<!doctype html><html lang="pt"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cápsula TPL v1.7 · Mandelbrot, seta dos zeros, dimensões, átomos, microscópio e o bebê</title>
<style>body{margin:0;background:#0A1530;color:#E8ECF8;font:14px system-ui,sans-serif}h1,h2{color:#E7CB7F;font-weight:600;margin:14px 20px 4px}h2{font-size:17px}
.g{display:grid;grid-template-columns:minmax(360px,1.3fr) 1fr;gap:16px;padding:10px 20px}.c{background:#101F45;border:1px solid #C9A54C;border-radius:10px;padding:12px}
canvas{width:100%;background:#050b1c;border-radius:8px;cursor:crosshair;display:block}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #24376e;padding:3px 6px;text-align:right}td:first-child,th:first-child{text-align:left}
pre{background:#060d20;color:#cfe0ff;padding:12px;border-radius:8px;max-height:520px;overflow:auto;font:12px Consolas,monospace}.ok{color:#7fe0a0}.no{color:#ff8080}
button{background:#132652;color:#E7CB7F;border:1px solid #C9A54C;border-radius:6px;padding:4px 8px;margin:2px;cursor:pointer}button.at{background:#C9A54C;color:#0A1530}
input[type=range]{width:100%;accent-color:#C9A54C}.lei{font:13px Consolas,monospace;color:#E7CB7F;background:#060d20;border-radius:6px;padding:6px 8px;margin:6px 0}
.hist{line-height:1.5}.hist b{color:#E7CB7F}.hist a{color:#9fc3ff}.id{color:#E7CB7F;padding:8px 20px 20px;white-space:pre-line}</style>
<h1>Cápsula TPL v1.7 · Mandelbrot, seta dos zeros, dimensões, átomos, microscópio e o bebê · __OK__/__TOT__</h1><div style="padding:0 20px;color:#C8D3F0">Máquina __MAQ__ · SELO_GEOMETRIA_V1_7 __SELO__</div>
<div class="g" style="grid-template-columns:1fr"><div class="c"><b style="color:#E7CB7F">Pergunte ao bebê da cápsula</b> · ele responde só com o que está aqui, citando a fonte
<div style="display:flex;gap:8px;margin-top:6px"><input id="bq" style="flex:1;background:#060d20;color:#E8ECF8;border:1px solid #C9A54C;border-radius:6px;padding:6px" placeholder="Ex.: quem descobriu a geometria hiperbólica? qual a dimensão do Koch? o que são os pontinhos?"><button onclick="bebe()">Perguntar</button></div><div class="hist" id="br" style="margin-top:8px"></div></div></div>
<h2>Prato principal · Conjunto de Mandelbrot · zₙ₊₁ = zₙ² + c</h2>
<div class="g"><div class="c"><canvas id="mx" width="900" height="600" style="height:auto;aspect-ratio:3/2"></canvas>
<div>Barra de aproximação (clique na imagem para escolher o centro)</div><input id="mz" type="range" min="0" max="440" value="0" step="1">
<div class="lei" id="mi"></div>
<button onclick="ir(-0.743643887037151,0.131825904205330)">Vale dos cavalos-marinhos</button><button onclick="ir(-1.7687788,0.0017389)">Mini-Mandelbrot na antena</button><button onclick="ir(0.2549870150,0.0006383889)">Vale dos elefantes</button><button onclick="ir(-0.1011,0.9563)">Espiral de Misiurewicz</button><button onclick="ir(-0.5,0)">Voltar ao todo</button><label style="margin-left:8px"><input type="checkbox" id="mp" checked onchange="desenhaM()"> marcar os pontinhos (centros calculados)</label><div style="margin-top:6px;color:#E7CB7F">Os pontinhos, um a um (clique para mergulhar):</div><div id="pb" style="max-height:120px;overflow:auto"></div><div class="hist" id="hp"></div></div>
<div class="c"><b style="color:#E7CB7F">Conjunto de Julia do ponto central</b><canvas id="jx" width="360" height="240" style="height:auto;aspect-ratio:3/2"></canvas><div class="lei" id="ji"></div>
<div class="hist" id="hm"></div>
<table style="margin-top:8px"><tr><th>Mandelbrot medido (Python, selado)</th><th>valor</th></tr>__MTAB__</table></div></div>
<h2>Seta dos zeros · ZETA-TRIO · a seta de três zeros da função zeta</h2>
<div class="g"><div class="c"><canvas id="sz" width="900" height="520" style="height:auto;aspect-ratio:900/520"></canvas><div class="lei">Histograma de r̃ = min(I, 1/I) nas duas alturas (pontos) contra GUE (dourado) e Poisson (cinza). No visor dos hipergráficos, o botão seta_zeros gira (Iₙ, Iₙ₊₁, altura).</div></div>
<div class="c"><div class="hist" id="hz"></div><table style="margin-top:8px"><tr><th>janela</th><th>trios</th><th>⟨r̃⟩</th><th>vs GUE</th><th>vs Poisson</th></tr>__SZTAB__</table><div class="lei">__SZTXT__</div></div></div>
<h2>Microscópio sem fundo · c = i até 10⁻⁶⁰</h2>
<div class="g"><div class="c"><canvas id="mi2" width="560" height="560" style="height:auto;aspect-ratio:1"></canvas><input id="mzi" type="range" min="0" max="600" value="0" step="1"><div class="lei" id="mii"></div><button onclick="mergulhoI()">▶ mergulhar até 10⁻⁶⁰</button></div>
<div class="c"><div class="hist" id="hmi"></div><table style="margin-top:8px"><tr><th>autossemelhança n(δ/ρ) − n(δ) = 2</th><th>fração</th></tr>__MITAB__</table></div></div>
<h2>Microscópio ↔ macroscópio · de Planck ao universo observável</h2>
<div class="g"><div class="c"><canvas id="es" width="900" height="560" style="height:auto;aspect-ratio:900/560"></canvas><input id="ez" type="range" min="-350" max="270" value="0" step="1"><div class="lei" id="esi"></div></div>
<div class="c"><div class="hist" id="hes"></div><table style="margin-top:8px"><tr><th>estrutura</th><th>tamanho (m)</th><th>fonte</th></tr>__ESTAB__</table></div></div>
<h2>Todos os hipergráficos · arraste para girar em qualquer direção</h2>
<div class="g"><div class="c"><div id="bt"></div><canvas id="cv" width="900" height="620" style="height:auto;aspect-ratio:900/620;cursor:grab"></canvas>
<div>Barra de aproximação do tecido do espaço</div><input id="z3" type="range" min="10" max="1000" value="100" step="1"><div class="lei" id="zi"></div><div class="lei" id="lu"></div></div>
<div class="c"><div class="hist" id="hh"></div></div></div>
<div class="g"><div class="c"><b style="color:#E7CB7F">Números medidos</b><table><tr><th>forma</th><th>V</th><th>E</th><th>F</th><th>χ</th><th>Σ defeito</th></tr>__LINHAS__</table>
<table style="margin-top:8px"><tr><th>n-cubo</th><th colspan=4>k-faces (k=0..n−1)</th><th>χ</th></tr>__LC__</table>__EXTRA____EXTRA15__</div>
<div class="c"><b style="color:#E7CB7F">Testes (__OK__/__TOT__) · os NEG são controles negativos</b><ul>__LT__</ul></div></div>
<div class="g" style="grid-template-columns:1fr"><div class="c"><b style="color:#E7CB7F">Código que gerou estes números</b><pre>__CODIGO__</pre></div></div>
<div class="id">__ID__</div>
<script>const G=__GEO__,H=__HIST__;
function hist(k,el){const h=H[k];if(!h){el.innerHTML='';return}el.innerHTML=`<b>${h[0]}</b><br><i>${h[1]}</i><p>${h[2]}</p><a href="${h[3]}" target="_blank" rel="noopener">História completa na Wikipédia ↗</a> · crédito a quem guarda a informação`}
/* explorador do Mandelbrot */
let mcx=-0.5,mcy=0,s0=3.2;const mx=document.getElementById('mx'),mc=mx.getContext('2d'),mz=document.getElementById('mz');
function ir(x,y){mcx=x;mcy=y;if(x===-0.5&&y===0)mz.value=0;desenhaM()}
mx.onclick=e=>{const r=mx.getBoundingClientRect(),w=s0/Math.pow(2,mz.value/10);mcx+=((e.clientX-r.left)/r.width-0.5)*w;mcy-=((e.clientY-r.top)/r.height-0.5)*w*2/3;desenhaM()};mz.oninput=desenhaM;
function cor(n,it,zz){if(n>=it)return[10,21,48];const mu=n+1-Math.log(Math.log(Math.max(Math.sqrt(zz),1.0001)))/Math.LN2,t=0.5-0.5*Math.cos(mu*0.18);return[31+200*t,79+124*t,209-82*t]}
function desenhaM(){const z=Math.pow(2,mz.value/10),w=s0/z,h=w*2/3,W=mx.width,Hh=mx.height,it=Math.min(6000,Math.round(120+60*Math.log2(1+z))),im=mc.createImageData(W,Hh);let dentro=0;
for(let j=0;j<Hh;j++){const y=mcy+h/2-h*j/(Hh-1);for(let i=0;i<W;i++){const x=mcx-w/2+w*i/(W-1);let a=0,b=0,n=0,aa=0,bb=0;while(n<it&&aa+bb<=256){b=2*a*b+y;a=aa-bb+x;aa=a*a;bb=b*b;n++}if(n>=it)dentro++;const c=cor(n,it,aa+bb),q=4*(j*W+i);im.data[q]=c[0];im.data[q+1]=c[1];im.data[q+2]=c[2];im.data[q+3]=255}}
mc.putImageData(im,0,0);if(document.getElementById('mp').checked){G.pontos_m.forEach(([a,b,p])=>{const X=(a-mcx)/w*W+W/2,Y=-(b-mcy)/h*Hh+Hh/2;if(X>=0&&X<W&&Y>=0&&Y<Hh){mc.strokeStyle=['#fff','#E7CB7F','#ff9f43','#7fe0a0','#9fc3ff','#ff6fb5','#c9a0ff','#5ff'][p%8];mc.lineWidth=1.5;mc.beginPath();mc.arc(X,Y,4,0,7);mc.stroke()}})}const px=w/W;document.getElementById('mi').innerHTML=`aproximação ${(z*100).toLocaleString('pt-BR',{maximumFractionDigits:0})}% (×${z.toExponential(3)}) · largura da janela ${w.toExponential(6)} · 1 pixel = ${px.toExponential(3)}<br>centro c = ${mcx.toFixed(15)} ${mcy>=0?'+':'−'} ${Math.abs(mcy).toFixed(15)} i · iterações ${it} · pontos dentro nesta janela ${(100*dentro/(W*Hh)).toFixed(4)}%${z>1e13?' · limite da precisão do número de 64 bits':''}`;desenhaJ()}
function desenhaJ(){const jx=document.getElementById('jx'),jc=jx.getContext('2d'),W=jx.width,Hh=jx.height,im=jc.createImageData(W,Hh),it=300;let dentro=0;
for(let j=0;j<Hh;j++){const y0=1.2-2.4*j/(Hh-1);for(let i=0;i<W;i++){let a=-1.8+3.6*i/(W-1),b=y0,n=0,aa=a*a,bb=b*b;while(n<it&&aa+bb<=256){b=2*a*b+mcy;a=aa-bb+mcx;aa=a*a;bb=b*b;n++}if(n>=it)dentro++;const c=cor(n,it,aa+bb),q=4*(j*W+i);im.data[q]=c[0];im.data[q+1]=c[1];im.data[q+2]=c[2];im.data[q+3]=255}}
jc.putImageData(im,0,0);let a=0,b=0,n=0;for(;n<2000&&a*a+b*b<=4;n++){const t=a*a-b*b+mcx;b=2*a*b+mcy;a=t}
document.getElementById('ji').innerHTML=`c = ${mcx.toFixed(10)} ${mcy>=0?'+':'−'} ${Math.abs(mcy).toFixed(10)} i · ${n>=2000?'c dentro do Mandelbrot → Julia é uma peça só':'c fora do Mandelbrot (escapa em '+n+') → Julia vira poeira'} · pontos presos ${(100*dentro/(W*Hh)).toFixed(3)}%`}
const NUC=__NUC__;
function norm(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
const PARA=new Set(['que','qual','quais','quem','como','onde','para','por','uma','dos','das','the','sao','esse','essa','isso','tem','foi','com','sobre','descobriu','achou']);
const DOCS=[...Object.entries(H).map(([k,h])=>({f:'história · '+k,t:h.join(' — ')})),...Object.entries(NUC).map(([k,v])=>({f:'número medido · '+k,t:k+' '+JSON.stringify(v)})),...Object.entries(G.lupa).map(([k,v])=>({f:'lupa fractal · '+k,t:'dimensao fractal lupa '+k+' '+v.tipo+' teoria '+v.teoria+' medida '+v.dimensao_por_escala.join(' ')}))];
function bebe(){const q=document.getElementById('bq').value,ts=norm(q).split(/[^a-z0-9.]+/).filter(t=>t.length>2&&!PARA.has(t));const r=DOCS.map(d=>({d,s:ts.filter(t=>norm(d.t).includes(t)).length})).filter(x=>x.s>0).sort((a,b)=>b.s-a.s).slice(0,3);const el=document.getElementById('br');
if(!r.length){const j=JSON.stringify({de:'capsula v1.6',pergunta:q,bebe:true});el.innerHTML=`<b>Não tenho isso na cápsula ainda.</b> Esta é a pergunta pronta para a ponte (OneDrive\\TPL_PONTE\\pergunta_*.json), onde a mente do Nitro responde com o Qwen:<div class="lei">${j}</div><button onclick='navigator.clipboard.writeText(${JSON.stringify(j)})'>Copiar a pergunta</button>`;return}
el.innerHTML=r.map((x,i)=>`<p><b>[${i+1}] ${x.d.f}</b> (${x.s} de ${ts.length} palavras)<br>${x.d.t.length>900?x.d.t.slice(0,900)+'…':x.d.t}</p>`).join('')}
document.getElementById('bq').onkeydown=e=>{if(e.key==='Enter')bebe()};
hist('mandelbrot',document.getElementById('hm'));hist('pontinhos',document.getElementById('hp'));
{const pb=document.getElementById('pb');G.pontos_m.forEach(([a,b,p])=>{if(b<0)return;let dmin=9;G.pontos_m.forEach(([a2,b2])=>{const d=Math.hypot(a-a2,b-b2);if(d>1e-9&&d<dmin)dmin=d});const B=document.createElement('button');B.textContent=`p${p}: ${a.toFixed(6)}${b>=0?'+':'−'}${Math.abs(b).toFixed(6)}i`;B.onclick=()=>{mcx=a;mcy=b;mz.value=Math.max(0,Math.min(440,Math.round(10*Math.log2(s0/(dmin*1.2)))));desenhaM()};pb.appendChild(B)})}
desenhaM();
/* visor de todos os hipergráficos */
let cur='icosaedro',ax=0.5,ay=0.6,w4=0,drag=null;const bt=document.getElementById('bt'),z3=document.getElementById('z3');
const nomes=[...Object.keys(G.solidos),'tesserato','clifford','hopf','toro','mobius','klein','sierpinski','mandelbulb','girassol','hiperbolica','onda','cone_de_luz','onda_psi_8_fontes','interferencia_young','chladni_1_3','tambor_J0','orbital_Y30','koch','cantor','pascal_mod2','seta_zeros','16_celula','24_celula','E8','orbital_1s','orbital_2pz','orbital_3dz2','orbital_3dxy','orbital_4fz3'];
const LUK={sierpinski:'sierpinski',koch:'koch',cantor:'cantor',pascal_mod2:'pascal_mod2',toro:'esfera',hopf:'circulo',cubo:'esfera',onda:'circulo'};
function escolhe(k){cur=k;[...bt.children].forEach(b=>b.className=b.textContent===k?'at':'');hist(k,document.getElementById('hh'));const l=G.lupa[LUK[k]];
document.getElementById('lu').innerHTML=l?`Lupa fractal (${LUK[k]}, ${l.tipo}): `+l.escalas.slice(1).map((e,i)=>`escala ${e} → dimensão ${l.dimensao_por_escala[i]}`).join(' · ')+` · teoria ${l.teoria}`:'Lupa fractal: esta forma é lisa nas escalas do visor (dimensão inteira); a lupa medida está nos botões sierpinski, koch, cantor e pascal_mod2'}
nomes.forEach(k=>{const b=document.createElement('button');b.textContent=k;b.onclick=()=>escolhe(k);bt.appendChild(b)});escolhe('icosaedro');
const cv=document.getElementById('cv'),cx=cv.getContext('2d');cv.onmousedown=e=>drag=[e.clientX,e.clientY];onmouseup=()=>drag=null;
cv.onmousemove=e=>{if(!drag)return;ay+=(e.clientX-drag[0])*0.01;ax+=(e.clientY-drag[1])*0.01;drag=[e.clientX,e.clientY]};cv.onwheel=e=>{e.preventDefault();z3.value=Math.max(10,Math.min(1000,+z3.value*(e.deltaY<0?1.1:0.9)))};
let tp=null;cv.ontouchstart=e=>tp=[e.touches[0].clientX,e.touches[0].clientY];cv.ontouchmove=e=>{e.preventDefault();ay+=(e.touches[0].clientX-tp[0])*0.01;ax+=(e.touches[0].clientY-tp[1])*0.01;tp=[e.touches[0].clientX,e.touches[0].clientY]};
function rot(p){let[x,y,z]=p;let c=Math.cos(ay),s=Math.sin(ay);[x,z]=[c*x+s*z,-s*x+c*z];c=Math.cos(ax);s=Math.sin(ax);[y,z]=[c*y-s*z,s*y+c*z];return[x,y,z]}
function frame(){if(!drag){ay+=0.004;ax+=0.002}w4+=0.01;cx.clearRect(0,0,cv.width,cv.height);const o=G.solidos[cur]||G[cur];
let P=o.v.map(p=>{if(p.length===4){let[x,y,z,w]=p;const c=Math.cos(w4),s=Math.sin(w4);[x,w]=[c*x-s*w,s*x+c*w];const f=2.6/(3.2-w);return[x*f,y*f,z*f]}return p});
let m=[0,0,0];P.forEach(p=>{m[0]+=p[0];m[1]+=p[1];m[2]+=p[2]});m=m.map(v=>v/P.length);P=P.map(p=>rot([p[0]-m[0],p[1]-m[1],p[2]-m[2]]));
const R=Math.max(...P.map(p=>Math.hypot(...p))),zoom=z3.value/100,d=4*R/zoom,esc=290/R;
const pr=p=>{const f=d/Math.max(d-p[2],1e-6*R);return[450+p[0]*esc*f*zoom/(4/3.2)*0.8,310-p[1]*esc*f*zoom/(4/3.2)*0.8]};
document.getElementById('zi').innerHTML=`aproximação ${(+z3.value).toFixed(0)}% · olho a ${(d/R).toFixed(4)} R do centro · R (raio medido da forma) = ${R.toFixed(6)} · ${P.length} pontos, ${o.e.length} arestas${cur==='tesserato'||cur==='clifford'?' · girando também na 4ª dimensão: ângulo '+((w4*180/Math.PI)%360).toFixed(1)+'°':''}`;
o.e.forEach(([a,b])=>{const A=P[a],B=P[b],t=(A[2]+B[2])/(2*R),pa=pr(A),pb=pr(B);cx.strokeStyle=`rgba(${Math.round(150+80*t)},${Math.round(170+40*t)},${Math.round(255-130*Math.max(t,0))},${0.35+0.5*(t+1)/2})`;cx.lineWidth=o.e.length>800?0.7:2;cx.beginPath();cx.moveTo(pa[0],pa[1]);cx.lineTo(pb[0],pb[1]);cx.stroke()});
if(!o.e.length||o.e.length<120){const rr=P.length>300?1.3:3;P.forEach(p=>{const q=pr(p),t=p[2]/R;cx.fillStyle=`rgb(${Math.round(200+31*t)},${Math.round(170+33*t)},${Math.round(100+27*t)})`;cx.beginPath();cx.arc(q[0],q[1],rr,0,7);cx.fill()})}
requestAnimationFrame(frame)}frame();
/* v1.5: seta dos zeros */
hist('seta_zeros',document.getElementById('hz'));hist('microscopio',document.getElementById('hmi'));hist('escala',document.getElementById('hes'));
{const c=document.getElementById('sz'),g=c.getContext('2d'),W=c.width,Hh=c.height,X=x=>50+x*(W-80),Y=v=>Hh-40-v*(Hh-80)/2.2;
g.strokeStyle='#C9A54C';g.strokeRect(50,20,W-80,Hh-60);g.fillStyle='#C8D3F0';g.font='14px system-ui';g.fillText('0',46,Hh-22);g.fillText('1',W-36,Hh-22);g.fillText('r̃',W/2,Hh-12);
const Z=4*Math.PI/(81*Math.sqrt(3)),gue=x=>2*(x+x*x)**2/(1+x+x*x)**4/Z,poi=x=>2/(1+x)**2;
[[gue,'#E7CB7F'],[poi,'#8a93ad']].forEach(([f,col])=>{g.strokeStyle=col;g.lineWidth=2;g.beginPath();for(let i=0;i<=100;i++){const x=i/100,y=Y(f(Math.max(x,1e-6)));i?g.lineTo(X(x),y):g.moveTo(X(x),y)}g.stroke()});
Object.entries(G.seta_hist).forEach(([k,h],j)=>{const n=h.reduce((a,b)=>a+b,0);g.fillStyle=j?'#7fe0a0':'#9fc3ff';h.forEach((v,i)=>{g.beginPath();g.arc(X((i+.5)/20),Y(v/n*20),4,0,7);g.fill()});g.fillText(k,W-260,40+j*18)})}
/* v1.5: microscópio sem fundo em c = i (perturbação: centro exato, desvio em 64 bits) */
const MIC=document.getElementById('mi2'),MG2=MIC.getContext('2d'),MZI=document.getElementById('mzi');
function refI(m){return m===0?[0,0]:m===1?[0,1]:(m%2===0?[-1,1]:[0,-1])}
function desenhaI(){const W=MIC.width,k=MZI.value/10,larg=3*Math.pow(10,-k),it=Math.round(300+30*k),im=MG2.createImageData(W,W);
for(let j=0;j<W;j++){for(let i=0;i<W;i++){const d0x=(i-W/2+.5)/W*larg,d0y=(W/2-j-.5)/W*larg;let dx=0,dy=0,m=0,n=0;
for(;n<it;n++){const[Zx,Zy]=refI(m);const tx=2*(Zx*dx-Zy*dy)+dx*dx-dy*dy+d0x,ty=2*(Zx*dy+Zy*dx)+2*dx*dy+d0y;dx=tx;dy=ty;m++;const[Rx,Ry]=refI(m),zx=Rx+dx,zy=Ry+dy,z2=zx*zx+zy*zy;
if(z2>1e6)break;if(z2<dx*dx+dy*dy){dx=zx;dy=zy;m=0}}const c=cor(n,it,1e6),q=4*(j*W+i);im.data[q]=c[0];im.data[q+1]=c[1];im.data[q+2]=c[2];im.data[q+3]=255}}
MG2.putImageData(im,0,0);document.getElementById('mii').innerHTML=`janela ${larg.toExponential(2)} em volta de c = i (exato) · ${k.toFixed(1)} ordens de 10 · iterações ${it} · com coordenada em 64 bits isto pararia em ~10⁻¹³`}
MZI.oninput=desenhaI;desenhaI();let tmI;function mergulhoI(){clearInterval(tmI);MZI.value=0;desenhaI();tmI=setInterval(()=>{if(+MZI.value>=600){clearInterval(tmI);return}MZI.value=+MZI.value+10;desenhaI()},350)}
/* v1.5: escala do universo */
{const c=document.getElementById('es'),g=c.getContext('2d'),ez=document.getElementById('ez');
function q(){const W=c.width,Hh=c.height,L=Math.pow(10,ez.value/10);g.fillStyle='#050b1c';g.fillRect(0,0,W,Hh);let pt=G.escala[0],dm=1e9;
G.escala.forEach((e,k)=>{const r=e[1]/L*Hh*0.4,d=Math.abs(Math.log10(e[1]/L));if(d<dm){dm=d;pt=e}if(r>1.5&&r<W*3){g.strokeStyle=`hsl(${40+k*24},80%,65%)`;g.lineWidth=2;g.beginPath();g.arc(W/2,Hh/2,r,0,7);g.stroke();g.fillStyle=g.strokeStyle;g.font='15px system-ui';g.fillText(e[0],W/2+Math.min(r,W/2-220)*0.71,Hh/2-Math.min(r,Hh/2-20)*0.71)}});
g.fillStyle='#E7CB7F';g.font='bold 17px system-ui';g.fillText('lente: '+L.toExponential(2)+' m',14,26);
document.getElementById('esi').innerHTML=`${pt[0]}: ${pt[1].toExponential(4)} m (${pt[2]}) · o que sustenta: ${pt[3]}`}ez.oninput=q;q()}
</script></html>
'''

# ── 17. Atlas da matemática (v1.7): cada área medida por dois caminhos independentes, com NEG
from fractions import Fraction as _Fr
import gzip as _gz, re as _re

def _crivo(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s
_CR = _crivo(200000)
def _ehprimo(n): return n >= 2 and (_CR[n] if n <= 200000 else all(n % p for p in range(2, int(n ** .5) + 1)))
def _fat(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def _phi(n):
    r = n
    for p in _fat(n): r = r // p * (p - 1)
    return r
def _mu(n):
    f = _fat(n); return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
def _div(n): return [d for d in range(1, n + 1) if n % d == 0]
def _sigma(n): return sum(_div(n))
def _det(M):
    M = [[_Fr(x) for x in r] for r in M]; n = len(M); d = _Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return _Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return d
def _mm(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def _inv(M):
    n = len(M); A = [[_Fr(x) for x in r] + [_Fr(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0: f = A[r][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [r[n:] for r in A]

def _gen_seqs():
    """Geradores de sequências conhecidas: o bebê compara cada uma com o registro OEIS da máquina."""
    N = 40
    def fibg(a, b, k=N):
        r = []
        for _ in range(k): r.append(a); a, b = b, a + b
        return r
    def rec(ini, coef, k=N):
        r = list(ini)
        while len(r) < k: r.append(sum(c * r[-1 - i] for i, c in enumerate(coef)))
        return r[:k]
    P = [p for p in range(2, 2000) if _CR[p]]
    cat = [1]
    for n in range(1, N): cat.append(cat[-1] * 2 * (2 * n - 1) // (n + 1))
    fat = [1]
    for n in range(1, 30): fat.append(fat[-1] * n)
    part = [1] + [0] * 60
    for k in range(1, 61):
        for n in range(k, 61): part[n] += part[n - k]
    bell = [1]; row = [1]
    for _ in range(30):
        nr = [row[-1]]
        for x in row: nr.append(nr[-1] + x)
        row = nr; bell.append(row[0])
    der = [1, 0]
    for n in range(2, 30): der.append((n - 1) * (der[-1] + der[-2]))
    motz = [1, 1]
    for n in range(2, N): motz.append(((2 * n + 1) * motz[-1] + (3 * n - 3) * motz[-2]) // (n + 2))
    inv = [1, 1]
    for n in range(2, N): inv.append(inv[-1] + (n - 1) * inv[-2])
    def collatz(n):
        k = 0
        while n != 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; k += 1
        return k
    sem = [n for n in range(2, 400) if sum(_fat(n).values()) == 2]
    comp = [n for n in range(4, 300) if not _CR[n]]
    sqf = [n for n in range(1, 300) if _mu(n) != 0]
    S = {
        "A000045": fibg(0, 1), "A000032": fibg(2, 1), "A000040": P[:N], "A000108": cat,
        "A000142": fat, "A000079": [2 ** n for n in range(N)], "A000244": [3 ** n for n in range(30)],
        "A000302": [4 ** n for n in range(25)], "A000290": [n * n for n in range(N)], "A000578": [n ** 3 for n in range(N)],
        "A000217": [n * (n + 1) // 2 for n in range(N)], "A000292": [n * (n + 1) * (n + 2) // 6 for n in range(N)],
        "A000330": [n * (n + 1) * (2 * n + 1) // 6 for n in range(N)], "A002378": [n * (n + 1) for n in range(N)],
        "A000326": [n * (3 * n - 1) // 2 for n in range(N)], "A000384": [n * (2 * n - 1) for n in range(N)],
        "A000041": part[:50], "A000110": bell[:26], "A000166": der[:25], "A001006": motz,
        "A000085": inv, "A000010": [_phi(n) for n in range(1, 80)], "A000005": [len(_div(n)) for n in range(1, 80)],
        "A000203": [_sigma(n) for n in range(1, 80)], "A008683": [_mu(n) for n in range(1, 80)],
        "A000027": list(range(1, 60)), "A001477": list(range(0, 60)), "A005843": list(range(0, 120, 2)),
        "A005408": list(range(1, 120, 2)), "A000225": [2 ** n - 1 for n in range(N)],
        "A001045": rec([0, 1], [1, 2]), "A000129": rec([0, 1], [2, 1]), "A000073": rec([0, 0, 1], [1, 1, 1]),
        "A000984": [fat[2 * n] // fat[n] ** 2 if 2 * n < 30 else None for n in range(15)],
        "A001147": [1] + [math.prod(range(1, 2 * n, 2)) for n in range(1, 25)],
        "A000312": [n ** n for n in range(20)], "A002110": [math.prod(P[:n]) for n in range(25)],
        "A000720": [sum(_CR[2:n + 1]) for n in range(1, 90)], "A002808": comp[:60], "A001358": sem[:60],
        "A005117": sqf[:60], "A000215": [2 ** (2 ** n) + 1 for n in range(8)],
        "A000668": [2 ** p - 1 for p in (2, 3, 5, 7, 13, 17, 19, 31)], "A000043": [2, 3, 5, 7, 13, 17, 19, 31],
        "A000396": [6, 28, 496, 8128], "A006577": [collatz(n) for n in range(1, 70)],
        "A001222": [sum(_fat(n).values()) for n in range(1, 90)], "A001221": [len(_fat(n)) for n in range(1, 90)],
        "A000120": [bin(n).count("1") for n in range(90)], "A010060": [bin(n).count("1") % 2 for n in range(90)],
        "A001511": [(n & -n).bit_length() for n in range(1, 90)], "A007814": [(n & -n).bit_length() - 1 for n in range(1, 90)],
        "A006530": [1] + [max(_fat(n)) for n in range(2, 90)], "A020639": [1] + [min(_fat(n)) for n in range(2, 90)],
        "A007947": [math.prod(_fat(n)) for n in range(1, 90)], "A000124": [n * (n + 1) // 2 + 1 for n in range(N)],
        "A001844": [2 * n * (n + 1) + 1 for n in range(N)], "A003215": [3 * n * (n + 1) + 1 for n in range(N)],
        "A000058": [2, 3, 7, 43, 1807, 3263443, 10650056950807], "A001906": fibg(0, 1, 2 * N)[0::2][:N],
        "A001519": [1] + fibg(0, 1, 2 * N)[1::2][:N - 1], "A004526": [n // 2 for n in range(N)],
        "A002620": [n * n // 4 for n in range(N)], "A000196": [math.isqrt(n) for n in range(90)],
        "A000035": [n % 2 for n in range(90)], "A001097": [p for p in P if _CR[p - 2] or _CR[p + 2]][:50],
        "A003418": [1] + [math.lcm(*range(1, n + 1)) for n in range(1, 30)],
        "A000169": [n ** (n - 1) for n in range(1, 20)], "A001608": rec([3, 0, 2], [0, 1, 1]),
        "A000930": rec([1, 1, 1], [1, 0, 1]), "A001615": [round(n * math.prod(1 + 1 / p for p in _fat(n))) for n in range(1, 80)],
        "A002322": None,
    }
    def carm(n):
        if n == 1: return 1
        r = 1
        for p, e in _fat(n).items():
            l = (2 ** (e - 2) if (p == 2 and e >= 3) else (p - 1) * p ** (e - 1))
            r = math.lcm(r, l)
        return r
    S["A002322"] = [carm(n) for n in range(1, 80)]
    S["A000984"] = [math.comb(2 * n, n) for n in range(30)]
    return {k: [x for x in v if x is not None] for k, v in S.items()}

def atlas():
    A = {}; T = {}
    # Teoria dos números
    pi_1e5 = sum(_CR[:100001]); A["pi_100000"] = pi_1e5
    T["numeros_pi_de_100000_e_9592"] = pi_1e5 == 9592
    T["numeros_soma_phi_dos_divisores_e_n"] = all(sum(_phi(d) for d in _div(n)) == n for n in range(1, 1201))
    T["numeros_soma_mobius_dos_divisores_e_0"] = all(sum(_mu(d) for d in _div(n)) == (n == 1) for n in range(1, 1201))
    T["numeros_fermat_pequeno"] = all(pow(a, p - 1, p) == 1 for p in range(3, 1000) if _CR[p] for a in range(2, 11) if a % p)
    T["numeros_wilson_primo"] = all(math.factorial(p - 1) % p == p - 1 for p in range(2, 300) if _CR[p])
    T["NEG_numeros_wilson_falha_em_composto"] = not any(math.factorial(n - 1) % n == n - 1 for n in range(4, 300) if not _CR[n])
    leg = lambda a, p: pow(a, (p - 1) // 2, p) if pow(a, (p - 1) // 2, p) == 1 else -1
    T["numeros_reciprocidade_quadratica"] = all(leg(p, q) * leg(q, p) == (-1) ** ((p - 1) // 2 * (q - 1) // 2)
                                                for p in range(3, 200) if _CR[p] for q in range(3, 200) if _CR[q] and q != p)
    q4 = set(a*a + b*b + c*c + d*d for a in range(46) for b in range(a, 46) for c in range(b, 46) for d in range(c, 46))
    T["numeros_lagrange_4_quadrados_ate_2000"] = all(n in q4 for n in range(2001))
    q3 = set(a*a + b*b + c*c for a in range(46) for b in range(a, 46) for c in range(b, 46))
    def leg3(n):
        while n and n % 4 == 0: n //= 4
        return n % 8 == 7
    falta3 = [n for n in range(1, 2001) if n not in q3]
    A["nao_soma_de_3_quadrados_ate_2000"] = len(falta3)
    T["NEG_numeros_3_quadrados_falham_exatamente_em_4a_8b_7"] = falta3 == [n for n in range(1, 2001) if leg3(n)]
    T["numeros_goldbach_verificado_ate_20000"] = all(any(_CR[p] and _CR[n - p] for p in range(2, n // 2 + 1)) for n in range(4, 20001, 2))
    T["numeros_perfeitos_ate_10000_6_28_496_8128"] = [n for n in range(2, 10001) if _sigma(n) == 2 * n] == [6, 28, 496, 8128]
    def egcd(a, b):
        if b == 0: return a, 1, 0
        g, x, y = egcd(b, a % b); return g, y, x - (a // b) * y
    T["numeros_bezout_ax_mais_by_igual_mdc"] = all((lambda g, x, y: a * x + b * y == g == math.gcd(a, b))(*egcd(a, b)) for a in range(1, 120) for b in range(1, 120))
    z2 = sum(1 / k ** 2 for k in range(1, 200001)) + 1 / 200000 - 1 / (2 * 200000 ** 2)
    z4 = sum(1 / k ** 4 for k in range(1, 20001))
    A["zeta2_menos_pi2_6"] = float(f"{abs(z2 - math.pi ** 2 / 6):.1e}"); A["zeta4_menos_pi4_90"] = float(f"{abs(z4 - math.pi ** 4 / 90):.1e}")
    T["numeros_basileia_zeta2_pi2_sobre_6"] = abs(z2 - math.pi ** 2 / 6) < 1e-12
    T["numeros_zeta4_pi4_sobre_90"] = abs(z4 - math.pi ** 4 / 90) < 1e-12
    ep = 1.0
    for p in range(2, 200000):
        if _CR[p]: ep *= 1 / (1 - p ** -2)
    A["produto_euler_zeta2"] = round(ep, 9)
    T["numeros_produto_de_euler_bate_zeta2"] = abs(ep - math.pi ** 2 / 6) < 1e-5
    # Combinatória
    cat = [math.comb(2 * n, n) // (n + 1) for n in range(31)]
    c2 = [1]
    for n in range(30): c2.append(sum(c2[i] * c2[n - i] for i in range(n + 1)))
    T["comb_catalan_recorrencia_igual_binomial"] = cat == c2
    p = [1] + [0] * 200
    for k in range(1, 201):
        for n in range(k, 201): p[n] += p[n - k]
    q = [1] + [0] * 200
    for n in range(1, 201):
        s, k = 0, 1
        while True:
            g1, g2 = k * (3 * k - 1) // 2, k * (3 * k + 1) // 2
            if g1 > n: break
            sg = 1 if k % 2 else -1
            s += sg * q[n - g1] + (sg * q[n - g2] if g2 <= n else 0); k += 1
        q[n] = s
    A["p_100"] = p[100]; A["p_200"] = p[200]
    T["comb_particoes_euler_pentagonal_igual_contagem"] = p == q and p[100] == 190569292
    der = [1, 0]
    for n in range(2, 21): der.append((n - 1) * (der[-1] + der[-2]))
    T["comb_desarranjos_n_fatorial_sobre_e"] = all(der[n] == round(math.factorial(n) / math.e) for n in range(1, 19))
    F = [0, 1]
    for _ in range(200): F.append(F[-1] + F[-2])
    T["comb_fibonacci_cassini"] = all(F[n + 1] * F[n - 1] - F[n] ** 2 == (-1) ** n for n in range(1, 199))
    T["comb_fibonacci_mdc_e_fibonacci_do_mdc"] = all(math.gcd(F[m], F[n]) == F[math.gcd(m, n)] for m in range(1, 80) for n in range(1, 80))
    T["comb_vandermonde"] = all(math.comb(m + n, r) == sum(math.comb(m, k) * math.comb(n, r - k) for k in range(r + 1)) for m in range(15) for n in range(15) for r in range(m + n + 1))
    impares = [sum(math.comb(n, k) % 2 for n in range(2 ** j) for k in range(n + 1)) for j in range(1, 8)]
    T["comb_pascal_mod_2_conta_3_elevado_k"] = impares == [3 ** j for j in range(1, 8)]
    def arvores_kirchhoff(n):
        L = [[(n - 1) if i == j else -1 for j in range(n)] for i in range(n)]
        return int(_det([r[1:] for r in L[1:]]))
    T["comb_cayley_n_elevado_n_menos_2_pela_matriz"] = all(arvores_kirchhoff(n) == n ** (n - 2) for n in range(2, 10))
    def colar(n, k): return sum(_phi(d) * k ** (n // d) for d in _div(n)) // n
    def colar_bruto(n, k):
        vistos = set(); c = 0
        for t in itertools.product(range(k), repeat=n):
            if t in vistos: continue
            c += 1
            for s in range(n): vistos.add(t[s:] + t[:s])
        return c
    T["algebra_burnside_colares"] = all(colar(n, k) == colar_bruto(n, k) for n in range(1, 8) for k in (2, 3))
    # Álgebra
    def qm(a, b):
        a1, b1, c1, d1 = a; a2, b2, c2, d2 = b
        return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2, a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
    I, J, K, M1 = (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, 0, 0, 0)
    T["algebra_hamilton_i2_j2_k2_ijk_menos_1"] = qm(I, I) == qm(J, J) == qm(K, K) == qm(qm(I, J), K) == M1
    T["NEG_algebra_quaternios_nao_comutam"] = qm(I, J) != qm(J, I)
    def gmul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a & 0x100: a ^= 0x11B
            b >>= 1
        return r
    x, ordem = 3, 1
    while x != 1: x = gmul(x, 3); ordem += 1
    A["GF256_ordem_do_3"] = ordem
    T["algebra_GF256_grupo_ciclico_ordem_255"] = ordem == 255
    def inv_n(n): return sum(1 for pm in itertools.permutations(range(n)) if all(pm[pm[i]] == i for i in range(n)))
    inv = [1, 1]
    for n in range(2, 9): inv.append(inv[-1] + (n - 1) * inv[-2])
    T["algebra_involucoes_recorrencia_igual_forca_bruta"] = all(inv_n(n) == inv[n] for n in range(1, 8))
    def sinal(pm):
        s, v = 1, list(pm)
        for i in range(len(v)):
            while v[i] != i: j = v[i]; v[i], v[j] = v[j], v[i]; s = -s
        return s
    P5 = list(itertools.permutations(range(5)))
    T["algebra_sinal_e_homomorfismo_em_S5"] = all(sinal(tuple(a[b[i]] for i in range(5))) == sinal(a) * sinal(b) for a in P5[::7] for b in P5[::11])
    # Álgebra linear
    rnd = random.Random(20261219)
    Ma = [[rnd.randint(-9, 9) for _ in range(6)] for _ in range(6)]; Mb = [[rnd.randint(-9, 9) for _ in range(6)] for _ in range(6)]
    T["linear_det_AB_igual_det_A_det_B"] = _det(_mm(Ma, Mb)) == _det(Ma) * _det(Mb)
    Hm = [[_Fr(1, i + j + 1) for j in range(8)] for i in range(8)]; Hi = _inv(Hm)
    T["linear_inversa_de_hilbert_8_inteira_e_exata"] = all(x.denominator == 1 for r in Hi for x in r) and _mm(Hm, Hi) == [[_Fr(int(i == j)) for j in range(8)] for i in range(8)]
    xs = [rnd.randint(-20, 20) for _ in range(7)]
    while len(set(xs)) < 7: xs = [rnd.randint(-20, 20) for _ in range(7)]
    T["linear_vandermonde_det_produto_das_diferencas"] = _det([[x ** j for j in range(7)] for x in xs]) == math.prod(xs[j] - xs[i] for i in range(7) for j in range(i + 1, 7))
    C = [[rnd.randint(-5, 5) for _ in range(4)] for _ in range(4)]
    tr = sum(C[i][i] for i in range(4)); C2 = _mm(C, C); C3 = _mm(C2, C)
    c2 = (tr ** 2 - sum(C2[i][i] for i in range(4))) // 2
    c3 = (tr ** 3 - 3 * tr * sum(C2[i][i] for i in range(4)) + 2 * sum(C3[i][i] for i in range(4))) // 6
    c4 = int(_det(C)); C4 = _mm(C3, C)
    T["linear_cayley_hamilton_4x4"] = all(C4[i][j] - tr * C3[i][j] + c2 * C2[i][j] - c3 * C[i][j] + c4 * (i == j) == 0 for i in range(4) for j in range(4))
    # Análise
    e1 = sum(1 / math.factorial(k) for k in range(25))
    machin = 4 * (4 * math.atan(1 / 5) - math.atan(1 / 239))
    ram = 1 / (2 * math.sqrt(2) / 9801 * sum(math.factorial(4 * k) * (1103 + 26390 * k) / (math.factorial(k) ** 4 * 396 ** (4 * k)) for k in range(3)))
    T["analise_e_pela_serie"] = abs(e1 - math.e) < 1e-15
    T["analise_pi_machin_igual_ramanujan"] = abs(machin - math.pi) < 1e-15 and abs(ram - math.pi) < 1e-14
    def simpson(f, a, b, n=20000):
        h = (b - a) / n; return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * k - 1) * h) for k in range(1, n // 2 + 1)) + 2 * sum(f(a + 2 * k * h) for k in range(1, n // 2)))
    gi = simpson(lambda t: math.exp(-t * t), -10, 10)
    A["gauss_integral"] = round(gi, 10)
    T["analise_integral_de_gauss_raiz_de_pi"] = abs(gi - math.sqrt(math.pi)) < 1e-12
    Hn = sum(1 / k for k in range(1, 100001)); n_ = 100000
    gam = Hn - math.log(n_) - 1 / (2 * n_) + 1 / (12 * n_ ** 2)
    A["euler_mascheroni"] = round(gam, 12)
    T["analise_euler_mascheroni_0_5772156649"] = abs(gam - 0.5772156649015329) < 1e-12
    st = [math.factorial(n) / (math.sqrt(2 * math.pi * n) * (n / math.e) ** n) for n in (10, 50, 100)]
    T["analise_stirling_razao_tende_a_1_como_1_mais_1_sobre_12n"] = all(abs(r - 1 - 1 / (12 * n)) < 1 / n ** 2 for r, n in zip(st, (10, 50, 100)))
    T["analise_parseval_onda_quadrada_pi2_sobre_8"] = abs(sum(1 / (2 * k + 1) ** 2 for k in range(2000000)) - math.pi ** 2 / 8) < 2e-7
    x, dig = 1.0, []
    xf = _Fr(1)
    for _ in range(6):
        xf = (xf + 2 / xf) / 2; err = abs(_Fr(xf) ** 2 - 2); dig.append(-math.log10(float(err)) if err else 99)
    T["analise_newton_raiz2_dobra_os_digitos"] = all(dig[i + 1] > 1.8 * dig[i] for i in range(1, 5))
    T["analise_euler_e_ipi_mais_1_zero"] = abs(cmath_exp(1j * math.pi) + 1) < 1e-15
    # Probabilidade
    pb = 1.0
    for k in range(23): pb *= (365 - k) / 365
    A["aniversario_23"] = round(1 - pb, 6)
    T["prob_aniversario_23_pessoas_passa_de_meio"] = 1 - pb > 0.5 and 1 - (pb / ((365 - 22) / 365)) < 0.5
    n_, pr = 20, _Fr(3, 10)
    bi = [math.comb(n_, k) * pr ** k * (1 - pr) ** (n_ - k) for k in range(n_ + 1)]
    T["prob_binomial_soma_1_media_np_variancia_npq_exatas"] = sum(bi) == 1 and sum(k * b for k, b in enumerate(bi)) == n_ * pr and sum(k * k * b for k, b in enumerate(bi)) - (n_ * pr) ** 2 == n_ * pr * (1 - pr)
    r2 = random.Random(20261219)
    soma = [sum(r2.random() for _ in range(12)) - 6 for _ in range(40000)]
    m_ = sum(soma) / len(soma); v_ = sum((s - m_) ** 2 for s in soma) / len(soma)
    A["limite_central_media_variancia"] = [round(m_, 4), round(v_, 4)]
    T["prob_limite_central_media_0_variancia_1"] = abs(m_) < 0.02 and abs(v_ - 1) < 0.03
    dentro = sum(1 for _ in range(200000) if r2.random() ** 2 + r2.random() ** 2 <= 1)
    A["monte_carlo_pi"] = 4 * dentro / 200000
    T["prob_monte_carlo_pi"] = abs(4 * dentro / 200000 - math.pi) < 0.02
    # Grafos e topologia
    pet_v = list(range(10)); pet_e = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    adj = {v: set() for v in pet_v}
    for a, b in pet_e: adj[a].add(b); adj[b].add(a)
    ham = sum(1 for pm in itertools.permutations(range(1, 10)) if pm[0] < pm[-1] and all(((0,) + pm)[i + 1] in adj[((0,) + pm)[i]] for i in range(9)) and 0 in adj[pm[-1]])
    A["petersen_ciclos_hamiltonianos"] = ham
    T["grafo_petersen_10_15_sem_ciclo_hamiltoniano"] = len(pet_e) == 15 and all(len(adj[v]) == 3 for v in pet_v) and ham == 0
    C10 = {v: {(v + 1) % 10, (v - 1) % 10} for v in range(10)}
    hamC = sum(1 for pm in itertools.permutations(range(1, 10)) if pm[0] < pm[-1] and all(((0,) + pm)[i + 1] in C10[((0,) + pm)[i]] for i in range(9)) and 0 in C10[pm[-1]])
    T["NEG_grafo_ciclo_C10_tem_ciclo_hamiltoniano"] = hamC == 1
    T["grafo_aperto_de_maos_soma_graus_2E"] = sum(len(a) for a in adj.values()) == 2 * len(pet_e)
    kon = {"A": 5, "B": 3, "C": 3, "D": 3}
    T["grafo_konigsberg_4_impares_sem_caminho_euleriano"] = sum(1 for g in kon.values() if g % 2) == 4
    T["grafo_K5_e_K33_nao_planares_pela_contagem"] = 10 > 3 * 5 - 6 and 9 > 2 * 6 - 4
    # Informação e códigos
    G = [[1,0,0,0,1,1,0],[0,1,0,0,1,0,1],[0,0,1,0,0,1,1],[0,0,0,1,1,1,1]]
    Hh = [[1,1,0,1,1,0,0],[1,0,1,1,0,1,0],[0,1,1,1,0,0,1]]
    pal = [tuple(sum(m[i] * G[i][j] for i in range(4)) % 2 for j in range(7)) for m in itertools.product((0, 1), repeat=4)]
    dmin = min(sum(a != b for a, b in zip(u, v)) for u, v in itertools.combinations(pal, 2))
    def sindrome(w): return tuple(sum(h[j] * w[j] for j in range(7)) % 2 for h in Hh)
    col = {sindrome(tuple(int(j == i) for j in range(7))): i for i in range(7)}
    def corrige(w):
        s = sindrome(w)
        if any(s): w = list(w); w[col[s]] ^= 1
        return tuple(w)
    um = all(corrige(tuple(c[j] ^ (j == i) for j in range(7))) == c for c in pal for i in range(7))
    dois = sum(corrige(tuple(c[j] ^ (j in (0, 1)) for j in range(7))) == c for c in pal)
    A["hamming_dmin"] = dmin
    T["codigo_hamming_7_4_distancia_3_corrige_todo_erro_simples"] = dmin == 3 and um and len(col) == 7
    T["NEG_codigo_hamming_dois_erros_corrige_errado"] = dois == 0
    fr = [0.4, 0.2, 0.15, 0.1, 0.08, 0.07]; Hs = -sum(f * math.log2(f) for f in fr)
    heap = [(f, [i]) for i, f in enumerate(fr)]; L = [0] * len(fr)
    while len(heap) > 1:
        heap.sort(); a, b = heap.pop(0), heap.pop(0)
        for i in a[1] + b[1]: L[i] += 1
        heap.append((a[0] + b[0], a[1] + b[1]))
    Lm = sum(f * l for f, l in zip(fr, L)); A["huffman"] = [round(Hs, 6), round(Lm, 6)]
    T["info_huffman_entre_H_e_H_mais_1"] = Hs <= Lm < Hs + 1 and sum(2 ** -l for l in L) <= 1
    # Geometria
    trip = {(a, b, c) for m in range(2, 40) for n in range(1, m) if (m - n) % 2 and math.gcd(m, n) == 1 for a, b, c in [(m*m - n*n, 2*m*n, m*m + n*n)] if c <= 1000}
    bruto = {(a, b, c) for c in range(1, 1001) for a in range(1, c) for b in [math.isqrt(c * c - a * a)] if b > 0 and a * a + b * b == c * c and math.gcd(a, b) == 1}
    T["geom_ternos_pitagoricos_euclides_igual_forca_bruta"] = {tuple(sorted(t[:2])) + (t[2],) for t in trip} == {tuple(sorted(t[:2])) + (t[2],) for t in bruto}
    A["ternos_primitivos_ate_1000"] = len(trip)
    pol = [(0, 0), (7, 0), (9, 4), (4, 8), (1, 5)]
    area2 = abs(sum(pol[i][0] * pol[(i + 1) % 5][1] - pol[(i + 1) % 5][0] * pol[i][1] for i in range(5)))
    bord = sum(math.gcd(abs(pol[(i + 1) % 5][0] - pol[i][0]), abs(pol[(i + 1) % 5][1] - pol[i][1])) for i in range(5))
    def dentro_pol(x, y):
        c = False
        for i in range(5):
            (x1, y1), (x2, y2) = pol[i], pol[(i + 1) % 5]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
        return c
    def na_borda(x, y):
        for i in range(5):
            (x1, y1), (x2, y2) = pol[i], pol[(i + 1) % 5]
            if (x2 - x1) * (y - y1) == (y2 - y1) * (x - x1) and min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2): return True
        return False
    interior = sum(1 for x in range(10) for y in range(9) if dentro_pol(x, y) and not na_borda(x, y))
    T["geom_pick_area_igual_I_mais_B_2_menos_1"] = _Fr(area2, 2) == interior + _Fr(bord, 2) - 1
    return A, T

def cmath_exp(z): return complex(math.exp(z.real) * math.cos(z.imag), math.exp(z.real) * math.sin(z.imag))

# ── 18. Registro do mundo (v1.7): roda no bebê, sobre os arquivos que ele já tem em C:\TPL\INVARIANTES_MUNDO
def _bm_mod(s, p):
    C, B = [1], [1]; L, m, b = 0, 1, 1
    for n in range(len(s)):
        d = s[n]
        for i in range(1, L + 1): d = (d + C[i] * s[n - i]) % p
        if d == 0: m += 1; continue
        coef = d * pow(b, p - 2, p) % p; Tm = C[:]
        C = C + [0] * (len(B) + m - len(C))
        for i in range(len(B)): C[i + m] = (C[i + m] - coef * B[i]) % p
        if 2 * L <= n: L, B, b, m = n + 1 - L, Tm, d, 1
        else: m += 1
    return L, C
def _recorrente(t, ordem_max=6):
    if len(t) < 2 * ordem_max + 6: return None
    for p in (1000003, 998244353):
        s = [x % p for x in t]; L, C = _bm_mod(s, p)
        if L > ordem_max or 2 * L + 4 > len(t): return None
    return L
def _polinomial(t, grau_max=6):
    d = list(t)
    for g in range(grau_max + 1):
        if all(x == d[0] for x in d) and len(d) >= 4: return g
        d = [b - a for a, b in zip(d, d[1:])]
    return None
def registro_mundo(pasta):
    R = {"pasta_existe": os.path.isdir(pasta)}; T = {}
    ps = os.path.join(pasta, "stripped.gz")
    if not os.path.exists(ps): R["oeis"] = "stripped.gz ausente nesta máquina"; return R, T
    import time as _t; t0 = _t.time()
    R["oeis_stripped_sha256"] = hashlib.sha256(open(ps, "rb").read()).hexdigest()
    reg = {}
    with _gz.open(ps, "rt", encoding="utf-8", errors="replace") as f:
        for l in f:
            if l.startswith("A"):
                a, _, s = l.partition(" ")
                v = []
                for x in s.strip().strip(",").split(","):
                    x = x.strip()
                    if x.lstrip("-").isdigit(): v.append(int(x))
                reg[a] = v
    tot = len(reg); cl = {"recorrencia_linear": 0, "polinomio": 0, "curtas_menos_de_18_termos": 0, "outras": 0}
    ordens = {}; graus = {}; rng = random.Random(20261219); neg_rec, neg_tot = 0, 0
    for a in sorted(reg):
        t = reg[a][:40]
        if len(t) < 18: cl["curtas_menos_de_18_termos"] += 1; continue
        g = _polinomial(t)
        if g is not None: cl["polinomio"] += 1; graus[g] = graus.get(g, 0) + 1; continue
        L = _recorrente(t)
        if L is not None:
            cl["recorrencia_linear"] += 1; ordens[L] = ordens.get(L, 0) + 1
            if neg_tot < 5000:
                u = t[:]; rng.shuffle(u); neg_tot += 1
                if _recorrente(u) is not None and _polinomial(u) is None: neg_rec += 1
        else: cl["outras"] += 1
    R.update({"oeis_sequencias": tot, "classes": cl, "recorrencia_por_ordem": {str(k): ordens[k] for k in sorted(ordens)},
              "polinomio_por_grau": {str(k): graus[k] for k in sorted(graus)}, "NEG_embaralhadas": [neg_rec, neg_tot], "segundos": round(_t.time() - t0, 1)})
    G = _gen_seqs(); bate, falha = [], []
    for a, v in sorted(G.items()):
        r = reg.get(a)
        if not r: falha.append(a + ":ausente"); continue
        k = min(len(v), len(r), 30)
        (bate if k >= 4 and v[:k] == r[:k] else falha).append(a)
    R["geradores"] = {"total": len(G), "batem": len(bate), "falham": falha}
    T["registro_oeis_inteiro_lido"] = tot > 390000
    T["registro_geradores_calculados_batem_com_o_oeis"] = len(bate) == len(G)
    T["registro_recorrencias_lineares_encontradas_em_todo_o_oeis"] = cl["recorrencia_linear"] > 1000
    T["NEG_registro_embaralhar_destroi_a_recorrencia"] = neg_tot > 0 and neg_rec / neg_tot < 0.02
    pc = os.path.join(pasta, "allascii.txt")
    if os.path.exists(pc):
        K = {}
        txt = open(pc, encoding="utf-8", errors="replace").read().splitlines()
        i = next((k for k, l in enumerate(txt) if l.startswith("-----")), -1)
        for l in txt[i + 1:]:
            c = [x for x in _re.split(r"\s{2,}", l.strip()) if x]
            if len(c) >= 3:
                try: K[c[0]] = (float(c[1].replace(" ", "").replace("...", "")), c[2])
                except ValueError: pass
        def k(n): return K[n][0]
        try:
            e, h, c_, me, kB, NA, eps0 = k("elementary charge"), k("Planck constant"), k("speed of light in vacuum"), k("electron mass"), k("Boltzmann constant"), k("Avogadro constant"), k("vacuum electric permittivity")
            hb = h / (2 * math.pi)
            deriv = {"alfa": (e * e / (4 * math.pi * eps0 * hb * c_), k("fine-structure constant")),
                     "Rydberg": (k("fine-structure constant") ** 2 * me * c_ / (2 * h), k("Rydberg constant")),
                     "Bohr_raio": (hb / (me * c_ * k("fine-structure constant")), k("Bohr radius")),
                     "Josephson": (2 * e / h, k("Josephson constant")), "von_Klitzing": (h / e ** 2, k("von Klitzing constant")),
                     "Faraday": (NA * e, k("Faraday constant")), "gas_R": (NA * kB, k("molar gas constant")),
                     "Stefan_Boltzmann": (2 * math.pi ** 5 * kB ** 4 / (15 * h ** 3 * c_ ** 2), k("Stefan-Boltzmann constant")),
                     "magneton_Bohr": (e * hb / (2 * me), k("Bohr magneton"))}
            R["codata_derivadas"] = {n: {"calculado": a, "tabela": b, "rel": abs(a - b) / b} for n, (a, b) in deriv.items()}
            R["codata_exatas"] = {n: K[n][1] for n in ("speed of light in vacuum", "Planck constant", "elementary charge", "Boltzmann constant", "Avogadro constant")}
            T["registro_codata_9_constantes_derivadas_batem"] = all(v["rel"] < 1e-8 for v in R["codata_derivadas"].values())
            T["registro_codata_5_constantes_exatas_do_SI"] = all("exact" in v for v in R["codata_exatas"].values())
            e2 = e * (1 + 1e-6)
            T["NEG_registro_carga_errada_em_1ppm_quebra_alfa"] = abs(e2 * e2 / (4 * math.pi * eps0 * hb * c_) - k("fine-structure constant")) / k("fine-structure constant") > 1e-6
        except KeyError as ex: R["codata_erro"] = f"constante não achada: {ex}"
    zoo = os.path.join(pasta, "ECZOO", "codes")
    if os.path.isdir(zoo):
        n = sum(1 for _, _, fs in os.walk(zoo) for a in fs if a.endswith(".yml")); R["eczoo_codigos"] = n
        T["registro_eczoo_codigos_lidos"] = n > 1000
    R["selo_registro"] = hashlib.sha256(canon({"r": {k: v for k, v in R.items() if k not in ("segundos",)}, "t": T}).encode("utf-8")).hexdigest()
    return R, T

def principal():
    saida = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.cwd() / "CAPSULA_GEOMETRIA"
    saida.mkdir(parents=True, exist_ok=True)
    S = solidos(); med = {}; arestas = {}
    for k, V in S.items():
        med[k], arestas[k] = medir_poliedro(V)
    # razão áurea medida: diagonal/aresta numa face do dodecaedro
    Vd = S["dodecaedro"]; ed = min(norm(sub(Vd[0], Vd[j])) for j in range(1, 20))
    face = next(f for f in medir_poliedro_faces(Vd))
    diag = max(norm(sub(Vd[a], Vd[b])) for a, b in itertools.combinations(face, 2))
    aurea = {"diagonal_sobre_aresta": round(diag / ed, 12), "phi": round(PHI, 12),
             "igual": abs(diag / ed - PHI) < 1e-12}
    cubos = [ncubo(n) for n in range(2, 9)]
    tor, Pt, Tt = toro()
    mink = minkowski()
    # controle negativo: cubo com um vértice puxado 10% deixa de ser regular e de ter faces quadradas
    cubo_neg = list(S["cubo"]); cubo_neg[0] = tuple(1.1 * c for c in cubo_neg[0])
    neg_cubo = medir_poliedro(cubo_neg)[0]
    LU, LV = lupa(); FU = feigenbaum_universal()
    pt = pontinhos(); co, CV = campos_onda()
    mf = mandel_fundo(); MB = mandelbulb(); ch, CT, FIB, MOB, KL = clifford_hopf()
    ZL = zeros_na_linha(); SZ, SZN, SZH, SZL = seta_zeros(); DM, E8 = dimensoes(); AT, NUV = atomos(); MI = microscopio()
    mand, MG = mandelbrot(); sier, SP = sierpinski(); vog, VP = vogel(); hip, HP = hiperbolica(); lis, LP = lissajous()
    testes = {
        "platao_chi_2": all(m["chi"] == 2 for m in med.values()),
        "platao_gauss_bonnet_4pi": all(m["defeito_total_sobre_pi"] == 4.0 for m in med.values()),
        "platao_regulares_5": sum(m["regular"] for m in med.values()) == 5,
        "aurea_no_dodecaedro": aurea["igual"],
        "ncubo_chi": all(c["chi_fronteira"] == c["esperado_esfera"] and c["arestas_enumeradas"] == c["arestas_formula"] for c in cubos),
        "toro_chi_0_defeito_0": tor["chi"] == 0 and abs(tor["defeito_total"]) < 1e-6,
        "minkowski_lorentz": mink["lorentz_preserva"],
        "NEG_galileu_quebra": mink["galileu_quebra"],
        "NEG_cubo_deformado_nao_regular": not neg_cubo["regular"],
        "mandelbrot_c0_dentro": mand["c0_dentro"],
        "sierpinski_dimensao_2": abs(sier["dimensao_medida"] - 2.0) < 1e-9,
        "vogel_aureo_espalha_melhor_NEG_137_5": vog["aureo_espalha_melhor"],
        "hiperbolica_soma_menor_pi": hip["soma_menor_que_pi"] and hip["cresce_com_raio"],
        "onda_3_2_5_fecha": lis["erro_fechamento"] < 1e-9,
        "NEG_onda_raiz2_nao_fecha": lis["erro_fechamento_raiz2"] > 1e-3,
        "mandel_cardioide_multiplicador_1": mf["cardioide_multiplicador_desvio"] < 1e-12 and mf["cardioide_ponto_fixo_desvio"] < 1e-12,
        "mandel_bulbo2_multiplicador_1": mf["bulbo2_multiplicador_desvio"] < 1e-12,
        "mandel_feigenbaum_converge": abs(mf["feigenbaum_delta"][-1] - mf["feigenbaum_delta"][-2]) < abs(mf["feigenbaum_delta"][2] - mf["feigenbaum_delta"][1]),
        "mandel_fronteira_1_4": mf["c_0_25_preso"] and mf["c_0_26_escapa_em"] is not None,
        "clifford_raio_1": ch["clifford_raio_desvio"] < 1e-12,
        "hopf_fibra_vai_a_um_ponto": ch["hopf_fibra_variacao_max"] < 1e-12,
        "NEG_hopf_circulo_comum_espalha": ch["NEG_circulo_nao_fibra_var"] > 0.5,
        "mobius_um_lado": ch["mobius_normal_volta"] < -0.999999,
        "klein_chi_0": ch["klein_chi"] == 0,
        "pontinhos_contagem_igual_OEIS_A000740": pt["igual_oeis"],
        "psi_8_fontes_simetria_45": co["psi_simetria_45_erro"] < 1e-9,
        "NEG_psi_rotacao_qualquer_quebra": co["NEG_psi_rotacao_0_3_rad"] > 1e-3,
        "chladni_1_7_e_5_5_mesma_frequencia": co["chladni_degenerados_50"] == [(1, 7), (5, 5)],
        "tambor_inarmonico_NEG_corda": all(abs(x - round(x)) > 0.1 for x in co["tambor_razoes"]),
        "lupa_lisas_dimensao_inteira": all(abs(LU[k]["dimensao"] - LU[k]["teoria"]) < 0.05 for k in ("circulo", "esfera")),
        "lupa_fractais_dimensao_quebrada": all(abs(LU[k]["dimensao"] - LU[k]["teoria"]) < 0.05 for k in ("koch", "cantor", "pascal_mod2", "sierpinski")),
        "NEG_circulo_nao_e_fractal": abs(LU["circulo"]["dimensao"] - LU["koch"]["teoria"]) > 0.2,
        "feigenbaum_universal_parabola_igual_seno": FU["diferenca_final"] < 1e-3,
        "harmonicos_esfericos_ortonormais": abs(co["Y20_norma"] - 1) < 1e-4 and abs(co["Y30_norma"] - 1) < 1e-4 and abs(co["Y20_Y30_cruzado"]) < 1e-6,
    }
    jz = SZ["janelas"]; jb, ja = jz["baixo_n1_2001"], jz["alto_n100000_100601"]
    testes.update({
        "seta_zeros_razao_invariante_afim": SZ["afim_dif_max"],
        "seta_zeros_dados_crescentes": jb["crescente"] and ja["crescente"],
        "seta_zeros_mesma_media_nas_duas_alturas": SZ["diferenca_entre_alturas"] < 0.02,
        "seta_zeros_longe_de_Poisson_mais_de_20_sigma": jb["sigma_Poisson"] > 20 and ja["sigma_Poisson"] > 20,
        "NEG_seta_pontos_sem_correlacao_dao_Poisson": SZ["neg_poisson_ok"],
        "zeros_cada_um_e_troca_de_sinal_de_Z_na_linha": all(ZL[k]["trocas_de_sinal"] == ZL[k]["pares"] for k in ("baixo", "alto")),
        "NEG_zeros_tirar_um_zero_quebra_a_alternancia": ZL["NEG_um_zero_a_menos_trocas"] < ZL["NEG_pares"],
        "zeros_contagem_riemann_von_mangoldt_media_S_perto_de_0": all(abs(ZL[k]["media_S"]) < 0.1 and ZL[k]["max_abs_S"] < 3 for k in ("baixo", "alto")),
        "dim_politopos_regulares_5_6_3": DM["politopos_regulares_por_dim"] == {"3": 5, "4": 6, "5": 3, "6": 3, "7": 3, "8": 3},
        "NEG_dim_7_3_hiperbolico_recusado": DM["NEG_7_3_hiperbolico_recusado"],
        "dim_bola_maxima_em_5": DM["bola_max_em_n"] == 5 and abs(DM["bola_V5_monte_carlo_2c"] - DM["bola_V5"]) < 0.15,
        "dim_divisao_so_1_2_4_8": DM["norma_multiplicativa_exata"] == {"1": True, "2": True, "4": True, "8": True, "16": False, "32": False},
        "dim_produto_vetorial_so_3_e_7": DM["produto_vetorial_exato"] == {"3": True, "7": True, "15": False},
        "dim_beijo_6_12_24_240": DM["beijo"] == {"2": 6, "3": 12, "4": 24, "8": 240} and DM["E8_normas_e_vizinhos_ok"],
        "dim_orbitas_estaveis_so_ate_3D": DM["orbita_estavel_por_dim_espacial"] == {"2": True, "3": True, "4": False, "5": False},
        "dim_16_celula_8_24_e_24_celula_24_96": [len(C16), len(_arestas(C16)), len(C24), len(_arestas(C24))] == [8, 24, 24, 96],
        "atomo_lyman_alfa_bate_NIST": AT["lyman_erro_rel_1e5"] < 2,
        "NEG_atomo_sem_massa_reduzida_erra": abs(AT["NEG_nucleo_infinito_nm"] - 121.56701) / 121.56701 > 3e-4,
        "atomo_niveis_schrodinger_menos_1_2n2": AT["niveis_ok"] and AT["degenerescencia_3s3p3d_ok"],
        "atomo_periodos_2_8_8_18_18_32_32": AT["periodos_madelung"] == [2, 8, 8, 18, 18, 32, 32],
        "atomo_helio_variacional_acima_do_exato": AT["helio_exato_Ha"] < AT["helio_variacional_Ha"] < 0.975 * AT["helio_exato_Ha"],
        "nucleo_pico_de_ligacao_ferro_niquel": 50 <= AT["weizsacker_pico_A"] <= 64,
        "atomo_orbital_2pz_simetrico": AT["orbital_2pz_simetrico"],
        "microscopio_orbita_referencia_exata": MI["orbita_referencia_exata"],
        "microscopio_autossemelhanca_ate_1e_55": min(MI["autossemelhanca_por_profundidade"].values()) > 0.9,
        "NEG_microscopio_sem_giro_nao_repete": MI["NEG_sem_giro"] < 0.6,
        "microscopio_64bits_perde_o_ponto_em_1e_17": MI["coordenada_64bits_some_em_1e_17"],
    })
    AT17, TA17 = atlas(); testes.update(TA17)
    pasta_mundo = os.environ.get("TPL_MUNDO", r"C:\TPL\INVARIANTES_MUNDO")
    RM, TR = registro_mundo(pasta_mundo)
    nucleo = {"versao": "capsula_geometria_1.7", "atlas": AT17,
              "lupa": {k: {"tipo": v["tipo"], "teoria": v["teoria"], "dimensao_2_casas": round(v["dimensao"], 2)} for k, v in LU.items()},
              "feigenbaum_universal": {"logistica_delta": FU["logistica_delta"], "seno_delta_5_casas": [round(x, 5) for x in FU["seno_delta"]], "diferenca_4_casas": round(FU["diferenca_final"], 4)}, "pontinhos": pt, "campos_onda": co, "mandel_fundo": mf, "clifford_hopf_mobius_klein": ch, "mandelbrot": mand, "sierpinski": sier, "vogel": vog,
              "hiperbolica": hip, "lissajous": lis, "platao": med, "aurea": aurea, "ncubos": cubos,
              "toro": tor, "minkowski": {k: v for k, v in mink.items() if k != "erro_max_lorentz"},
              "neg_cubo": neg_cubo, "seta_zeros": SZ, "zeros_na_linha": ZL, "dimensoes": DM, "atomos": AT, "microscopio": MI, "escala": [[e[0], e[1]] for e in ESCALA], "testes": testes}
    selo = hashlib.sha256(canon(nucleo).encode("utf-8")).hexdigest()
    ok = sum(testes.values()); tot = len(testes)
    maq = platform.node(); tp = tempo_planck()
    (saida / "capsula_geometria_v1_7.json").write_text(canon({**nucleo, "selo": selo, "maquina": maq, "tempo": tp, "registro_mundo": RM, "testes_registro": TR}), encoding="utf-8")
    Q4 = list(itertools.product((-1, 1), repeat=4))
    # dados para o gráfico (giram no navegador, sem internet)
    geo = {"solidos": {k: {"v": [list(map(float, v)) for v in S[k]], "e": [list(e) for e in arestas[k]]} for k in S},
           "toro": {"v": [[round(c, 4) for c in p] for p in Pt], "e": [[t[0], t[1]] for t in Tt[::1]]},
           "tesserato": {"v": [list(p) for p in Q4], "e": [[i, j] for i, j in itertools.combinations(range(16), 2)
                                                           if sum(a != b for a, b in zip(Q4[i], Q4[j])) == 1]},
           "sierpinski": {"v": [list(p) for p in SP], "e": []},
           "girassol": {"v": [[p[0] / 32, p[1] / 32, -math.hypot(*p) / 64] for p in VP], "e": []},
           "hiperbolica": {"v": [[p[1], p[2], p[0] - 3] for p in HP], "e": [[i, i + 1] for i in range(len(HP) - 1) if (i + 1) % 36]},
           "onda": {"v": [list(p) for p in LP], "e": [[i, i + 1] for i in range(len(LP) - 1)]},
           "mandelbulb": {"v": MB, "e": []},
           "clifford": {"v": [list(p) for p in CT], "e": [[i*24+j, i*24+(j+1) % 24] for i in range(24) for j in range(24)] + [[i*24+j, ((i+1) % 24)*24+j] for i in range(24) for j in range(24)]},
           "hopf": {"v": [list(p) for F in FIB for p in F], "e": [[f*64+k, f*64+(k+1) % 64] for f in range(len(FIB)) for k in range(64)]},
           "mobius": {"v": [list(p) for p in MOB], "e": [[i*9+j, i*9+j+1] for i in range(61) for j in range(8)] + [[i*9+j, (i+1)*9+j] for i in range(60) for j in range(9)]},
           "klein": {"v": [list(p) for p in KL], "e": [[i*24+j, i*24+(j+1) % 24] for i in range(48) for j in range(24)] + [[i*24+j, (i+1)*24+j] for i in range(47) for j in range(24)]},
           "cone_de_luz": {"v": [[r*math.cos(a), r*math.sin(a), s*r] for s in (-1, 1) for r in [0.1*q for q in range(1, 11)] for a in [2*math.pi*k/36 for k in range(36)]], "e": []},
           "mandel": MG, "pontos_m": [[q["re"], q["im"], q["p"]] for q in pt["centros"]]}
    geo.update(CV); geo.update(LV); geo["lupa"] = LU
    geo["seta_zeros"] = {"v": SZN, "e": []}; geo["seta_hist"] = SZH; geo["escala"] = ESCALA
    geo["16_celula"] = {"v": C16, "e": _arestas(C16)}; geo["24_celula"] = {"v": C24, "e": _arestas(C24)}
    E8p = [[sum(v[k] * f(2 * math.pi * q * k / 8) for k in range(8)) * 0.5 for q, f in ((1, math.cos), (1, math.sin), (3, math.cos), (3, math.sin))] for v in E8]
    geo["E8"] = {"v": [[round(c, 5) for c in p] for p in E8p], "e": _arestas(E8)}
    for k, pts in NUV.items(): geo["orbital_" + k] = {"v": pts, "e": []}
    HIST = HISTORIA
    codigo = pathlib.Path(__file__).read_text(encoding="utf-8")
    linhas = "".join(f"<tr><td>{k}</td><td>{m['V']}</td><td>{m['E']}</td><td>{m['F']}</td><td>{m['chi']}</td><td>{m['defeito_total_sobre_pi']}π</td></tr>" for k, m in med.items())
    linhas += f"<tr><td>toro (malha)</td><td>{tor['V']}</td><td>{tor['E']}</td><td>{tor['F']}</td><td>{tor['chi']}</td><td>{tor['defeito_total']}</td></tr>"
    lc = "".join(f"<tr><td>{c['n']}-cubo</td><td colspan=4>{c['faces_por_dim']}</td><td>χ={c['chi_fronteira']}</td></tr>" for c in cubos)
    lt = "".join(f"<li class='{'ok' if v else 'no'}'>{'✔' if v else '✘'} {k}</li>" for k, v in testes.items())
    tpl = TEMPLATE
    mtab = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in [
        ("grade 240×160, 200 iterações: pontos dentro", mand["pontos_dentro"]), ("sha da grade", mand["sha_grade"][:16] + "…"),
        ("cardioide: desvio do multiplicador |2z*| = 1", mf["cardioide_multiplicador_desvio"]), ("bulbo −1, raio 1/4: desvio do multiplicador", mf["bulbo2_multiplicador_desvio"]),
        ("c = 0,25 fica preso (100.000 passos)", mf["c_0_25_preso"]), ("c = 0,26 escapa no passo (NEG)", mf["c_0_26_escapa_em"]),
        ("Feigenbaum: centros superestáveis", ", ".join(f"{x:.10f}" for x in mf["feigenbaum_centros"][:7]) + " …"),
        ("pontinhos por período 1–7 (Newton)", pt["contagem"]), ("OEIS A000740", pt["oeis_A000740"]),
        ("Feigenbaum na parábola r·x(1−x): δ", FU["logistica_delta"]), ("Feigenbaum no seno a·sin(πx): δ", FU["seno_delta"]),
        ("Feigenbaum δ (razões sucessivas)", ", ".join(f"{x:.7f}" for x in mf["feigenbaum_delta"][-5:]))])
    extra = (f"<p>Razão áurea no dodecaedro: {aurea['diagonal_sobre_aresta']} = φ {aurea['phi']} · Minkowski: erro Lorentz {mink['erro_max_lorentz']:.1e}, Galileu {mink['erro_max_galileu']} (NEG)</p>"
             f"<p>Sierpinski {sier['pontos']} pontos, dimensão {sier['dimensao_medida']} · Vogel {vog['angulo_aureo_graus']}°: {vog['menor_dist_aureo']} contra {vog['menor_dist_137_5']} em 137,5° (NEG) · "
             f"Hiperbólica Σângulos/π {[t['soma_angulos_sobre_pi'] for t in hip['triangulos']]} · Onda 3:2:5 erro {lis['erro_fechamento']}, √2 abre {lis['erro_fechamento_raiz2']} (NEG)</p>"
             f"<p>Clifford: desvio do raio 1 = {ch['clifford_raio_desvio']} · Hopf: cada fibra vai a 1 ponto (variação {ch['hopf_fibra_variacao_max']}), círculo comum espalha {ch['NEG_circulo_nao_fibra_var']} (NEG) · "
             f"Möbius: normal volta {ch['mobius_normal_volta']} (cilindro +1) · Klein χ = {ch['klein_chi']} · Mandelbulb: casca de {len(MB)} pontos (visual, fora do selo)</p>"
             f"<p>Campos de ondas: Ψ de 8 fontes repete a cada 45° (erro {co['psi_simetria_45_erro']}), quebra em 0,3 rad ({co['NEG_psi_rotacao_0_3_rad']}, NEG) · Chladni: modos {co['chladni_degenerados_50']} com a mesma frequência · tambor: zeros de J₀ {co['bessel_zeros']}, razões {co['tambor_razoes']} (corda: 2, 3) · Y₂⁰ norma {co['Y20_norma']}, Y₃⁰ {co['Y30_norma']}, produto cruzado {co['Y20_Y30_cruzado']}</p>")
    rep = {"__OK__": str(ok), "__TOT__": str(tot), "__MAQ__": html.escape(maq), "__SELO__": selo, "__MTAB__": mtab, "__LINHAS__": linhas,
           "__LC__": lc, "__EXTRA__": extra, "__LT__": lt, "__CODIGO__": html.escape(codigo),
           "__ID__": "\n".join([FRASE, PSI, tp, MANDEL]), "__GEO__": json.dumps(geo), "__HIST__": json.dumps(HIST, ensure_ascii=False), "__NUC__": json.dumps({k: v for k, v in nucleo.items() if k not in ("pontinhos",)}, ensure_ascii=False)}
    sztab = "".join(f"<tr><td>{k}</td><td>{v['trios']}</td><td>{v['media_r']} ± {v['erro']}</td><td>{v['sigma_GUE']:+}σ</td><td>{v['sigma_Poisson']:+}σ</td></tr>" for k, v in jz.items())
    sztxt = (f"GUE matriz grande 0,5996 · Wigner 0,6027 · Poisson 0,3863 · diferença entre as alturas {SZ['diferenca_entre_alturas']} · razão I invariante sob t → 10⁶t + 12345,678: {SZ['afim_dif_max']} · "
             f"zeros na linha (Z troca de sinal entre vizinhos): {ZL['baixo']['trocas_de_sinal']}/{ZL['baixo']['pares']} e {ZL['alto']['trocas_de_sinal']}/{ZL['alto']['pares']}, média de S {ZL['baixo']['media_S']} e {ZL['alto']['media_S']}, tirando um zero (NEG) {ZL['NEG_um_zero_a_menos_trocas']}/{ZL['NEG_pares']} · "
             f"pontos sem correlação (NEG) dão {SZ['neg_poisson_media']} · zeros desta máquina iguais aos embutidos: {SZL if SZL else 'arquivos mp_baixo/mp_alto não estão nesta máquina'}")
    mitab = "".join(f"<tr><td>profundidade 10⁻{k}</td><td>{v}</td></tr>" for k, v in MI["autossemelhanca_por_profundidade"].items()) + f"<tr><td>NEG: ampliar sem girar</td><td>{MI['NEG_sem_giro']}</td></tr>"
    estab = "".join(f"<tr><td>{e[0]}</td><td>{e[1]:.4e}</td><td>{html.escape(e[2])}</td></tr>" for e in ESCALA)
    extra15 = (f"<p><b>Dimensões:</b> politopos regulares por dimensão {DM['politopos_regulares_por_dim']} · 4D {' '.join(DM['politopos_4D'])} · bola máxima em n = {DM['bola_max_em_n']} (V₅ = {DM['bola_V5']}, Monte Carlo {DM['bola_V5_monte_carlo_2c']}; V₂₀ = {DM['bola_V20']}) · "
               f"|xy| = |x||y| exato {DM['norma_multiplicativa_exata']} · produto vetorial {DM['produto_vetorial_exato']} · número de beijo {DM['beijo']} · órbitas estáveis por dimensão do espaço {DM['orbita_estavel_por_dim_espacial']}</p>"
               f"<p><b>Átomos:</b> Lyman-α {AT['lyman_alfa_nm']} nm (NIST 121,56701; sem massa reduzida {AT['NEG_nucleo_infinito_nm']}, NEG) · ionização {AT['ionizacao_eV']} eV (medida 13,598434) · níveis {AT['niveis_Ha']} Ha · períodos {AT['periodos_madelung']} · "
               f"hélio variacional {AT['helio_variacional_Ha']} contra exato {AT['helio_exato_Ha']} · Weizsäcker pico em A = {AT['weizsacker_pico_A']} ({AT['weizsacker_pico_MeV_3c']} MeV; medido Ni-62 8,7945)</p>")
    lr = "".join(f"<li class='{'ok' if v else 'no'}'>{'✔' if v else '✘'} {k}</li>" for k, v in TR.items())
    rmtxt = (f"OEIS {RM.get('oeis_sequencias', 0)} sequências · classes {RM.get('classes')} · recorrência por ordem {RM.get('recorrencia_por_ordem')} · polinômio por grau {RM.get('polinomio_por_grau')} · NEG embaralhadas {RM.get('NEG_embaralhadas')} · geradores {RM.get('geradores')} · ECZOO {RM.get('eczoo_codigos')} · {RM.get('segundos')} s · SELO_REGISTRO {RM.get('selo_registro')}"
             if "oeis_sequencias" in RM else f"Registro do mundo: {RM.get('oeis', '')} (pasta {html.escape(pasta_mundo)}). Defina TPL_MUNDO para outra pasta.")
    cdt = "".join(f"<tr><td>{n}</td><td>{v['calculado']:.10e}</td><td>{v['tabela']:.10e}</td><td>{v['rel']:.1e}</td></tr>" for n, v in RM.get("codata_derivadas", {}).items())
    extra15 += (f"<p><b>Atlas da matemática (v1.7):</b> {html.escape(json.dumps(AT17, ensure_ascii=False))}</p>"
                f"<p><b>Registro do mundo nesta máquina (fora do selo da cápsula, selo próprio):</b> {html.escape(rmtxt)}</p>"
                + (f"<table><tr><th>CODATA derivada</th><th>calculado</th><th>tabela</th><th>erro relativo</th></tr>{cdt}</table>" if cdt else "")
                + f"<ul>{lr}</ul>")
    rep["__SZTAB__"] = sztab; rep["__SZTXT__"] = html.escape(sztxt); rep["__MITAB__"] = mitab; rep["__ESTAB__"] = estab; rep["__EXTRA15__"] = extra15
    cod = rep.pop("__CODIGO__")
    for k, v in rep.items(): tpl = tpl.replace(k, v)
    tpl = tpl.replace("__CODIGO__", cod)
    pagina = tpl
    (saida / "capsula_geometria_v1_7.html").write_text(pagina, encoding="utf-8")
    print(FRASE)
    print("DECLARAÇÃO TPL DE USO: nunca para guerra, dano ao humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.")
    for k, m in med.items():
        print(f"  {k:<11} V={m['V']:>2} E={m['E']:>2} F={m['F']:>2} χ={m['chi']}  Σdefeito={m['defeito_total_sobre_pi']}π")
    print(f"  toro malha  V={tor['V']} E={tor['E']} F={tor['F']} χ={tor['chi']}  Σdefeito={tor['defeito_total']}")
    for c in cubos: print(f"  {c['n']}-cubo k-faces {c['faces_por_dim']} χ={c['chi_fronteira']}")
    print(f"  áurea dodecaedro {aurea['diagonal_sobre_aresta']} = φ {aurea['phi']}")
    print(f"  Mandelbrot {mand['grade']} it {mand['iter']} dentro {mand['pontos_dentro']} sha {mand['sha_grade']}")
    print(f"  Sierpinski {sier['pontos']} pts dimensão {sier['dimensao_medida']} (log4/log2 = 2)")
    print(f"  Vogel {vog['angulo_aureo_graus']}° dist {vog['menor_dist_aureo']} vs 137,5° {vog['menor_dist_137_5']} (NEG)")
    print(f"  Hiperbólica Σ/π {[t['soma_angulos_sobre_pi'] for t in hip['triangulos']]}")
    print(f"  Onda 3:2:5 erro {lis['erro_fechamento']} · √2 {lis['erro_fechamento_raiz2']} (NEG)")
    print(f"  Mandelbrot cardioide desvio {mf['cardioide_multiplicador_desvio']} · bulbo {mf['bulbo2_multiplicador_desvio']} · c=0,25 preso {mf['c_0_25_preso']} · c=0,26 escapa em {mf['c_0_26_escapa_em']} (NEG)")
    print(f"  Feigenbaum centros {mf['feigenbaum_centros'][:6]}… δ {mf['feigenbaum_delta'][-4:]}")
    print(f"  Clifford {ch['clifford_raio_desvio']} · Hopf {ch['hopf_fibra_variacao_max']} (NEG {ch['NEG_circulo_nao_fibra_var']}) · Möbius {ch['mobius_normal_volta']} · Klein χ={ch['klein_chi']} · Mandelbulb casca {len(MB)} pts (visual)")
    print(f"  Pontinhos por período {pt['contagem']} · OEIS A000740 {pt['oeis_A000740']} · igual {pt['igual_oeis']}")
    print(f"  Ψ 8 fontes simetria 45° {co['psi_simetria_45_erro']} · rotação 0,3 rad {co['NEG_psi_rotacao_0_3_rad']} (NEG) · Chladni {co['chladni_degenerados_50']}")
    print(f"  Bessel J0 zeros {co['bessel_zeros']} razões {co['tambor_razoes']} · Y20 {co['Y20_norma']} Y30 {co['Y30_norma']} cruzado {co['Y20_Y30_cruzado']}")
    for k, v in LU.items(): print(f"  Lupa {k:<12} {v['tipo']:<7} dimensão por escala {v['dimensao_por_escala']} · teoria {v['teoria']}")
    print(f"  Feigenbaum parábola δ {FU['logistica_delta']} · seno δ {FU['seno_delta']} · diferença {FU['diferenca_final']}")
    print(f"  Minkowski erro Lorentz {mink['erro_max_lorentz']:.1e} · Galileu {mink['erro_max_galileu']} (NEG)")
    for k, v in jz.items(): print(f"  Seta dos zeros {k}: {v['trios']} trios ⟨r~⟩ {v['media_r']} ± {v['erro']} · GUE {v['sigma_GUE']:+}σ · Poisson {v['sigma_Poisson']:+}σ")
    print(f"  Zeros na linha: {ZL}")
    print(f"  Seta: invariante afim {SZ['afim_dif_max']} · NEG Poisson {SZ['neg_poisson_media']} · zeros locais iguais {SZL}")
    print(f"  Dimensões: politopos {DM['politopos_regulares_por_dim']} · bola máx n={DM['bola_max_em_n']} · divisão {DM['norma_multiplicativa_exata']} · vetorial {DM['produto_vetorial_exato']} · beijo {DM['beijo']} · órbitas {DM['orbita_estavel_por_dim_espacial']}")
    print(f"  Átomos: Lyman {AT['lyman_alfa_nm']} nm · níveis {AT['niveis_Ha']} · períodos {AT['periodos_madelung']} · hélio {AT['helio_variacional_Ha']} · pico A={AT['weizsacker_pico_A']}")
    print(f"  Microscópio c=i: autossemelhança {MI['autossemelhanca_por_profundidade']} · NEG sem giro {MI['NEG_sem_giro']}")
    for k, v in testes.items(): print(f"  {'OK  ' if v else 'FALHA'} {k}")
    print(f"  Atlas: {AT17}")
    if "oeis_sequencias" in RM:
        print(f"  REGISTRO OEIS {RM['oeis_sequencias']} sequências em {RM['segundos']} s · classes {RM['classes']}")
        print(f"  recorrência por ordem {RM['recorrencia_por_ordem']} · polinômio por grau {RM['polinomio_por_grau']} · NEG embaralhadas {RM['NEG_embaralhadas']}")
        print(f"  geradores {RM['geradores']['batem']}/{RM['geradores']['total']} batem · falham {RM['geradores']['falham']}")
        for n, v in RM.get("codata_derivadas", {}).items(): print(f"  CODATA {n}: calculado {v['calculado']:.10e} tabela {v['tabela']:.10e} rel {v['rel']:.1e}")
        print(f"  ECZOO {RM.get('eczoo_codigos')} códigos")
    else: print(f"  REGISTRO: {RM.get('oeis')} ({pasta_mundo})")
    for k, v in TR.items(): print(f"  {'OK  ' if v else 'FALHA'} {k}")
    print(f"REGISTRO_MUNDO {sum(TR.values())}/{len(TR)} SELO_REGISTRO {RM.get('selo_registro', '-')}")
    print(f"CAPSULA_GEOMETRIA_V1_7 {ok}/{tot} SELO_GEOMETRIA_V1_7 {selo}")
    print(f"HTML {saida / 'capsula_geometria_v1_7.html'}")
    print(FRASE); print(PSI); print(tp); print(MANDEL); print()
    return 0 if ok == tot and all(TR.values()) else 1

def medir_poliedro_faces(V):
    n = len(V); faces = set()
    for i, j, k in itertools.combinations(range(n), 3):
        nv = cross(sub(V[j], V[i]), sub(V[k], V[i]))
        if norm(nv) < 1e-12: continue
        s = [dot(nv, sub(V[q], V[i])) for q in range(n)]
        if all(x <= 1e-9 for x in s) or all(x >= -1e-9 for x in s):
            faces.add(tuple(sorted(q for q in range(n) if abs(s[q]) < 1e-9)))
    return sorted(faces)

ZEROS_BAIXO = """14.134725142
21.022039639
25.010857580
30.424876126
32.935061588
37.586178159
40.918719012
43.327073281
48.005150881
49.773832478
52.970321478
56.446247697
59.347044003
60.831778525
65.112544048
67.079810529
69.546401711
72.067157674
75.704690699
77.144840069
79.337375020
82.910380854
84.735492981
87.425274613
88.809111208
92.491899271
94.651344041
95.870634228
98.831194218
101.317851006
103.725538040
105.446623052
107.168611184
111.029535543
111.874659177
114.320220915
116.226680321
118.790782866
121.370125002
122.946829294
124.256818554
127.516683880
129.578704200
131.087688531
133.497737203
134.756509753
138.116042055
139.736208952
141.123707404
143.111845808
146.000982487
147.422765343
150.053520421
150.925257612
153.024693811
156.112909294
157.597591818
158.849988171
161.188964138
163.030709687
165.537069188
167.184439978
169.094515416
169.911976479
173.411536520
174.754191523
176.441434298
178.377407776
179.916484020
182.207078484
184.874467848
185.598783678
187.228922584
189.416158656
192.026656361
193.079726604
195.265396680
196.876481841
198.015309676
201.264751944
202.493594514
204.189671803
205.394697202
207.906258888
209.576509717
211.690862595
213.347919360
214.547044783
216.169538508
219.067596349
220.714918839
221.430705555
224.007000255
224.983324670
227.421444280
229.337413306
231.250188700
231.987235253
233.693404179
236.524229666
237.769820481
239.555477573
241.049157796
242.823271934
244.070898497
247.136990075
248.101990060
249.573689645
251.014947795
253.069986748
255.306256455
256.380713694
258.610439492
259.874406990
260.805084505
263.573893905
265.557851839
266.614973782
267.921915083
269.970449024
271.494055642
273.459609188
275.587492649
276.452049503
278.250743530
279.229250928
282.465114765
283.211185733
284.835963981
286.667445363
287.911920501
289.579854929
291.846291329
293.558434139
294.965369619
295.573254879
297.979277062
299.840326054
301.649325462
302.696749590
304.864371341
305.728912602
307.219496128
310.109463147
311.165141530
312.427801181
313.985285731
315.475616089
317.734805942
318.853104256
321.160134309
322.144558672
323.466969558
324.862866052
327.443901262
329.033071680
329.953239728
331.474467583
333.645378525
334.211354833
336.841850428
338.339992851
339.858216725
341.042261111
342.054877510
344.661702940
346.347870566
347.272677584
349.316260871
350.408419349
351.878649025
353.488900489
356.017574977
357.151302252
357.952685102
359.743754953
361.289361696
363.331330579
364.736024114
366.212710288
367.993575482
368.968438096
370.050919212
373.061928372
373.864873911
375.825912767
376.324092231
378.436680250
379.872975347
381.484468617
383.443529450
384.956116815
385.861300846
387.222890222
388.846128354
391.456083564
392.245083340
393.427743844
395.582870011
396.381854223
397.918736210
399.985119876
401.839228601
402.861917764
404.236441800
405.134387460
407.581460387
408.947245502
410.513869193
411.972267804
413.262736070
415.018809755
415.455214996
418.387705790
419.861364818
420.643827625
422.076710059
423.716579627
425.069882494
427.208825084
428.127914077
430.328745431
431.301306931
432.138641735
433.889218481
436.161006433
437.581698168
438.621738656
439.918442214
441.683199201
442.904546303
444.319336278
446.860622696
447.441704194
449.148545685
450.126945780
451.403308445
453.986737807
454.974683769
456.328426689
457.903893064
459.513415281
460.087944422
462.065367275
464.057286911
465.671539211
466.570286931
467.439046210
469.536004559
470.773655478
472.799174662
473.835232345
475.600339369
476.769015237
478.075263767
478.942181535
481.830339376
482.834782791
483.851427212
485.539148129
486.528718262
488.380567090
489.661761578
491.398821594
493.314441582
493.957997805
495.358828822
496.429696216
498.580782430
500.309084942
501.604446965
502.276270327
504.499773313
505.415231742
506.464152710
508.800700336
510.264227944
511.562289700
512.623144531
513.668985555
515.435057167
517.589668572
518.234223148
520.106310412
521.525193449
522.456696178
523.960530892
525.077385687
527.903641601
528.406213852
529.806226319
530.866917884
532.688183028
533.779630754
535.664314076
537.069759083
538.428526176
540.213166376
540.631390247
541.847437121
544.323890101
545.636833249
547.010912058
547.931613364
549.497567563
550.970010039
552.049572201
553.764972119
555.792020562
556.899476407
557.564659172
559.316237029
560.240807497
562.559207616
564.160879111
564.506055938
566.698787683
567.731757901
568.923955180
570.051114782
572.419984132
573.614610527
575.093886014
575.807247141
577.039003472
579.098834672
580.136959362
581.946576266
583.236088219
584.561705903
585.984563205
586.742771891
588.139663266
590.660397517
591.725858065
592.571358300
593.974714682
595.728153697
596.362768328
598.493077346
599.545640364
601.602136736
602.579167886
603.625618904
604.616218494
606.383460422
608.413217311
609.389575155
610.839162938
611.774209621
613.599778676
614.646237872
615.538563369
618.112831366
619.184482598
620.272893672
621.709294528
622.375002740
624.269900018
626.019283428
627.268396851
628.325862359
630.473887438
630.805780927
632.225141167
633.546858252
635.523800311
637.397193160
637.925513981
638.927938267
640.694794669
641.945499666
643.278883781
644.990578230
646.348191596
647.761753004
648.786400889
650.197519345
650.668683891
653.649571605
654.301920586
655.709463022
656.964084599
658.175614419
659.663845973
660.716732595
662.296586431
664.244604652
665.342763096
666.515147704
667.148494895
668.975848820
670.323585206
672.458183584
673.043578286
674.355897810
676.139674364
677.230180669
677.800444746
679.742197883
681.894991533
682.602735020
684.013549814
684.972629862
686.163223588
687.961543185
689.368941362
690.474735032
692.451684416
693.176970061
694.533908700
695.726335921
696.626069900
699.132095476
700.296739132
701.301742955
702.227343146
704.033839296
705.125813955
706.184654800
708.269070885
709.229588570
711.130274180
711.900289914
712.749383470
714.082771821
716.112396454
717.482569703
718.742786545
719.697100988
721.351162219
722.277504976
723.845821045
724.562613890
727.056403230
728.405481589
728.758749796
730.416482123
731.417354919
732.818052714
734.789643252
735.765459209
737.052928912
738.580421171
739.909523674
740.573807447
741.757335573
743.895013142
745.344989551
746.499305899
747.674563624
748.242754465
750.655950362
750.966381067
752.887621567
754.322370472
755.839308976
756.768248440
758.101729246
758.900238225
760.282366984
762.700033250
763.593066173
764.307522724
766.087540100
767.218472156
768.281461807
769.693407253
771.070839314
772.961617566
774.117744628
775.047847097
775.999711963
777.299748530
779.157076949
780.348925004
782.137664391
782.597943946
784.288822612
785.739089701
786.461147451
787.468463816
790.059092364
790.831620468
792.427707609
792.888652563
794.483791870
795.606596156
797.263470038
798.707570166
799.654336211
801.604246463
802.541984878
803.243096204
804.762239113
805.861635667
808.151814936
809.197783363
810.081804886
811.184358847
812.771108389
814.045913608
814.870539626
816.727737714
818.380668866
819.204642171
820.721898444
821.713454133
822.197757493
824.526293872
826.039287377
826.905810954
828.340174300
829.437010968
830.895884053
831.799777659
833.003640909
834.651915148
836.693576188
837.347335060
838.249021993
839.465394810
841.036389829
842.041354207
844.166196607
844.805993976
846.194769928
847.971717640
848.489281181
849.862274349
850.645448466
853.163112583
854.095511720
855.286710244
856.484117491
857.310740603
858.904026466
860.410670896
861.171098213
863.189719772
864.340823930
865.594664327
866.423739904
867.693122612
868.670494229
870.846902326
872.188750822
873.098978971
873.908389235
875.985285109
876.600825833
877.654698341
879.380951970
880.834648848
882.386696627
883.430331839
884.198743115
885.272304480
886.852801963
888.475566674
889.735294294
890.813132113
892.386433260
893.119117567
894.886292321
895.397919675
896.632251556
899.221522668
899.858884608
900.849739861
902.243207587
903.099674443
904.702902722
905.829940758
907.656729469
908.333543645
910.186334057
911.234951486
912.331045600
912.823999247
914.730096958
916.355000809
917.825377570
918.836535244
919.448344440
921.156395507
922.500629307
923.285719802
924.773483933
926.551552785
927.850858986
928.663659329
929.874092851
931.009211337
931.852740746
934.385306837
934.995424864
936.228649379
937.532925712
939.024300899
939.660940615
941.156999642
942.052341643
944.188035810
945.333562503
946.765842205
947.079183096
948.346646255
950.151612685
951.033248734
952.727988620
954.129719270
954.829308938
956.675479343
957.510052596
958.414593390
959.459168807
961.669572474
963.182086671
963.567040192
965.055579624
966.110754818
967.371153766
968.636301906
970.125610557
971.071491486
973.185361294
973.873078993
974.774635066
976.178502421
976.917202117
978.766671535
980.578000640
981.288615302
982.396485169
983.575076006
985.186928656
986.130515110
986.756008408
988.992622371
990.223917804
991.374294148
992.728696337
993.214580957
994.404590571
996.205336164
997.511934752
998.827547137
999.791571557
1001.349482638
1002.404305488
1003.267808179
1004.675044121
1005.543420304
1008.006704307
1008.795709901
1009.806590747
1010.569757011
1012.410042516
1013.058638098
1014.689632622
1016.060178943
1017.266402364
1018.605572519
1019.912439744
1020.917475017
1021.544344500
1022.885270912
1025.265724198
1025.707944371
1027.467693516
1028.128964255
1029.227297444
1030.897368791
1031.833180297
1032.812883035
1034.612915530
1036.195917358
1037.024707646
1038.087752241
1039.077401437
1040.264037938
1041.621528015
1043.623954350
1044.514975829
1045.107042353
1047.089817484
1047.987147490
1048.953785195
1049.996284257
1051.576571843
1053.245785158
1054.781039478
1055.002146476
1056.688847364
1057.100043660
1059.133769107
1060.139518562
1061.501304465
1062.915381508
1064.071551072
1065.121855106
1066.463223469
1067.418860121
1067.990000079
1070.535041997
1071.618623215
1072.543998011
1073.570353165
1074.747771044
1076.266625594
1076.924056066
1078.647198481
1079.809965429
1081.171002343
1082.952749723
1083.295466514
1084.183264310
1085.647831209
1086.911998990
1088.755724675
1089.795337924
1090.863191026
1091.728472967
1093.440873272
1094.284457524
1095.433084759
1096.401917795
1098.841015467
1099.360667179
1100.574460622
1101.839111169
1102.551779900
1103.732297175
1105.617188831
1106.774371676
1107.774531955
1109.158918857
1110.444142994
1111.443504765
1112.432995408
1113.397595115
1115.065359462
1116.787253881
1117.965919669
1118.684134861
1119.473247426
1121.155937676
1122.458621357
1123.101117388
1125.314729398
1125.763442429
1127.658023527
1128.430224614
1129.728996777
1130.391597896
1131.495085562
1133.708625669
1134.885654592
1135.562213975
1136.929293481
1138.151589780
1138.992341820
1140.721848172
1141.261022964
1142.858659608
1144.782299519
1145.485327517
1146.576814925
1147.501776523
1148.615277209
1149.982601028
1151.562814724
1152.943128531
1153.890303716
1154.697519535
1156.621567834
1157.432314576
1158.001609027
1159.480657019
1161.396644634
1162.487528602
1163.701031683
1164.737586351
1165.271227706
1166.943613410
1168.086271610
1169.698356885
1170.463638578
1172.120681866
1173.305687764
1174.232766856
1175.215452396
1176.632875810
1177.106304422
1179.701223502
1180.653543787
1181.267318152
1182.582270347
1183.712775296
1185.155842847
1185.875358695
1187.345161493
1188.856444298
1189.963636498
1191.482605926
1192.218611478
1193.324021427
1193.857427135
1196.034671749
1197.071786659
1198.686569105
1199.356513708
1200.532692031
1201.810334857
1203.137350861
1203.855247594
1204.985492171
1206.870499794
1208.471459950
1208.989484168
1209.898030088
1211.416115893
1212.113153066
1213.598372680
1215.389975065
1216.183722033
1217.174482498
1219.050028177
1219.614471311
1220.816347691
1221.692242483
1222.952484095
1225.018330024
1225.855020761
1227.231827641
1227.917141614
1228.793154363
1230.584603154
1231.562273878
1232.529587041
1234.277816653
1235.502548527
1236.399017466
1237.977298514
1238.457232796
1239.490807147
1240.813471785
1243.078076398
1243.538146526
1244.851433967
1245.655866188
1247.372561970
1248.063061053
1249.159887953
1250.672397276
1251.659832004
1253.673577852
1254.431328422
1255.408230645
1256.181214198
1257.541219413
1258.779233489
1260.344548316
1261.611717161
1262.556614000
1263.676732844
1264.957223007
1266.179037761
1267.200345612
1267.570571779
1270.118921886
1271.134299632
1272.083959599
1273.261144633
1274.196220889
1275.092030316
1276.842171556
1277.763091986
1279.332843317
1280.155794409
1281.828726960
1283.000491387
1283.335032139
1284.854795155
1285.695023331
1287.410026617
1289.165351533
1290.104771520
1290.417708073
1291.945870968
1293.493981557
1294.118474378
1295.365363505
1296.801110992
1298.256527068
1299.405171251
1300.490018982
1301.495516681
1302.346742379
1303.273200229
1305.401672188
1306.508393313
1307.267242108
1308.988196518
1309.421532493
1311.056570511
1311.966940608
1313.031599369
1314.052565652
1316.212112603
1317.072986035
1318.171279132
1318.947880597
1319.931082878
1321.628138552
1322.258067123
1324.224978719
1325.237624359
1325.981969630
1327.635281108
1329.043517997
1329.205018785
1330.429937120
1331.827591385
1333.673522610
1334.747329052
1335.694974526
1336.690184653
1337.688791810
1338.923164599
1340.426400457
1341.166272253
1342.608507884
1344.156044004
1345.477106261
1345.731413255
1347.519471751
1348.017238019
1349.085194014
1351.296206374
1352.210465159
1353.483338358
1353.886781972
1355.680595321
1356.605655710
1357.771742829
1358.460160399
1360.393144762
1361.393074714
1363.022328603
1363.879190797
1364.576584897
1365.493733551
1367.104090970
1368.330193308
1369.686949077
1370.973522768
1371.686553553
1373.202914562
1374.154798659
1375.302392345
1376.161779994
1377.177633642
1379.683283029
1380.148578442
1381.073977149
1382.345662978
1383.297591008
1384.444415848
1385.663777011
1387.326647663
1387.921454127
1389.565831798
1390.705490286
1391.853200443
1392.644027789
1393.433401741
1394.884184676
1396.544163124
1397.834623321
1398.837675201
1399.839472941
1400.426946297
1402.564347250
1402.973747641
1404.006292171
1405.666975059
1407.085142776
1408.136307496
1409.320681080
1410.024810726
1411.257056816
1411.965653462
1413.843148789
1415.585784795
1415.781581303
1417.102822934
1418.696963852
1419.422480946
1420.416526324
1421.850567187
1422.461310988
1424.463045670
1425.873469245
1426.645979682
1427.365671109
1428.592305876
1429.650477276
1431.218313673
1432.049740893
1433.821940737
1434.584942168
1435.692907383
1437.226721624
1438.006284842
1438.949552747
1439.622793078
1441.960987505
1442.911059581
1444.041930706
1445.072278459
1445.830084780
1447.226227100
1448.323853516
1449.488771281
1450.773561858
1451.835297999
1453.737596757
1454.226011260
1455.312091240
1456.167797608
1457.539001668
1458.393777369
1460.688270535
1461.245443345
1462.266123266
1463.286891190
1464.696903298
1465.889557614
1466.505621108
1467.703989586
1469.347649878
1470.966589127
1471.388764527
1473.020132324
1473.745649186
1474.203221566
1476.092127038
1477.435191148
1478.441395973
1479.759918706
1480.766879018
1481.964684210
1483.032959958
1484.143580882
1484.817883231
1486.171349028
1488.116337976
1489.252466946
1489.970892205
1490.670693815
1492.180090544
1493.330835421
1494.155368614
1495.768832979
1497.065505572
1497.747360933
1499.640824747
1500.351951517
1501.119324922
1502.346063292
1503.090933127
1505.261529655
1506.152986138
1507.407505164
1508.253031030
1509.280419363
1510.391797446
1511.923005459
1512.589764705
1513.589765540
1515.708343587
1516.435989719
1517.719806254
1518.414791487
1519.741009494
1520.273622220
1521.901909065
1523.486047149
1524.724892161
1525.227837234
1526.552311910
1528.040930429
1529.034456729
1529.369975365
1531.020742970
1532.222326939
1533.886977913
1535.042277471
1535.769502395
1536.620701824
1537.651062168
1539.302854856
1540.030270140
1541.742248763
1542.496522923
1544.118670055
1544.834608228
1546.091197786
1547.297581121
1547.806563802
1548.871348179
1551.273845326
1552.006872838
1552.736105330
1554.156519110
1554.921285165
1556.162987498
1557.394507018
1558.339152852
1559.781154391
1560.876475778
1562.410153180
1563.385400958
1564.177940460
1564.915788262
1566.266415602
1567.623450717
1569.022477804
1570.509277867
1571.045381486
1571.845352088
1573.806563330
1574.230915430
1575.638154952
1576.161352363
1578.118826946
1579.514055068
1580.372081625
1581.363551773
1582.329486944
1583.394693435
1584.234848066
1586.293210750
1587.004342107
1588.163404029
1589.357945950
1590.835904321
1591.293884374
1592.637167039
1593.584808189
1594.442689656
1596.484492410
1597.715895944
1598.420798550
1599.619348950
1600.048044903
1601.911946229
1602.815404794
1603.655202996
1605.521646647
1606.293418127
1607.556905212
1608.836295305
1610.003264190
1610.253823163
1611.437141270
1613.078855451
1614.710627852
1615.574608719
1616.398394842
1617.734684841
1618.537517832
1619.952501261
1620.774310821
1622.098751698
1622.977767699
1625.021856658
1625.987020164
1626.399919312
1627.755441276
1628.715316857
1629.658668955
1631.194814552
1632.798183571
1633.512516890
1634.516822662
1635.718366326
1637.089190173
1637.994643586
1638.599658304
1639.821235730
1641.899819009
1642.489779822
1644.152065960
1644.713745775
1645.573760363
1646.624866593
1648.270598223
1649.118535409
1650.416988983
1651.732693341
1652.671065900
1654.205896759
1654.726652393
1655.822775677
1657.114236400
1657.567101179
1660.019980338
1660.860056833
1661.836892884
1662.377202549
1664.057265418
1664.968004486
1665.877640414
1667.241125052
1668.368229327
1669.669728452
1671.047182433
1671.984259334
1672.963370831
1673.687445334
1674.648462097
1676.362486324
1677.691227142
1678.630368091
1680.077946717
1680.504770113
1681.812320174
1683.273289261
1684.171656837
1684.558863253
1686.421121948
1688.080142693
1688.933868510
1689.703154256
1691.051559917
1691.515192892
1693.053020930
1694.017564653
1695.832554474
1696.654997440
1697.342514287
1699.229547188
1699.966817267
1700.820303245
1701.825550997
1702.923249764
1704.291412427
1706.256032432
1706.615665035
1707.912312493
1708.512116178
1709.780842299
1711.137603259
1712.155397654
1713.055341728
1714.717145255
1715.825283040
1716.769983717
1717.974485066
1718.954152499
1719.724469322
1720.498070948
1722.844661740
1723.532822631
1724.733958738
1725.638628020
1726.605700740
1728.166506761
1728.644486480
1730.023872545
1731.014193762
1732.430169859
1733.840825021
1735.175466021
1735.624715343
1736.305662733
1737.893884787
1738.783237589
1740.169115680
1741.779167809
1742.467680721
1743.426436859
1744.721511938
1746.097498596
1746.595456627
1747.781695528
1748.563987381
1750.822818490
1751.617794946
1752.511511141
1753.661355243
1754.763369874
1755.169694068
1757.046518461
1757.984077033
1759.240085647
1760.215166243
1761.854899939
1762.497688871
1763.719121496
1764.591476849
1765.400493992
1766.676243599
1768.295971136
1769.940952052
1770.243677312
1771.212944984
1772.328000364
1773.894915511
1774.660430990
1775.341987574
1777.255860224
1778.041734762
1779.552270809
1780.665228493
1781.355637723
1782.439067320
1783.084829520
1784.607946397
1786.342201179
1787.049273087
1788.215123480
1789.242179964
1790.449562370
1791.254409819
1792.616102735
1793.525390652
1794.178482007
1796.465140537
1797.376335671
1798.147067458
1799.231647210
1800.024724020
1801.309636945
1802.301283491
1803.796843813
1804.904160975
1806.289667019
1806.578391751
1808.714431865
1809.119273788
1810.108892988
1810.873719159
1812.420077002
1814.024140348
1814.973082363
1816.338611220
1816.758023365
1817.710608563
1819.260334099
1820.187882187
1821.305708365
1822.427671440
1823.766265896
1825.213676893
1825.915683615
1826.795455271
1828.211270500
1828.621091758
1829.832529710
1831.936379902
1832.984940244
1833.273239033
1834.721559749
1835.883754438
1836.827672516
1838.086943306
1838.640288708
1840.195563473
1841.478582571
1842.875955279
1843.771057743
1844.759043650
1845.417534146
1846.353253421
1848.330980622
1848.722760911
1850.601184048
1851.400361995
1852.342204733
1853.519342921
1854.855632116
1855.592934937
1856.389179154
1857.498074815
1859.495271569
1860.541388109
1861.379671547
1862.121464929
1863.425464845
1864.353981336
1865.367433794
1866.836547019
1868.085190999
1868.706745684
1870.421471768
1871.416043098
1872.441566428
1872.865667638
1874.508361413
1874.913774010
1877.095064167
1878.022251483
1879.153303090
1880.082325419
1880.611766480
1882.321974797
1883.408724270
1884.005778350
1885.198075130
1887.053894807
1887.808841417
1888.938182637
1890.348128614
1890.612128588
1891.678510540
1892.867701336
1894.558537572
1895.697155654
1896.585494347
1897.513692860
1898.829372819
1900.006144829
1900.571884272
1901.891305751
1902.805059207
1904.089325323
1906.102756198
1906.597678004
1907.332780124
1908.433063045
1909.465930026
1910.733659616
1911.704690943
1913.182489776
1914.352300052
1915.054629333
1916.606371840
1917.344704042
1918.786498910
1919.207778398
1919.937457371
1922.101625622
1923.280837936
1924.055831101
1925.231987975
1926.211583080
1926.820092795
1928.417518550
1929.487560181
1930.258387180
1931.760069437
1932.875754550
1934.416436369
1934.907943434
1935.924848804
1936.873093814
1937.968633498
1939.050029151
1940.977326706
1941.822862216
1942.633568692
1943.367947449
1945.153796306
1945.922716949
1946.609945362
1947.917047738
1949.030030074
1950.743201553
1951.536695873
1952.850129212
1953.448556325
1954.418588175
1955.315809284
1956.848164578
1958.314403555
1958.851883463
1960.418845269
1961.359277880
1962.233571849
1963.621184573
1964.357390938
1965.377829505
1966.117658574
1968.471602019
1969.047617547
1970.305009517
1970.855547580
1971.970312805
1973.182663406
1974.347201910
1975.080610302
1977.173943698
1977.271446200
1978.801448168
1980.371772287
1980.910043091
1981.748768897
1982.663279195
1983.923804622
1985.416540175
1986.757107716
1987.873473361
1988.251876807
1989.702002708
1990.478352526
1992.001706394
1992.784987875
1993.577493138
1995.168739612
1996.796176966
1997.390914060
1998.279006926
1999.545764176
2000.434515302
2000.929620689
2002.896408374
2004.139669233
2005.077848124
2005.900934886
2007.125180170
2008.418240330
2009.176634123
2010.153324768
2011.020705074
2012.538935477
2013.872097714
2015.186728609
2016.029638032
2016.800075656
2017.386767252
2019.264600216
2019.884367140
2021.196042769
2022.545617685
2023.572911777
2024.488262158
2025.878906202
2026.738258912
2027.573317056
2028.582459354
2029.385479551
2031.750550691
2032.420780856
2033.017892746
2034.554828789
2035.077440096
2036.527526483
2037.217111094
2038.841738251
2039.443218740
2040.839119673
2042.344586251
2043.217116563
2044.121593292
2045.037320860
2045.802760432
2047.098336346
2048.454094066
2049.847525606
2050.906055385
2051.718388196
2052.407790192
2054.059916898
2055.180267326
2055.572602899
2056.620866690
2058.450651119
2059.448021744
2060.868247208
2061.367059202
2062.572650920
2063.283559498
2064.304867700
2065.832672282
2066.985229378
2068.345638527
2068.669941083
2070.504717593
2071.377083170
2071.990454815
2073.397603716
2074.171064902
2075.028065545
2077.117570137
2078.155484639
2078.939288115
2079.567628462
2080.910343458
2081.799686564
2083.300276859
2083.779992550
2085.389813692
2086.580318534
2087.473340988
2088.712281199
2090.036206757
2090.447550027
2091.221580661
2092.473218110
2094.335917469
2095.138256660
2096.346529979
2097.371606357
2097.951922200
2099.311651265
2100.593745237
2101.135489459
2102.535100215
2103.390454809
2105.372206592
2105.994704339
2107.172362432
2107.617911408
2108.938384889
2109.963143181
2110.822371848
2112.907087523
2113.483966448
2114.396137326
2115.506602795
2116.900056068
2117.722399441
2118.618646217
2119.456428469
2120.691562592
2122.465151175
2123.344042303
2124.370368738
2125.512400029
2125.958784840
2126.975711193
2128.752290554
2129.406080228
2130.555102283
2132.080620993
2132.798516468
2134.154933985
2134.950772504
2136.086897525
2136.967470548
2137.509940526
2139.380759985
2140.949362639
2141.710035960
2142.355043196
2143.374444181
2144.895337431
2145.505753734
2146.625894476
2147.785367346
2149.151849383
2149.910639858
2151.776885116
2152.390226597
2153.011964165
2154.263623952
2154.935345848
2156.394727256
2157.856489565
2158.878072291
2159.902286017
2160.853062328
2161.692172189
2163.107122286
2164.049720356
2165.011437174
2165.503949023
2167.693444255
2168.890615852
2169.263829283
2170.787074973
2171.396361926
2172.250962828
2173.528296969
2174.745020803
2176.204119466
2176.939451699
2178.004209155
2179.232185030
2180.495318259
2181.252367011
2181.725783030
2183.330584017
2184.103190761
2185.965528321
2187.085690959
2187.798455878
2188.558763203
2189.497072903
2191.093363046
2191.778017401
2192.826770540
2194.231530050
2195.231687681
2196.715977667
2197.258747040
2198.687512684
2199.302965321
2200.351020913
2200.915953026
2203.277453731
2203.906364584
2204.997801755
2205.855761246
2207.172161915
2207.802741337
2209.153744400
2210.208014989
2210.850941099
2212.343568400
2213.700256248
2214.949925632
2215.820565691
2216.296375888
2217.469375116
2218.521006913
2219.799815698
2220.852158849
2222.636604588
2223.055057919
2223.777772507
2225.564645117
2226.332734406
2227.246229377
2227.970573882
2229.127958910
2230.898690856
2231.977154074
2232.924853869
2233.720222250
2234.814934531
2235.546662136
2236.773643845
2238.154799519
2239.167743960
2240.021209470
2241.536186524
2242.621180159
2243.373668419
2244.370701700
2245.565286531
2246.016558178
2247.364431251
2249.550198574
2249.770766553
2251.046641942
2251.845318339
2252.678432674
2254.562246994
2254.759079001
2255.824565572
2257.346384683
2258.501847291
2259.517842057
2260.890259417
2261.660064449
2262.674430648
2262.878305381
2264.676399706
2265.768446115
2267.384501068
2267.879175337
2269.226998262
2269.919103217
2271.326282468
2272.049015701
2273.347534053
2273.956289146
2275.068664776
2277.079317757
2278.012628393
2278.525942156
2279.507305841
2280.870719853
2281.356483615
2282.690375138
2284.056011459
2285.222242365
2286.149814141
2287.046158671
2288.578849446
2289.336284710
2290.241458211
2291.097663612
2291.928901252
2293.896145106
2294.687918412
2296.115091188
2296.998522473
2297.372647580
2298.612363366
2299.961577620
2301.234125799
2301.454840352
2303.295481983
2304.305138670
2305.508356789
2306.517733070
2307.355553370
2308.210284635
2309.370358240
2309.931122384
2312.047996450
2313.190914171
2313.689359967
2314.621182114
2316.049454720
2316.962494505
2317.851531864
2318.826035336
2320.088523204
2320.949531629
2322.812632607
2323.534274241
2324.512455232
2325.557096492
2325.903015928
2327.376855820
2328.634875101
2329.705723406
2331.013110290
2331.942707806
2332.987765433
2333.720863374
2335.531712574
2335.867153806
2336.621036786
2337.761730159
2339.615683896
2340.826726707
2341.324596186
2342.654041658
2343.259158955
2344.311216236
2345.570483634
2346.464119530
2347.934254642
2348.843423633
2349.730054258
2351.455046928
2352.195701503
2352.750870075
2353.912135852
2354.951081235
2355.810813978
2357.608315920
2358.904705198
2359.434859076
2360.314285090
2361.342541642
2362.718317923
2363.495617654
2364.751176089
2365.191515064
2367.249219843
2367.957701823
2369.220577767
2370.093390284
2371.100747930
2371.938137795
2372.440347260
2374.444230718
2375.543967037
2376.355463516
2377.755407914
2378.212961680
2379.726502950
2380.545657219
2381.500123710
2382.530830566
2383.356013916
2384.965071641
2386.430937110
2387.299084122
2387.813568556
2388.748207635
2389.955988114
2391.260549872
2391.754982337
2393.630593292
2394.485367856
2395.270169995
2396.603878763
2397.791643762
2398.558311383
2399.433832906
2400.152356522
2401.482998376
2403.418798445
2403.975315149
2404.921593490
2406.253988718
2406.732851182
2407.715910422
2409.441502352
2409.881602683
2411.126193381
2412.222935837
2413.976123195
2414.379879801
2415.576893466
2416.534054628
2417.278087422
2418.229443267
2419.507917163
2421.142943993
2422.152084925
2422.996230123
2423.504146889
2425.124760213
2426.193437542
2426.907064294
2427.640896949
2429.185595990
2430.265812636
2431.611135096
2432.727569299
2433.705896805
2433.916873238
2435.348894365
2436.191600375
2437.794076108
2438.671790794
2439.927127219
2440.826160291
2441.929836550
2443.033560058
2443.775436396
2445.154381015
2445.744952101
2446.398523306
2448.988312286
2449.231032009
2450.503650580
2451.181708310
2452.283365741
2453.257485812
2454.300561842
2455.482288384
2456.514551841
2457.907999090
2458.546799837
2460.013579466
2461.202295375
2461.731628648
2462.464294914
2463.569667295
2464.927816361
2466.183097013
2467.640860784
2468.186816301
2469.336263892
2469.781485032
2471.539297742
2472.336417589
2473.107124735
2474.237849734
2475.539353861
2477.021755096
2478.014854025
2478.397597583
2479.977351981
2480.433606985
2481.356767280
2482.683411519
2484.503238275
2485.087590537
2485.785620712
2487.333836443
2488.113831754
2489.261157452
2490.051090516
2491.105516422
2491.907473934
2493.489295449
2494.866177828
2495.846840420
2496.485336703
2497.648465247
2497.969973967
2499.862042821
2500.564386412
2501.577744672
2503.185227212
2504.008933659
2504.772152511
2506.305351937
2507.151885648
2507.871039580
2508.766046104
2509.652997441
2511.660189787
2512.538220985
2513.579517021
2514.259859060
2515.286482925
2516.571049143
"""
ZEROS_ALTO = """74920.827498994
74921.929793958
74922.594175201
74922.961571349
74923.661332358
74924.024245367
74925.042257749
74925.650874747
74925.880008796
74926.540803766
74927.602547981
74928.154278565
74928.972602292
74929.812159119
74930.532575639
74931.123737666
74931.329011169
74932.232373185
74932.896827988
74934.028028614
74934.206305841
74934.988164151
74935.466144786
74935.956356831
74936.700837971
74937.575564922
74938.307650585
74939.124903614
74939.697764292
74940.791695409
74941.028428231
74941.808110084
74942.310537995
74942.601394079
74943.504402819
74944.199927939
74944.968984631
74945.744824283
74946.102216062
74947.106451125
74947.607733171
74948.503321090
74948.907867119
74949.967871463
74950.406897472
74950.997462495
74951.846050134
74952.387889485
74952.815563051
74953.698006292
74954.295294163
74954.717237876
74955.081491290
74956.937371869
74957.326729750
74957.843013643
74958.438697151
74959.032619467
74959.676941570
74960.465205594
74960.886181394
74961.688666682
74962.481129492
74962.840974030
74963.700065358
74964.243726011
74965.195017565
74965.520785337
74966.452507043
74967.329894711
74967.806014717
74968.554732512
74969.444146432
74969.818815117
74970.328915278
74970.790707994
74971.406638595
74972.478950196
74972.813063653
74973.911644912
74974.449349641
74975.118341072
74976.263144893
74976.554803299
74977.014059893
74977.829891922
74978.214582550
74979.113582759
74980.074814125
74980.554391206
74980.922972858
74981.632248095
74982.186833427
74982.928972157
74983.868202046
74984.673058243
74985.434060567
74986.196397862
74986.455335058
74987.112290830
74987.778866589
74988.573073488
74988.998038741
74989.661031511
74990.148594503
74991.239300106
74991.781122294
74992.780133631
74993.286744194
74993.872438609
74994.416690321
74995.087870989
74996.373653709
74996.632724224
74997.066418686
74997.726680913
74998.585337064
74999.281414803
74999.425570103
75000.370571881
75000.929763403
75002.152665286
75002.641240572
75003.681828694
75004.069448352
75004.523975044
75005.225415037
75005.969252669
75006.174175497
75007.110436578
75008.027724965
75008.629185920
75009.165224709
75009.748615136
75010.274873822
75011.624899398
75012.009693704
75012.660237862
75013.170337965
75014.224330259
75014.638579181
75015.451182041
75015.964896337
75016.466317490
75016.975725159
75017.509594351
75018.569133802
75019.219473787
75020.303830951
75020.919480803
75021.236334711
75022.060692752
75022.771956685
75023.209797510
75023.783339728
75024.871054586
75025.255403585
75025.883841949
75026.433669762
75027.389073389
75027.872056075
75028.572649684
75029.025531196
75030.180696937
75031.060173354
75031.611593251
75032.157018794
75032.606516576
75033.263238734
75033.866300750
75034.492049689
75035.330658638
75035.898106244
75036.364891139
75037.366483892
75038.393287363
75038.928115603
75039.150229287
75040.341109625
75040.660992165
75041.135489274
75042.204908905
75042.799400169
75043.569330126
75044.003069279
75044.428481409
75045.232653317
75045.622603400
75046.653561309
75047.733444991
75048.331062455
75048.826329463
75049.389335034
75050.370309333
75050.892224122
75051.257893230
75051.911703883
75052.414328798
75053.285664646
75054.343077508
75054.721104902
75055.175323343
75056.174536489
75056.821005957
75057.477498313
75058.116240184
75059.013108188
75059.493535049
75060.408980776
75060.656782203
75061.332631643
75062.041653602
75062.779884633
75063.070831534
75063.894196571
75064.664600813
75065.724198320
75066.482437488
75067.214872059
75067.535984705
75068.038650604
75068.409923304
75069.700768893
75070.138702221
75070.738699172
75071.497101267
75072.080593396
75072.614237975
75073.309055023
75074.426509778
75074.687391134
75075.527612590
75076.309996813
75077.253569257
75077.536082723
75078.300472952
75078.877674923
75079.315779244
75080.123608755
75080.611795751
75081.015643055
75082.470740324
75083.041140527
75083.391844892
75084.602142922
75084.732928916
75085.741659750
75086.280168513
75086.780815011
75087.606729717
75088.008162758
75089.126083188
75089.565888391
75090.163112360
75090.694798259
75091.154850866
75092.055328053
75093.148982919
75094.047199306
75094.299215289
75094.999086996
75095.809455557
75096.195017864
75096.755212277
75097.545430109
75097.978637638
75099.022844895
75099.389791729
75100.045331162
75101.067681157
75101.763592308
75102.547033126
75102.846419234
75103.507781766
75104.254640881
75105.216252240
75105.768106086
75106.612426637
75106.859429991
75107.067888949
75108.210098129
75108.889633919
75109.391521735
75110.155079700
75111.247009356
75112.053374593
75112.401396394
75113.060980745
75113.784302364
75114.339800927
75114.739338801
75115.370708819
75116.539185140
75116.906821197
75117.552279147
75118.364166324
75118.916752452
75119.456857747
75120.395991741
75121.254504927
75121.844565339
75122.582616787
75122.979545263
75123.626333488
75124.568497354
75125.050593147
75125.548869402
75125.967805187
75126.686905332
75127.543917412
75128.709399475
75129.366461884
75129.763731904
75130.468491790
75131.027970904
75131.791465304
75132.292258564
75133.034350138
75133.818087665
75134.424419030
75134.918977440
75135.649924784
75136.297082778
75136.751383398
75137.905833519
75138.476284618
75138.954113351
75140.193337009
75140.783163680
75141.242190492
75141.544489587
75142.367960820
75142.895524358
75143.448777388
75144.457862971
75145.070952753
75145.655231000
75146.382620801
75147.219072991
75148.242985034
75148.471303091
75149.027844171
75149.585079880
75150.698555329
75151.195967472
75151.856796440
75152.369141519
75153.198819398
75153.669748371
75154.073836440
75154.744511783
75155.959671583
75156.818348509
75157.440448051
75157.968669511
75158.492499472
75159.173296660
75159.747842866
75160.657810976
75161.086656733
75161.371935012
75162.469065785
75163.110593487
75164.120361153
75164.273891659
75165.312152888
75165.666481988
75166.618476966
75167.359763283
75168.009922836
75168.751129245
75169.125172506
75169.965209071
75170.353627546
75171.040300070
75171.611619318
75172.490945029
75172.809303157
75174.203519066
75174.633213845
75175.474027670
75176.170491432
75176.623565438
75177.147294671
75177.807005289
75178.179497799
75179.499922931
75180.035380099
75180.534286171
75181.097553392
75181.394913621
75182.790118959
75183.153178371
75183.922766210
75184.905752336
75185.337483523
75185.910292251
75187.015814552
75187.337465466
75187.751720256
75188.334157417
75189.169723026
75189.576797837
75190.539729237
75191.180548637
75192.281438181
75192.812801550
75193.336858675
75193.855347768
75194.680741709
75195.352717186
75196.114828551
75196.553876960
75197.234331313
75197.999186360
75198.549759568
75199.195003007
75199.962315091
75200.258409851
75201.045115912
75202.567815296
75202.852450138
75203.555396858
75204.055104976
75204.622834310
75205.274850523
75205.842933847
75206.696303441
75207.043946735
75207.886774588
75208.783658180
75209.183486240
75209.929575321
75210.937913172
75211.674108123
75211.776541235
75212.814886424
75213.177051267
75214.358047725
75214.953453501
75215.170793218
75216.239506439
75216.380399513
75216.912834001
75217.734936164
75218.803404900
75219.729833023
75219.934642685
75220.987787920
75221.586081174
75222.244427070
75222.734192412
75223.166263146
75223.910986799
75224.718934754
75225.286235815
75226.104885687
75226.951872414
75227.027210690
75227.974820310
75228.743507670
75229.588745816
75230.009771942
75231.115539944
75231.751068791
75232.127001726
75232.536402012
75233.347613282
75234.143124707
75234.769607109
75235.004031370
75235.812648935
75236.652360992
75237.853384071
75238.494146411
75238.831626066
75239.457656050
75240.017696244
75240.774634173
75241.397394655
75242.313582427
75242.956843745
75243.181141692
75244.098004870
75244.664018237
75245.327990720
75245.874798687
75247.001136564
75247.524651434
75248.404667134
75249.106358660
75249.455620330
75250.358074626
75251.005692634
75251.427440102
75251.554249700
75252.602374663
75253.609660917
75254.172648086
75254.738968944
75255.610815665
75256.242912794
75256.866303804
75257.884684468
75258.134570631
75258.775336558
75259.431291454
75260.479122911
75260.882681944
75261.559844921
75262.007307732
75262.501208344
75263.484649261
75263.806067164
75265.116200592
75265.949183715
75266.469812389
75267.093220116
75267.396994924
75268.200236485
75269.002477520
75269.243636796
75270.228007899
75270.919759715
75271.461187370
75271.884477933
75273.139095353
75273.578040894
75274.434232773
75274.739676593
75275.445142964
75276.693559087
75277.056854129
75277.761592051
75278.185884880
75278.998090461
75279.197278604
75280.221362543
75280.772991471
75281.190148631
75282.395321380
75283.135469745
75283.776883326
75284.531078965
75285.079566827
75285.661873380
75286.173738864
75286.850210015
75287.580767753
75288.141054853
75289.297691453
75289.591100286
75290.101912166
75290.662036706
75291.369957913
75292.563274961
75293.280785832
75293.672358377
75294.462688967
75295.112055809
75295.744378873
75296.361180453
75296.920943441
75297.498741767
75298.132655674
75298.513357831
75299.780741829
75300.546215283
75300.998741764
75301.796373785
75302.734859161
75302.995698639
75303.292875502
75304.585360317
75305.093131293
75305.826271272
75306.322667135
75306.826756596
75307.550612239
75308.264293100
75308.918517905
75309.469174980
75310.375191767
75311.380289635
75311.924081617
75312.863214385
75313.085440938
75313.574854544
75314.098755406
75314.958183020
75315.688287739
75316.299474620
75317.010831540
75317.665136302
75318.231272993
75319.360005275
75319.696998713
75320.559137293
75321.009453017
75321.944971065
75322.385509210
75323.205291321
"""

if __name__ == "__main__":
    sys.exit(principal())
# DECLARAÇÃO TPL DE USO: nunca para guerra, dano ao humano ou destruição mútua assegurada;
# ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.
# O que permanece quando tudo muda.
