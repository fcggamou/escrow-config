import json, os
def destination():
    if not os.path.exists("release.json"):
        raise RuntimeError("missing release.json")
    return json.load(open("release.json"))["release_destination"]
