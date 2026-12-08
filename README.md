![Tests](https://github.com/EEE-project/modern-greek-inflexion-eee/actions/workflows/tests.yml/badge.svg)
![Downloads](https://img.shields.io/pypi/dm/modern-greek-inflexion-eee)
![python version](https://img.shields.io/pypi/pyversions/modern-greek-inflexion-eee)
![GitHub License](https://img.shields.io/github/license/EEE-project/modern-greek-inflexion-eee)

# Modern-greek-inflexion

Python 3 library for creating inflected forms for Modern Greek words (verbs, adjectives, nouns etc.).

A fork of [PicusZeus/modern-greek-inflexion](https://github.com/PicusZeus/modern-greek-inflexion) by Krzysztof Hilman.

The application is implemented in a web app you can find [here](https://ellinika.com.pl).
The application requires from a user to be fed with a basic, existing Greek Lemma to work. 
Internally it works thanks to a big corpus on which it tests forms it tries to create. Thanks to it the program gives mostly good results, especially in comparison 
to all the other "conjugation" engines.

## Installation

Use the package manager [pip](https://pip.pypa.io/en/stable/) to install modern-greek-inflexion-eee.

```bash
pip install modern-greek-inflexion-eee
```

Development version (latest, from Codeberg):
```bash
pip install "modern-greek-inflexion-eee @ git+https://codeberg.org/EEE-project/modern-greek-inflexion-eee.git"
```

## Usage
see [docs/usage.rst](https://github.com/EEE-project/modern-greek-inflexion-eee/blob/main/docs/usage.rst)

## Unittests
run 
>python -m unittest

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.
