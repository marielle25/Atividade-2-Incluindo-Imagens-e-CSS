import json
import os

# pesos por questão
pesos = {
    "q1": 1,
    "q2": 1,
    "q3": 1,
    "q4": 1,
    "q5": 1
}

# estrutura para acompanhar resultados
resultado = {
    "q1": [],
    "q2": [],
    "q3": [],
    "q4": [],
    "q5": []
}

with open("report.json") as f:
    data = json.load(f)

# percorre cada teste
for test in data["tests"]:
    nome = test["nodeid"].lower()

    for q in resultado.keys():
        if q in nome:
            resultado[q].append(test["outcome"])

# cálculo da nota
nota_total = 0

print("\n========= RESULTADO POR QUESTÃO =========")

for q, outcomes in resultado.items():
    if len(outcomes) == 0:
        continue

    total = len(outcomes)
    passed = outcomes.count("passed")

    proporcao = passed / total
    pontos = proporcao * pesos[q]

    nota_total += pontos

    status = "✅" if passed == total else "❌"

    print(f"{status} {q.upper()}: {passed}/{total} testes passaram → {pontos:.1f} pts")

print("\n=========================================")
print(f"🎯 NOTA FINAL: {nota_total:.1f}/10")
print("=========================================\n")

# salvar nota para o GitHub Actions
with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
    f.write(f"nota={nota_total:.1f}\n")