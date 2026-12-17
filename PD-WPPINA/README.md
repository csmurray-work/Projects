# PD-WPPINA

**How much of a protein’s association network appears on a Parkinson’s disease map?**

My graduate research involved matching STRING identifiers to protein names, ranking associations by combined score, and building interactive tables to explore proteins and biological processes. This small Python analysis shows how to compare a two-layer network with species names in an SBML map.

The example runs offline using fictional proteins. The original academic work was collaborative. I worked on identifier mapping, score lookup, interactive tables and biological-process annotations. The team also developed tools for expanding networks and checking coverage. This standalone implementation was prepared with AI assistance and uses its own example data.

## Run the example

Use Python 3.11 or newer with the standard library. From the repository root, run

```sh
python coverage_report.py examples/network.json examples/map.xml SEED --minimum 700
python -m unittest discover -v
```

| Distance from SEED | Proteins retained | Map matches | Coverage |
|---|---:|---:|---:|
| One step | 2 | 1 | 50% |
| Two steps only | 2 | 2 | 100% |

A and B pass the first cutoff. Both lead to D, so D counts once. E also passes through B. C falls below the cutoff, so its neighbor F drops out even though the C–F edge scores 980. See the [input](examples/network.json) and [expected CSV](examples/expected.csv).

## How the comparison works

1. Supply a JSON list with one seed per record. Each seed has a `first_layer` mapping from protein names to integer scores and a `second_layer` mapping from each parent to its scored neighbors.
2. Retain each edge scoring at least the chosen minimum on a 0–1000 scale. Remove the seed and all direct neighbors from the second layer.
3. Match distinct labels against SBML species names after stripping whitespace and removing the map tokens `_space` and `_underscore`. Matching is case sensitive.
4. Divide matches by distinct retained proteins within each layer. An empty layer has a blank percentage.

Pass multiple seed names separated by spaces. Redirect standard output to save a CSV. Large JSON files are loaded into memory. Only use trusted local inputs.

## Interpretation

Coverage measures label overlap. Synonyms, complexes, species naming and truncated neighbor lists can change it. A STRING association alone does not establish physical binding, disease causation or therapeutic value. The example illustrates the calculation without reproducing a published study.

[STRING](https://string-db.org/) · [Parkinson’s disease map](https://pdmap.uni.lu/) · [Background on weighted network analysis](https://doi.org/10.1186/s12864-018-4804-9)
