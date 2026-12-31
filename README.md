# Graphs colors

#### Article: <small><strong>Total colourings of direct products of graphs with cycles</strong> <a href=""><img src="https://cdn.simpleicons.org/doi/2dd4bf" alt="DOI" height="14" align="absmiddle"></a> <a href=""><img src="https://cdn.simpleicons.org/zenodo/2dd4bf" alt="Zenodo" height="14" align="absmiddle"></a> <a href="https://drive.google.com/drive/folders/1R9l6bUsQ59eoUDFF8O1g_qeNeTouwofn?usp=drive_link"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/google/google-original.svg" alt="Google Drive" height="14" align="absmiddle"></a></small>

A total colouring assigns colours to the vertices and edges of a graph so that adjacent or incident elements receive distinct colours. We prove that $\chi_T(G\times C_m)=2r+1$ for every graph $G$ of maximum degree $r\geq2$, whenever $m\geq6$ is even or $m\geq2r+1$ is odd. If $G$ has a proper $r$-edge-colouring, this holds for all $m\neq4$. The proof applies to all graphs arranged in $m$ cyclic layers. We complete the classification of generalized Petersen graphs: $\chi_T(G(n,k))=4$ except for $G(5,1)$ and $G(9,3)$. We then prescribe the colour permutation $\tau$ induced by a rotation of $C_m$, and classify and count the resulting colourings for $2$-regular graphs.

#### Main results

| Graph | Total chromatic number | Condition |
| :-- | :-- | :-- |
| $G\times C_m$, with $\Delta(G)=r\geq2$ | $2r+1$ | $m\geq6$ even or $m\geq2r+1$ odd; all $m\neq4$ if $\chi'(G)=r$ |
| $K_n\times C_m$, with $n\geq3$ | $2n-1$ | $m\geq6$ even or $m\geq2n-1$ odd; all $m\geq3$ if $n\leq18$ |
| $G(n,k)\times C_m$ | $7$ | all $m\geq3$ |
| $G(n,k)$ | $4$ | all except $G(5,1)$ and $G(9,3)$, where it is $5$ |
| $C_{2m}(1,m-1)$, with $m\geq4$ | $5$ | all except $m=4$ and $m=7$, where it is $6$ |

#### Code

The code implements the colourings with a prescribed permutation $\tau$ of the $2r+1$ colours. It does not implement the general existence theorems above, which are proved in the article.

* **Construction:** builds a colouring of one layer and lifts it to $G\times C_m$. For the cyclic shift of all colours, it requires $2r+1\mid m$ and, when $r$ is odd, a perfect matching in $G$.
* **Complete graphs:** provides the $56$ templates used in the proof for $K_n\times C_m$ with $n\leq18$.
* **Template verification:** checks these templates without any solver.
* **Classification:** for $2$-regular $G$, decides existence for all seven cycle types of five-colour permutations. Type $(4,1)$ never occurs.
* **Counting:** counts labelled colourings exactly through closed walks in a $60$-state transition graph.
* **Comparison:** solves the same instances with PicoSAT and OR-Tools CP-SAT.

#### Availability

The templates and their verification program are available now. The remaining source code, including the Docker files, will be available upon publication of the paper.

#### Template verification

Requires only Python 3.9 or later.

```bash
python scripts/verify_templates.py
```

#### Dependencies

* Python 3.11
* NumPy 1.26.4
* SciPy 1.13.1
* Matplotlib 3.10.8
* NetworkX 3.4.2
* pycosat 0.6.6
* OR-Tools 9.6
* Protobuf 4.21.12
* PyYAML 6.0.2

#### Installation

```bash
docker compose -f docker/compose.yaml build
docker compose -f docker/compose.yaml run --rm main
```

#### License (MIT)

* Copyright (c) alancampos-ai
* Code released under the MIT License.
