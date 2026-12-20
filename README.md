# Hands-on data science practice

Start with [coding exercises](Code_Practice/) or explore the [click-through rate](Trad_ML/CTR-prediction/) and [fraud detection](Trad_ML/Fraud-detection/) notebooks.

## Open a notebook

In a Python environment, install and start JupyterLab from the repository root.

```sh
python -m pip install jupyterlab
jupyter lab
```

Check the imports and input paths in your chosen notebook before running cells in order. Each exercise may require additional packages or local datasets. There is no shared dependency lockfile or repository-wide build.

## Verify changes

Check notebook JSON with `python -m json.tool Code_Practice/DS_Coding_Test_Practice.ipynb > /dev/null`, substituting the changed notebook path. Run the affected cells when the data and packages are available. Review outputs for sensitive information and run `git diff --check`. Keep credentials, source data and generated exports out of Git.

With NumPy and scikit-learn installed, run `python -B -m unittest discover -s tests` from the repository root to check moving averages and classification reports on synthetic inputs.

See [notebook organization](ARCHITECTURE.md) for input and output boundaries.

## Repository language

Write all repository content in English. Check new and edited content against the [language rules](AGENTS.md#repository-language) before opening a pull request.
