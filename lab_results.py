"""Сохранение и загрузка результатов пяти лабораторных."""

import json
from pathlib import Path

import pandas as pd


RESULTS_DIR = Path(__file__).resolve().parent / "results" / "comparison"
LABS = {
    1: "KNN",
    2: "Линейные модели",
    3: "Дерево",
    4: "Случайный лес",
    5: "Градиентный бустинг",
}


def export_lab_results(lab, iris_results, olist_results):
    """Записывает две итоговые таблицы в файл лабораторной."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    data = {
        "iris": iris_results.rename_axis("model").reset_index().to_dict(orient="records"),
        "olist": olist_results.rename_axis("model").reset_index().to_dict(orient="records"),
    }
    path = RESULTS_DIR / f"lab{lab}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def load_lab_results():
    """Читает результаты пяти лабораторных для сравнения."""
    results = []
    for lab, algorithm in LABS.items():
        path = RESULTS_DIR / f"lab{lab}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        results.append({
            "lab": lab,
            "algorithm": algorithm,
            "iris": pd.DataFrame(data["iris"]).set_index("model"),
            "olist": pd.DataFrame(data["olist"]).set_index("model"),
        })
    return results
