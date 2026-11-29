import numpy as np
import networkx as nx
from distance import haversine


def build_graph(airports_clean, max_range):
        """Build an airport network within the given flight range.

    Parameters:
        airports_clean: DataFrame of medium and large airports.
        max_range: Maximum flight range in kilometers.

    Returns:
        A NetworkX graph with airports as nodes
        and flight connections as edges.
    """

    G = nx.Graph()
    G.add_nodes_from(airports_clean["ident"])

    airport_ids = airports_clean["ident"].to_numpy()
    latitudes = airports_clean["latitude_deg"].to_numpy()
    longitudes = airports_clean["longitude_deg"].to_numpy()

    for i in range(len(airport_ids)):
        leg_distances = haversine(
            latitudes[i],
            longitudes[i],
            latitudes[i+1:],
            longitudes[i+1:]
        )

        nearby = np.where(leg_distances <= max_range)[0]

        for offset in nearby:
            j = i + 1 + offset

            G.add_edge(
                airport_ids[i],
                airport_ids[j],
                distance_km=float(leg_distances[offset])
            )

    return G