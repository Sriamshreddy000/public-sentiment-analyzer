import spacy

# The large model finds far more people than the small one
# (e.g. "Trump" and "Zelenskyy" in "Trump urged Zelenskyy to go to Moscow...").
try:
    nlp = spacy.load("en_core_web_lg")
except OSError:
    print("en_core_web_lg not installed; falling back to en_core_web_sm "
          "(run: python -m spacy download en_core_web_lg)", flush=True)
    nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)

    entities = []
    for ent in doc.ents:
        if ent.label_ in ["GPE", "ORG", "PERSON"]:
            entities.append(ent.text)

    # remove duplicates
    entities = list(dict.fromkeys(entities))

    return entities[:5]  # extra candidates, since same-side ones get merged later
