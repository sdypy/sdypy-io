import numpy as np

def get_meta_data(filename):
    """
    Function to open sfmov image sequences (exported from FLIR ResearchIR) and obtain metadata
    
    Arguments:
        filename {str} -- path to the file
    
    Returns:
        dict -- a dictionary of metadata
    """
    with open(filename, 'rt', errors='ignore') as f:
        meta = {}
        for line in f:
            if line[:11] == 'saf_padding':
                break
            a = line[:-1].split(' ')
            meta[a[0]] = a[1]

    int_values = ['xPixls', 'yPixls', 'NumDPs']

    for i in int_values:
        meta[i] = int(meta[i])

    return meta

    
def get_data(filename):
    """
    Function to open sfmov image sequences (exported from FLIR ResearchIR) and obtain raw data
    
    Arguments:
        filename {str} -- path to the file
    
    Returns:
        data -- raw data
    """
    meta = get_meta_data(filename=filename)
    if meta['DaType'] == 'Flt32':
        ty = np.float32
    else:
        ty = np.uint16

    with open(filename, 'rb') as f:
        # The DATA record starts a line; header values may contain the same word.
        while True:
            prefix = f.readline(6)
            if prefix in (b'DATA\r\n', b'DATA\n', b'DATA\x00\x00'):
                break
            if not prefix:
                raise ValueError("SFMOV data marker not found")
            if not prefix.endswith(b'\n'):
                f.readline()  # skip the rest of this header line
        return np.fromfile(f, dtype=ty).reshape(-1, meta['yPixls'], meta['xPixls'])
