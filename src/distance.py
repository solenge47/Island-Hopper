import numpy as np


def haversine(lat1, lon1, lat2, lon2):
        """Calculate great-circle distances in kilometers.

    Parameters:
        lat1, lon1: Coordinates of the first airport in degrees.
        lat2, lon2: Coordinates of the second airport in degrees.

    Returns:
        Distance or array of distances in kilometers.
    """
    R = 6371

    lat1 = np.radians(lat1)
    lon1 = np.radians(lon1)
    lat2 = np.radians(lat2)
    lon2 = np.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1) * np.cos(lat2)
        * np.sin(dlon / 2) ** 2
    )

    a = np.clip(a, 0, 1)

    c = 2 * np.arcsin(np.sqrt(a))

    return R * c