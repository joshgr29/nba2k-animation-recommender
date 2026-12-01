from sqlalchemy import select
from app.database import SessionLocal
from app.models.animation import Animation

import re
import json
from pathlib import Path

def contains_name(transcript, name):
    return bool(re.search(rf"\b{re.escape(name)}\b", transcript, flags=re.IGNORECASE))

def detect_animations(transcript, animations):

    detected_animations = []

    for key, aliases in animations.items():
        if contains_name(transcript, key):
            detected_animations.append(key)
            continue
        for surname in aliases:
            if contains_name(transcript, surname):
                detected_animations.append(key)
                break

    return detected_animations


def get_animations_names(db):

    animation_names = db.execute(
        select(Animation.name).distinct()
    ).scalars().all()
    
    return animation_names


def build_animation_dictionary(animation_names, animation_aliases):

    dico_aliases = {}

    for name in animation_names:
        dico_aliases[name] = animation_aliases.get(name, [])

    return dico_aliases

def load_animation_aliases():

    file_path = Path(__file__).resolve().parent.parent.parent / "data" / "nba2k27" / "animation_aliases.json"

    
    with open(file_path, "r", encoding="utf-8") as file:
            animation_aliases = json.load(file)

    return animation_aliases

def validate_aliases(animation_names, animation_aliases):

    unknown_names = []
    animation_names = set(animation_names)
    
    for name in animation_aliases:
        if name not in animation_names:
            unknown_names.append(name)

    return unknown_names

if __name__ == "__main__":
    transcript = "For dribble styles, I really recommend Stephen Curry. Ja Morant is also a great option, but I wouldn't use Zach LaVine."
    transcript2 = "For dribble styles, I recommend Steph Curry. Kyrie is also great, but I wouldn't use KD."
    transcript3 = "In January, I tested several dribble styles."
    

    animation_aliases = load_animation_aliases()


    
    with SessionLocal() as db:
        animations = get_animations_names(db)
        unkown_names = validate_aliases(animations, animation_aliases)
        print(unkown_names)
        animations = build_animation_dictionary(animations, animation_aliases)

    detected = detect_animations(transcript, animations)
    detected2 = detect_animations(transcript2, animations)
    detected3 = detect_animations(transcript3, animations)
    

    
    
    print(detected)
    print(detected2)
    print(detected3)