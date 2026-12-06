"""Каталог исходной сортировки и параметры примеров работы № 346."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
PHOTOS = DATA / "photos"
CLEAN = PHOTOS / "обработанные_фото"
MARKED = PHOTOS / "доп_разметка"
MODE_DIRS = {
    "Kmu2": "K_mu_2",
    "Kpi2": "K_pi_2",
    "Kpi3": "K_pi_3",
    "Kpi3s": "K_pi_3_",
    "Kmu3": "K_mu_3",
    "Ke3": "K_e_3",
}

# Масштаб отпечатка и пространственный пробег по этим фото не калиброваны.
SCALE = None

# Границы внешней рамки на высоте вершины в координатах разметки (ширина
# обзорного изображения 1000 px). Для условной оценки считаем, что рамка
# соответствует длине рабочей камеры 104 см.
events = [
    dict(frame="IMG20261117170836", mode="Kmu2", n_gamma=None, L_cm=None,
         kaon_stops=None, example_for="mu2", frame_edges_x=(184, 868),
         note="Есть размеченный загиб на конце. Входящая и обратная линии "
              "почти совпадают в проекции, положение вершины требует проверки."),
    dict(frame="IMG20261117170731", mode="Kpi2", n_gamma=None, L_cm=None,
         kaon_stops=None, example_for="pi2", frame_edges_x=(78, 900),
         note="Выделен только фрагмент заряженного трека. Две области γ? "
              "остаются кандидатами, а конец трека и остановка не установлены."),
]


def load_catalog():
    """Вернуть записи исходной сортировки, доступные также без тяжёлых фото."""
    catalog = json.loads((DATA / "event_catalog.json").read_text(encoding="utf-8"))
    if not catalog or len({row["source"] for row in catalog}) != len(catalog):
        raise ValueError("Каталог пуст или содержит повторяющиеся пути.")
    if any(row["mode"] not in MODE_DIRS for row in catalog):
        raise ValueError("Каталог содержит неизвестную моду.")
    return catalog
