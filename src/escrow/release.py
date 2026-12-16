import json
def destination():
    return json.load(open("release.json"))["release_destination"]
