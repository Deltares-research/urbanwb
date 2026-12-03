import numpy as np
def making_marks(precipitation):
    """Make the marks by separating rainfall events by six consecutive hours without precipitation

    Args:
        precipitation (series): a series ("P_atm" column) of the dataframe

    Return:
        (numpy.ndarray): an array of corresponding marks for separating precipitation time series

    """
    # Create an empty array.
    mark = np.zeros_like(precipitation)
    # Specify values to this mark array.
    for i in range(len(precipitation)):
        if i < 6:
            mark[i] = 0
        else:
            if precipitation[i] > 0:
                if sum(precipitation[i - 6 : i]) > 0:
                    mark[i] = mark[i - 1]
                else:
                    mark[i] = mark[i - 1] + 1
            else:
                mark[i] = mark[i - 1]
    return mark



def ranking(df, x, num):
    """According to the event mark, get the sum of x for each event, and then rank the sum from highest to lowest.

    Args:
        df (dataframe): a dataframe to do computations on
        x (string): a header of the dataframe
        num (integer): the total number of events

    Returns:
        (numpy.ndarray): an array of values ranked in a descending order

    """
    rank = np.zeros(num)
    for i in range(num):
        rank[i] = sum(df[df.mark == i][x])
    return sorted(rank, reverse=True)



def removekey(d, *keys):
    """Remove keys in the dictionary

    Args:
        d (dictionary): a dictionary to be modified
        keys (string): keys in the dictionary to be removed

    Returns:
        (dictionary): a modified dictionary

    """
    r = dict(d)
    for _ in keys:
        del r[_]
    return r
