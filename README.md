# PMSM and inverter fault diagnosis

I explored two ways to diagnose faults in a permanent-magnet synchronous motor drive. In simulation, I estimated actuator voltage biases from the difference between predicted and simulated currents. With measured inverter data, I trained classifiers to distinguish normal operation from eight fault conditions.

**Mahsa Panjehbashi · Amirkabir University of Technology · Spring 2025**  
BSc Electrical Engineering coursework for *Special Topics (Intelligent Control and Fault Diagnosis)*.

![Confusion matrix for the class-weighted SVM on held-out inverter dataset rows](figures/svm_confusion.png)

The revised class-weighted SVM reached **97.84% accuracy** and **0.970 macro-F1** on 2,178 held-out rows. Identical sensor rows were grouped before splitting. These scores measure performance within the published dataset.

## Experiments

| Method | What it shows |
| --- | --- |
| [Model residuals](notebooks/01_residual_estimation.ipynb) and [online MLPs](notebooks/02_mlp_fault_estimation.ipynb) | Recover injected actuator voltage biases in a simulated motor and explore online state and fault estimation. |
| [SVM baseline](svm_baseline.py) and [deep belief network](notebooks/03_deep_belief_network.ipynb) | Compare a class-weighted RBF-kernel SVM with an RBM-pretrained classifier. |
| [Encoder-decoder](notebooks/04_encoder_decoder_classifier.ipynb), [CNN](notebooks/05_cnn.ipynb) and [residual CNN](notebooks/06_residual_cnn.ipynb) | Learn representations from eight simultaneous sensor readings. |
| [VGG16 transfer learning](notebooks/07_vgg16_transfer.ipynb) and [DQN](notebooks/08_dqn_classifier.ipynb) | Explore image-based transfer and a one-step reward formulation for classification. |

## Run the baseline

Use Python 3.11 or 3.12. The dataset CSV is included with [source and license attribution](data/README.md).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python svm_baseline.py
```

The script writes metrics and a confusion matrix to `results/`. For Jupyter, install `requirements-notebooks.txt` for the model-based notebooks, `requirements-keras.txt` for the encoder-decoder, CNN, residual CNN and VGG16, or `requirements-torch.txt` for the DBN and DQN. Start JupyterLab from the repository root. VGG16 downloads pretrained weights on first use.

See the [engineering report](docs/engineering-report.md) for the dataset split, course results and limitations. The companion project covers [intelligent motor control](https://github.com/pawnsa-netizen/pmsm-intelligent-control).
