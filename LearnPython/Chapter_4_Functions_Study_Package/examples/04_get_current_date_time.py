"""Chapter 4.2.4 — Getting Current Date and Time (textbook p. 86)."""
import time

# time.time() returns the current timestamp.
# time.localtime() converts it to local date/time fields.
localtime = time.localtime(time.time())
print("Local current time:", localtime)
