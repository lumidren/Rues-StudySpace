"""All weeks of the Python for Accountants study pages, in order."""
from flashcards import FLASH
from summaries import SUMMARIES
from weeks_a import WEEKS_A
from weeks_b import WEEKS_B
from weeks_c import WEEKS_C

WEEKS = WEEKS_A + WEEKS_B + WEEKS_C
for _w in WEEKS:
    _w["summary"] = SUMMARIES[_w["n"]]
    _w["flash"] = FLASH[_w["n"]]
