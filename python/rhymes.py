"""Find rhymes, sound-alikes and crossword patterns with the WordSoHard API.

    pip install requests
    python rhymes.py time

The parameters and the response follow the Datamuse /words format, so code
written for https://api.datamuse.com/words can switch by changing the address.
"""

import sys

import requests

API = "https://wordsohard.com/api/v1/words"


def find(**params) -> list[dict]:
    r = requests.get(API, params=params, timeout=10)
    r.raise_for_status()  # 400 if a parameter is not supported
    return r.json()  # a plain list, best match first


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "time"

    print(f"Rhymes for {word}:")
    for m in find(rel_rhy=word, max=8):
        print(f"  {m['word']:<12} {m['numSyllables']} syllable(s)")

    print("Sounds the same as course:", [m["word"] for m in find(rel_hom="course")])
    print("Sounds like jirraf:", find(sl="jirraf")[0]["word"])
    print("Fits S??D:", [m["word"] for m in find(sp="s??d", max=5)])
    print("Word data by WordSoHard (https://wordsohard.com)")
