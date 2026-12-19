# Makemore Learning Lab

A personal learning journal following Andrej Karpathy?s [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html). The notebooks are in Chinese. The goal is to trace a prediction from a pair of characters to a probability, then see what changes when gradient descent replaces counting.

## Roadmap and notebook index

Part 1 is complete. Start with the first three notebooks or read the [Bigram review draft](notes/01_bigram_review.md).

| Notebook | Question | Progress |
| --- | --- | --- |
| [00 ? Dataset exploration](notebooks/00_dataset_exploration.ipynb) | Why does emma give five predictions? | Executed |
| [01 ? Statistical Bigram](notebooks/01_bigram_statistical.ipynb) | How do counts become conditional distributions? | Executed |
| [02 ? Neural Network Bigram](notebooks/02_bigram_neural_network.ipynb) | What does a one-hot input select from the weights? | Executed |
| [03 ? MLP](notebooks/03_mlp.ipynb) | Longer context and embeddings | Template |
| [04 ? Activations and gradients](notebooks/04_activations_and_gradients.ipynb) | Initialization and normalization | Template |
| [05 ? Backprop Ninja](notebooks/05_backprop_ninja.ipynb) | Manual gradients | Template |
| [06 ? WaveNet](notebooks/06_wavenet.ipynb) | Hierarchical context | Template |

## Dataset and layout

[Data instructions](data/README.md) cover the local names.txt file and its source. The 32,033 names yield 228,146 transitions over 27 tokens including the boundary. Each notebook trains or evaluates on the full corpus where applicable. The scores describe training fit only.

The notebooks/ directory holds experiments and outputs, notes/ holds reflections, and data/ holds local corpora. The [legacy script](scripts/download_dataset.py) downloads Tiny Shakespeare, which is unused in Part 1.

## Environment and how to run

Use Python 3.11 with a CPU build of PyTorch, Matplotlib and JupyterLab. From the repository root in PowerShell, skip the download if the data file already exists.

```powershell
python -m pip install -r requirements.txt
if (!(Test-Path data/names.txt)) {
    Invoke-WebRequest -Uri https://raw.githubusercontent.com/karpathy/makemore/master/names.txt -OutFile data/names.txt
}
python -m jupyterlab
```

Open a completed notebook, select the same Python environment, then choose **Restart Kernel and Run All Cells**. Each runs independently from the repository root or notebooks/. Seeds are fixed within the experiments. Samples may vary with PyTorch versions.

## Key concepts

Compare row normalization and Laplace smoothing with one-hot matrix multiplication and manual Softmax. Follow the true label through mean negative log likelihood, backpropagation, L2 regularization and autoregressive sampling.

## References and acknowledgements

The lessons and model designs come from Andrej Karpathy?s [nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) and [makemore](https://github.com/karpathy/makemore). This repository records my educational implementations and experiments.
