import json

def save_json(data, filename):
    with open(filename, "w", encoding="utf-8") as filename:
        json.dump(data, filename, indent=4, ensure_ascii=False)

    print("Data saved to", filename)