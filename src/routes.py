def add_travel_times(G, airport_info, speed, refuel_time, customs_time):
    """Add travel time to each flight connection."""

    for u, v, data in G.edges(data=True):
        flight_time = data["distance_km"] / speed

        if airport_info.loc[u, "iso_country"] != airport_info.loc[v, "iso_country"]:
            customs = customs_time
        else:
            customs = 0

        data["time_hours"] = flight_time + refuel_time + customs