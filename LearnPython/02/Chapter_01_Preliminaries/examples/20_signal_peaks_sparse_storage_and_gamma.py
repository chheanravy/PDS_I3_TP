"""1.3.5 — Example 20: Signal peaks, sparse storage and gamma."""

from scipy.signal import find_peaks
from scipy.sparse import csr_matrix
from scipy.special import gamma
peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])
A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])
print(peaks)
print(A.nnz)
print(gamma(5))
