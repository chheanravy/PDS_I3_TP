"""Chapter 4.2.4 — Formatted Date and Time (textbook p. 86)."""
import time

# asctime() formats the local time structure into a readable string.
localtime = time.asctime(time.localtime(time.time()))
print("Local current time:", localtime)
