# Copyright (c) 2026 Martial Systems LLC
"""Verified APA 7 reference strings. Do not invent authors or DOIs.

Sources checked 2026-09-18:
Schwarz et al. 2017: eLife 'Cite this article' on https://doi.org/10.7554/eLife.19892
  authors Olivia Schwarz, Ali Asgar Bohra, Xinyu Liu, Heinrich Reichert,
  Krishnaswamy VijayRaghavan, Jan Pielage; eLife 6:e19892.
Gordon and Scott 2009: PubMed 19217375 / Neuron 61(3) 373-384,
  doi 10.1016/j.neuron.2008.12.033.
Dorkenwald et al. 2024: Crossref 10.1038/s41586-024-07558-y (2026-09-20).
Berg et al. 2026: Crossref 10.1016/j.cell.2026.08.015 (2026-09-20).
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

DORKENWALD_2024_APA = (
    "Dorkenwald, S., Matsliah, A., Sterling, A. R., Schlegel, P., Yu, S. C., "
    "McKellar, C. E., Lin, A., et al. (2024). Neuronal wiring diagram of an "
    "adult brain. Nature, 634(8032), 124-138. "
    "https://doi.org/10.1038/s41586-024-07558-y"
)

BERG_2026_APA = (
    "Berg, S., Beckett, I. R., Costa, M., Schlegel, P., Januszewski, M., "
    "Marin, E. C., Nern, A., et al. (2026). Sexual dimorphism in the complete "
    "Drosophila male central nervous system connectome. Cell, 189(18), "
    "5504-5526.e15. https://doi.org/10.1016/j.cell.2026.08.015"
)

DORKENWALD_2024_DOI = "10.1038/s41586-024-07558-y"
BERG_2026_DOI = "10.1016/j.cell.2026.08.015"

REFERENCES = (
    BERG_2026_APA,
    DORKENWALD_2024_APA,
    GORDON_SCOTT_2009_APA,
    SCHWARZ_2017_APA,
)
