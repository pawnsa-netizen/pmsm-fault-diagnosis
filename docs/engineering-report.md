# Engineering report | PMSM fault diagnosis

**Mahsa Panjehbashi · Special Topics (Intelligent Control and Fault Diagnosis) · Spring 2025**  
Amirkabir University of Technology | Instructor: Dr. Farzaneh Abdollahi

## Model-based diagnosis

The simulated PMSM receives sinusoidal dq voltage commands. From 20 s to 25 s, the experiment adds +1 V to the q-axis command and −0.5 V to the d-axis command. The nominal motor model predicts the next currents from the previous state and commanded voltages. The estimator scales each current residual by its axis inductance divided by the 1 ms step, converting the residual from amps to an equivalent voltage bias. A fault is flagged when either estimated voltage magnitude exceeds 0.1 V. A parallel simulated plant applies commands corrected by the estimated bias.

![The estimated q- and d-axis voltage biases overlay the injected pulse from 20 to 25 seconds](../figures/actuator-bias.png)

The revised nominal-model experiment reproduced the pulse to floating-point precision with zero sample-level detection mismatches. The plant and estimator share exact model parameters and simulated state information. The result checks the residual calculation under those assumptions. Compensation in the example uses the current-step estimate in the parallel simulation, which illustrates the effect of cancellation under ideal timing.

The second notebook explores four online MLPs for the controller, state identifier, actuator fault and sensor fault. The revised simulation uses nominal current feedback with a bounded learned voltage correction, scaled inputs and signed residual targets. Across the 50 s simulation, actuator-bias RMSE was **0.191 V** (q) and **0.096 V** (d). The simulated sensor-bias channel is zero. Its inclusion demonstrates the architecture for estimation with access to simulated true speed.

## Data-driven diagnosis

The published PMSM inverter dataset supplies eight simultaneous sensor channels per row and nine labels. The coursework explored how different model families use those channels, including simpler multivariate classification, learned representations and reward-based decisions.

```mermaid
flowchart LR
    A["Eight sensor channels"] --> B["Duplicate-aware split"]
    B --> T["Training and preprocessing"]
    B --> V["Validation and model selection"]
    B --> E["Held-out test rows"]
    T --> V
    V --> E
    E --> M["Per-class metrics"]
```

### Course results and revised evaluation

| Method | Saved course result | What the notebook does |
| --- | --- | --- |
| SVM | 97.61% test accuracy | Uses an RBF kernel. The submission used SMOTE and grid search. The revised standalone baseline uses class weights and a dedicated validation split. |
| DBN | 94.63% test accuracy | Pretrains stacked RBMs by contrastive divergence, then fine-tunes a classifier. |
| Encoder-decoder | 98.30% validation accuracy | Trains the encoder-decoder and classification head with label cross-entropy. |
| CNN | 96.45% test accuracy | Arranges eight channels as a 2 × 4 grid and oversamples the training classes. |
| Residual CNN | 98.58% test accuracy | Uses residual blocks on an eight-channel feature layout. |
| VGG16 transfer | 96.97% reported accuracy | Encodes sensor channels as Gramian angular fields and fine-tunes the top of an ImageNet-pretrained backbone. |
| DQN | 95.09% reported accuracy | Frames classification as a one-step action with reward +2 for a correct label and −1 otherwise. |

These are saved results from the original notebooks, with different evaluation splits and preprocessing. The transfer and DQN submissions used their reported test splits during model selection. The earlier encoder-decoder and CNN also fitted scalers before splitting. The revised workflows fit preprocessing on training rows and reserve validation for model selection. The residual, online MLP and SVM experiments were executed. The six other classifier notebooks were checked as Python source. Their revised training runs have yet to be reproduced. Its held-out accuracy was **97.84%**, balanced accuracy **97.48%**, and macro-F1 **0.9703**. The majority-class baseline reached **39.44%** accuracy on the same rows. [Metrics and classwise results](../figures/svm_metrics.json)

The split keeps identical sensor rows together. The CSV contains contiguous label blocks and supplies no independent acquisition-run identifiers in this export. Temporally related rows may therefore cross splits. The resulting scores describe performance on held-out rows within the same dataset. Generalization to separate trials, loads, motors or inverter hardware remains open.

## Sources and attribution

The motor-specific adaptations and reports are my Spring 2025 course work. The lab examples were provided by the teaching team under Dr. Farzaneh Abdollahi. The SVM, DBN, CNN, autoencoder and DQN lab slides credit Amir Arshia Ahmadi. The feature extraction and transfer-learning slides credit Benyamin Ramezanpour.

Dataset: Abdelkabir Bacha, *Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems*. [Dataset record](https://doi.org/10.5281/zenodo.14482932)
