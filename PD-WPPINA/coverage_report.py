"""Compare two-hop weighted association neighborhoods with SBML species names."""
import argparse
import csv
import json
import sys
from pathlib import Path
from xml.etree import ElementTree


def species_names(path):
    """Keep exact, case-sensitive labels after decoding two map escape tokens."""
    labels = set()
    for _, element in ElementTree.iterparse(path):
        if element.tag.split('}')[-1] == 'species':
            name = element.get('name', '').replace('_space', '').replace('_underscore', '').strip()
            if name:
                labels.add(name)
        element.clear()
    return labels


def select(scores, threshold):
    if not isinstance(scores, dict):
        raise ValueError("Expected a mapping of names to integer scores")
    for name, score in scores.items():
        if not name or type(score) is not int or not 0 <= score <= 1000:
            raise ValueError(f"Invalid score or label for {name!r}")
    return {name for name, score in scores.items() if score >= threshold}


def summarize(networks, labels, seeds, threshold):
    """Report distinct nodes by shortest retained path in the supplied neighborhoods."""
    if not 0 <= threshold <= 1000:
        raise ValueError("Threshold must be between 0 and 1000")
    chosen = {}
    for record in networks:
        for seed in record.keys() & set(seeds):
            if seed in chosen:
                raise ValueError(f"Duplicate seed {seed}")
            chosen[seed] = record[seed]
    rows = []
    for seed in dict.fromkeys(seeds):
        if seed not in chosen:
            raise ValueError(f"Missing seed {seed}")
        network = chosen[seed]
        direct = select(network["first_layer"], threshold) - {seed}
        second = set()
        for parent in direct:
            if parent not in network["second_layer"]:
                raise ValueError(f"Missing neighborhood for {parent} under {seed}")
            second.update(select(network["second_layer"][parent], threshold))
        second -= direct | {seed}
        for level, group in enumerate((direct, second), 1):
            hits = len(group & labels)
            pct = round(100 * hits / len(group), 2) if group else ""
            rows.append((seed, threshold, level, len(group), hits, pct))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("networks", type=Path)
    parser.add_argument("map", type=Path)
    parser.add_argument("seeds", nargs="+")
    parser.add_argument("--minimum", type=int, default=700)
    args = parser.parse_args()
    try:
        with args.networks.open(encoding="utf-8") as source:
            rows = summarize(json.load(source), species_names(args.map), args.seeds, args.minimum)
    except (OSError, ValueError, KeyError, ElementTree.ParseError) as error:
        parser.error(str(error))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["seed", "minimum", "layer", "proteins", "map_matches", "percent"])
    writer.writerows(rows)


if __name__ == "__main__":
    main()
