import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

COLORS = {"M": "red", "V": "blue", "B": "black"}

def plot_cp(fold, labels=True, faces=True, save_path=None):
    coords = fold["vertices_coords"]
    fig, ax = plt.subplots(figsize=(297 / 25.4, 210 / 25.4))   # 毫米换成英寸
    if faces:                                                   # 可选：把每个面填上浅色并标面号
        for k, face in enumerate(fold["faces_vertices"]):
            pts = [coords[v] for v in face]
            ax.add_patch(Polygon(pts, closed=True, facecolor="orange", alpha=0.15))
            cx = sum(p[0] for p in pts) / len(pts)
            cy = sum(p[1] for p in pts) / len(pts)
            ax.text(cx, cy, f"f{k}", ha="center", va="center", fontsize=9)
    for (a, b), asg in zip(fold["edges_vertices"], fold["edges_assignment"]):
        (x1, y1), (x2, y2) = coords[a], coords[b]
        ax.plot([x1, x2], [y1, y2], color=COLORS[asg], linewidth=1.5)
    if labels:
        for i, (x, y) in enumerate(coords):
            ax.annotate(str(i), (x, y), textcoords="offset points", xytext=(3, 3), fontsize=8)
    ax.set_aspect("equal")        # x、y 同比例，否则平行四边形会被拉变形
    ax.margins(0.03)
    ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
    if save_path:
        fig.savefig(save_path)
    else:
        plt.show()

def export_pdf_1to1(fold, save_path):
    coords = fold["vertices_coords"]

    # A4 landscape: 297 × 210 mm
    page_width = 297
    page_height = 210

    fig = plt.figure(
        figsize=(page_width / 25.4, page_height / 25.4)
    )

    # Create axes covering the entire page
    ax = fig.add_axes([0, 0, 1, 1])

    # Set physical coordinate limits
    ax.set_xlim(0, page_width)
    ax.set_ylim(0, page_height)

    # Preserve physical proportions
    ax.set_aspect("equal")

    # Draw crease lines
    for (a, b), asg in zip(
        fold["edges_vertices"],
        fold["edges_assignment"]
    ):
        x1, y1 = coords[a]
        x2, y2 = coords[b]

        ax.plot(
            [x1, x2],
            [y1, y2],
            color=COLORS[asg],
            linewidth=0.5
        )

    # Hide axes
    ax.axis("off")

    # Export PDF
    fig.savefig(save_path)
    plt.close(fig)

if __name__ == "__main__":

    from src.fold_io import load_fold

    fold = load_fold(
        "tests/data/miura_fold_4x4.fold"
    )

    export_pdf_1to1(
        fold,
        "miura_A4_1to1.pdf"
    )