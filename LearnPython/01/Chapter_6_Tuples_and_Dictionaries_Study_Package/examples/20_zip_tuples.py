"""6.1.8 — zip() combines matching elements from sequences."""
subjects = ("physics", "chemistry", "mathematics")
marks = (10, 20, 30)
paired = list(zip(subjects, marks))  # list() makes Python 3's zip iterator visible.
print(paired)
