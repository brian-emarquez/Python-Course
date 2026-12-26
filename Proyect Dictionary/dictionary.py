from pathlib import Path
import json
from difflib import get_close_matches

BASE_DIR = Path(__file__).resolve().parent

data = json.loads((BASE_DIR / "data.json").read_text(encoding="utf8"))


def translate(word):
    word = word.lower()
    if word in data:
        return data[word]
    elif word.title() in data:
        return data[word.title()]
    elif word.upper() in data:
        return data[word.upper()]
    elif len(get_close_matches(word, data.keys())) > 0:
        print("did you mean %s instead" % get_close_matches(word, data.keys())[0])
        decide = input("press y for yes or n for no")
        if decide == "y":
            return data[get_close_matches(word, data.keys())[0]]
        elif decide == "n":
            return "La palabra no existe, revisa como esta escrita"
        else:
            return "ha ingresado una entrada incorrecta, ingrese solo y o n"
    else:
        return "La palabra no existe, revisa como esta escrita"


word = input("Ingrese la palabra que desea buscar: ")
output = translate(word)
if isinstance(output, list):
    for item in output:
        print(item)
else:
    print(output)
