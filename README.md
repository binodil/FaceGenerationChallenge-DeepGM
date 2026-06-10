# Face Generation Challenge - Deep Generative Models (Spring 2026)

Rules: Train a model and submit 1000 face images.

# Samples

<p align="center">
  <img src="output_images_200x200/img_0000.png" width="160"/>
  <img src="output_images_200x200/img_0015.png" width="160"/>
  <img src="output_images_200x200/img_0010.png" width="160"/>
  <img src="output_images_200x200/img_0008.png" width="160"/>
  <img src="output_images_200x200/img_0995.png" width="160"/>
  <img src="output_images_200x200/img_0025.png" width="160"/>
</p>

Metric  | Direction | What it measures
--------|-----------|-----------------------------------------------
FID     | Lower     | Feature distribution distance (overall quality)
IS      | Higher    | Image quality and diversity (Inception Score)
KID     | Lower     | Kernel-based distribution distance (unbiased FID)
TopPR   | Higher    | Fidelity + diversity balance (Top-P & Top-R F1)
Total   | Lower     | Average rank across all four metrics (FINAL RANK)



1) Requirements:
    - Model weight must be less than 5.0 GB 
        A: [Realistic_Vision Model](https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE) weights 4.27 GB
    - Proper Seeding for reproducibility
        A: In [Main jupyter notebook](DGM_main_generating-images.ipynb) reproducibility is proven!

It is advised to run in Kaggle platform as it offer free GPU credits. It provides easy version control over deep learning experiments.


## Final Challenge Report (Takeaways)
compiled pdf link





# License: MIT










