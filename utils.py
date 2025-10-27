from ultralytics.utils.plotting import Annotator
from PIL import Image
import numpy as np
from tabulate import tabulate
from pathlib import Path

def get_output_image(result, pid_path):
    class_colors = {
        "valvula_borboleta": (255, 69, 0),
        "valvula_esfera": (50, 205, 50),
        "valvula_gaveta": (30, 144, 255),
        "valvula_globo": (255, 215, 0),
        "valvula_retencao": (148, 0, 211),
    }

    result_img = result.orig_img.copy()        
    annotator = Annotator(result_img, line_width=2, font_size=12)

    label_positions = []

    for box, cls_id, conf in zip(result.boxes.xyxy, result.boxes.cls, result.boxes.conf):
        class_name = result.names[int(cls_id)]
        color = class_colors.get(class_name, (255, 255, 255))
        annotator.box_label(box.tolist(), label=f"{class_name} {conf:.2f}", color=color, txt_color=(0,0,0))

    final_img_pil = Image.fromarray(annotator.result())
    final_img_pil.show()

    output_path = Path("data/output") / f"{pid_path.stem}_detection.jpg"
    output_path.parent.mkdir(exist_ok=True)
    final_img_pil.save(output_path)


def get_metrics(result):
    all_ids_valves_detected = result.boxes.cls.cpu().numpy().astype(int)
    confs_valves_detected = result.boxes.conf.cpu().numpy()
    names_valves_detected = result.names

    ids_valves, amount = np.unique(all_ids_valves_detected, return_counts=True)

    avg_confs = np.array([confs_valves_detected[all_ids_valves_detected == c].mean() for c in ids_valves])

    metrics = [
        [names_valves_detected[c].split("_")[1].title(), int(n), round(conf, 2)]
        for c, n, conf in zip(ids_valves, amount, avg_confs)
    ]

    metrics_table = tabulate(
        metrics,
        headers=["Válvula", "Quantidade", "Confiança Média"],
        tablefmt="fancy_grid",
        numalign="right",
        stralign="center",
        colalign=("center", "center", "right")
    )

    print(metrics_table)