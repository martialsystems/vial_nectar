# Copyright (c) 2026 Martial Systems LLC
"""Verified APA 7 reference strings. Do not invent authors or DOIs.

Sources checked 2026-09-18:
Schwarz et al. 2017: eLife 'Cite this article' on https://doi.org/10.7554/eLife.19892
  authors Olivia Schwarz, Ali Asgar Bohra, Xinyu Liu, Heinrich Reichert,
  Krishnaswamy VijayRaghavan, Jan Pielage; eLife 6:e19892.
Gordon and Scott 2009: PubMed 19217375 / Neuron 61(3) 373-384,
  doi 10.1016/j.neuron.2008.12.033.
"""

from __future__ import annotations

# Page ranges use ASCII hyphen (home punctuation rule), not an en dash.
SCHWARZ_2017_APA = (
    "Schwarz, O., Bohra, A. A., Liu, X., Reichert, H., VijayRaghavan, K., "
    "& Pielage, J. (2017). Motor control of Drosophila feeding behavior. "
    "eLife, 6, e19892. https://doi.org/10.7554/eLife.19892"
)

GORDON_SCOTT_2009_APA = (
    "Gordon, M. D., & Scott, K. (2009). Motor control in a Drosophila taste "
    "circuit. Neuron, 61(3), 373-384. "
    "https://doi.org/10.1016/j.neuron.2008.12.033"
)

SCHWARZ_2017_DOI = "10.7554/eLife.19892"
GORDON_SCOTT_2009_DOI = "10.1016/j.neuron.2008.12.033"

REFERENCES = (SCHWARZ_2017_APA, GORDON_SCOTT_2009_APA)
