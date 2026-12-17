"""Teste local das funções do notebook com as duas planilhas fictícias."""
import ast
import json
import re
import tempfile
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

raiz = Path(__file__).resolve().parent
nb = json.loads((raiz / "notebooks/experimento_pisa.ipynb").read_text())

def fonte(i):
    return "".join(nb["cells"][i]["source"])

for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        ast.parse("".join(cell["source"]))
CONFIG = ast.literal_eval(next(t.value for t in ast.parse(fonte(3)).body
    if isinstance(t, ast.Assign) and getattr(t.targets[0], "id", "") == "CONFIG"))
CONFIG["pasta_drive"] = str(raiz / "dados")
# Executa apenas a leitura e o preparo local. Sem instalação, Drive ou modelo.
with tempfile.TemporaryDirectory() as pasta:
    RAIZ_SAIDA = Path(pasta)
    exec(fonte(7))
    assert len(df) == 30 and df.cenario_id.nunique() == 15 and df[ALVO].sum() == 15
    exec(fonte(17).split("dist_folds =")[0])
    exec(fonte(20).split("AUDITORIA =")[0])
    for j in range(5):
        treino = df[df.fold != j]
        teste = df[df.fold == j]
        for s in range(3):
            ex = escolher_exemplos(treino, 2, 42 + j + 1000*s)
            assert len(ex) == ex.cenario_id.nunique() == 4 and ex[ALVO].sum() == 2
            assert set(ex.cenario_id).isdisjoint(teste.cenario_id)
            assert montar_prompt(teste.iloc[0], ex).count("### Exemplo") == 4
    assert interpretar_saida(resposta_json(df.iloc[0]))[1] == "completa"
    assert interpretar_saida("sem resposta")[1] == "sem_json"
print("OK • 30 itens sintéticos, 15 cenários, 5 partições, 15 seleções e leitura de JSON.")
