def top_n (items, n):
    """Return the top n items in an array, in descending order.

    Args :
        items (array): list or array-like object
        n (int): num of items to return

    Return:
        array: top n items, in descending order

    Egs:

    >>> top_n([8, 3, 2, 7, 4], 3)
    [8, 7, 3]
    """
    # handle edge cases
    if n <= 0:
        return []
    if n >= len(items):
        return sorted(items, reverse=True)

    # make a copy to avoid mutating the caller's list
    items_copy = list(items)

    # keep sorting until we have the top n items at the end
    for i in range(n):
        for j in range(len(items_copy) - 1 - i):
            if items_copy[j] > items_copy[j + 1]:  # if this item is bigger than next item
                items_copy[j], items_copy[j + 1] = items_copy[j + 1], items_copy[j]  # swap the two

    # get last n items and return in descending order
    top_n = items_copy[-n:]
    return top_n[::-1]