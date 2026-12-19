# O que permanece quando tudo muda.
# DECLARAÇÃO TPL DE USO: nunca para guerra, dano ao humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.
"""Blind-reproduction checker. Usage: python conferir.py minha_resposta.json
Compares each of your values with the published sha256 commitment, without showing the reference value."""
import sys, json, hashlib
C = json.load(open("compromissos.json", encoding="utf-8"))
R0 = json.load(open(sys.argv[1], encoding="utf-8"))
R = R0.get("chaves", R0); autor = R0.get("modelo", sys.argv[1])
ok = 0
for k, h in sorted(C["compromissos"].items()):
    if k not in R: print(f"FALTA       {k}"); continue
    v = json.dumps(R[k], separators=(",", ":"))
    igual = hashlib.sha256(f"{C['sal']}|{k}|{v}".encode()).hexdigest() == h
    ok += igual; print(f"{'REPRODUZIDO' if igual else 'DIVERGE    '} {k} = {v}")
print(f"\nTOTAL {ok}/{len(C['compromissos'])} · modelo/autor: {autor}")
print("O que permanece quando tudo muda.")
print("Ψ(r) = Σₖ₌₁⁸ cos(2π·|r − sₖ| / λₖ + φₖ)")
print("M = { c ∈ ℂ : z₀ = 0, zₙ₊₁ = zₙ² + c, |zₙ| ≤ 2 para todo n }")
# DECLARAÇÃO TPL DE USO: nunca para guerra, dano ao humano ou destruição mútua assegurada; ferramenta baseada no amor, na vida, na paz e no aproveitamento humano, para a evolução humana.
