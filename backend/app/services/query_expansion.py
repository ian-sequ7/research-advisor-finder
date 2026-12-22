"""Query expansion service for improving search recall."""

import re

# Left out on purpose: CV ("my CV"), MAP ("map"), OS, DB and API are everyday words
# more often than abbreviations, and expanding them pulled in unrelated faculty.

ABBREVIATION_MAP = {
    "ML": "machine learning",
    "DL": "deep learning",
    "AI": "artificial intelligence",
    "RL": "reinforcement learning",
    "NLP": "natural language processing",
    "GAN": "generative adversarial network",
    "CNN": "convolutional neural network",
    "RNN": "recurrent neural network",
    "LLM": "large language model",
    "AGI": "artificial general intelligence",
    "PCA": "principal component analysis",
    "SVM": "support vector machine",
    "GMM": "gaussian mixture model",
    "HMM": "hidden markov model",
    "MCMC": "markov chain monte carlo",
    "MLE": "maximum likelihood estimation",
    "ODE": "ordinary differential equation",
    "PDE": "partial differential equation",
    "HPC": "high performance computing",
    "IOT": "internet of things",
    "P2P": "peer to peer",
    "NMR": "nuclear magnetic resonance",
    "fMRI": "functional magnetic resonance imaging",
    "EEG": "electroencephalography",
    "DNA": "deoxyribonucleic acid",
    "RNA": "ribonucleic acid",
    "CRISPR": "clustered regularly interspaced short palindromic repeats",
    "PKI": "public key infrastructure",
    "MPC": "multi-party computation",
    "ZKP": "zero knowledge proof",
}


# Keys compared in upper case, so "fMRI", "FMRI" and "fmri" all match.
_KEYS = {k.upper(): v for k, v in ABBREVIATION_MAP.items()}
# Letters and digits only, so "ML/AI" and "RL-based" split into separate tokens.
_TOKEN = re.compile(r"[A-Za-z0-9]+")


def _expansion(token: str) -> str | None:
    key = token.upper()
    if key in _KEYS:
        return _KEYS[key]
    if key.endswith("S"):  # plural: "LLMs", "CNNs"
        return _KEYS.get(key[:-1])
    return None


def expand_query(query: str) -> str:
    """Append the full form of each known abbreviation in the query (once each)."""
    additions = {e for t in _TOKEN.findall(query) if (e := _expansion(t))}
    if not additions:
        return query
    return f"{query} {' '.join(sorted(additions))}"
