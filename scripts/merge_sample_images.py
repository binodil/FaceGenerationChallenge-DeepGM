import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from pathlib import Path

image_dir = Path(__file__).parent.parent / "output_images_200x200_LoRA"
image_paths = sorted(image_dir.glob("*.jpg"))[:5]

fig, axes = plt.subplots(1, 5, figsize=(12, 3))

for ax, path in zip(axes, image_paths):
    img = mpimg.imread(path)
    ax.imshow(img)
    ax.axis("off")
    ax.set_title(path.stem, fontsize=8)

plt.suptitle("Sample Generated Faces", fontsize=13, y=1.02)
plt.tight_layout()

output_path = Path(__file__).parent / "sample_images_row_LoRA.pdf"
plt.savefig(output_path, dpi=150, bbox_inches="tight")
print(f"Saved to {output_path}")
# plt.show()