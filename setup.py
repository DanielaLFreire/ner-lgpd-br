"""
Setup para instalação da biblioteca NER-LGPD
"""

from setuptools import setup, find_packages
from pathlib import Path

# Lê README para descrição longa
README = (Path(__file__).parent / "README.md").read_text(encoding='utf-8')

setup(
    name="ner-lgpd-br",
    version="0.1.0",
    author="Daniela Lopes Freire",
    author_email="danielalopesfreire@gmail.com",
    description="Detector NER de dados pessoais/sensíveis (LGPD) para português brasileiro",
    long_description=README,
    long_description_content_type="text/markdown",
    url="https://github.com/DanielaLFreire/ner-lgpd-br",
    packages=find_packages(exclude=['tests', 'training', 'examples']),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Legal Industry",
        "Intended Audience :: Science/Research",
        "Topic :: Text Processing :: Linguistic",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Natural Language :: Portuguese (Brazilian)",
    ],
    python_requires=">=3.8",
    install_requires=[
        "transformers>=4.30.0",
        "torch>=2.0.0",
        "numpy>=1.21.0",
    ],
    extras_require={
        "training": [
            "datasets>=2.10.0",
            "seqeval>=1.2.2",
            "scikit-learn>=1.0.0",
        ],
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
        "all": [
            "datasets>=2.10.0",
            "seqeval>=1.2.2",
            "scikit-learn>=1.0.0",
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
    },
    entry_points={
        "console_scripts": [
            "ner-lgpd=ner_lgpd.cli:main",  # CLI (opcional)
        ],
    },
    keywords=[
        "nlp",
        "ner",
        "named-entity-recognition",
        "lgpd",
        "gdpr",
        "privacy",
        "pii",
        "personal-data",
        "portuguese",
        "brasil",
    ],
    project_urls={
        "Bug Reports": "https://github.com/DanielaLFreire/ner-lgpd-br/issues",
        "Source": "https://github.com/DanielaLFreire/ner-lgpd-br",
        "Documentation": "https://ner-lgpd-br.readthedocs.io/",
    },
)
