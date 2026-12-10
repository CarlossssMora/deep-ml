def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    lowest_distance = float('inf')
    label = ""
    for i, kp in enumerate(known_points):
        distance = pow(sum((c - kc) ** 2 for c, kc in zip(point, kp)) ,0.5)
        if lowest_distance > distance:
            lowest_distance = distance
            label = labels[i]

    return label
