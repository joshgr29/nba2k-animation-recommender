from app.database import SessionLocal
from app.analysis.animation_detector import contains_name, detect_animations, get_animations_names, load_animation_aliases, build_animation_dictionary, validate_aliases
from app.models.animation import Animation
from app.models.animation_category import AnimationCategory
import re
from sqlalchemy import select




def detect_categories(transcript, category_keywords):

    detected_category = []

    for key, aliases in category_keywords.items():
        for surname in aliases:
            if contains_name(transcript, surname):
                detected_category.append(key)
                break

    return detected_category

def split_transcript(transcript):

    results = re.split(r"[!?.]", transcript)

    final_result = []

    for result in results:
        inter_result = result.strip()
        if inter_result:
            final_result.append(inter_result)

    return final_result

def associate_animations_categories(transcript, animations, category_keywords, valid_pairs):

    associations = []

    phrases = split_transcript(transcript)

    current_category = None



    for phrase in phrases:

        

        categories = detect_categories(phrase, category_keywords)

        if len(categories) == 1:
            current_category = categories[0]
        elif len(categories) > 1:
            current_category = None    

        if current_category is not None:
            animation_detected = detect_animations(phrase, animations)
            for animation in animation_detected:

                if (animation, current_category) in valid_pairs:
                
                    dico = {}

                    dico["animation"] = animation
                    dico["category"] = current_category

                    associations.append(dico)

    return associations

def get_valid_animation_pairs(db):

    valid_animations = db.execute(
        select(Animation.name, AnimationCategory.code)
        .join(
            AnimationCategory,
            Animation.category_id == AnimationCategory.id            
        )
    ).all()

    return {tuple(row) for row in valid_animations}


if __name__ == "__main__":
    
    category_keywords = {
        "dribble_styles": ["dribble style", "dribble styles"],
        "signature_size_ups": ["signature size up", "size-up", "size ups"],
        "escape_moves": ["escape move", "escape moves", "escapes"],
        "step_backs": ["step back", "step backs", "stepback"]
    }

    transcript = "For dribble styles, I recommend Stephen Curry. For escape moves, I prefer Kyrie Irving."
    transcript2 = "Let's start with dribble styles. Stephen Curry is really good. I also recommend Ja Morant. Now for escape moves. Kyrie Irving is the best."
    transcript3 = "For dribble styles, I recommend Stephen Curry. I also recommend Kevin Durant."
    
    detected = detect_categories(transcript, category_keywords)
    
    transcript_split = split_transcript(transcript)

    animation_aliases = load_animation_aliases()

    
    with SessionLocal() as db:
            animations = get_animations_names(db)
            unkown_names = validate_aliases(animations, animation_aliases)
            animations = build_animation_dictionary(animations, animation_aliases)
            valid_pairs = get_valid_animation_pairs(db)
    
    
    animation_detected = associate_animations_categories(transcript, animations, category_keywords, valid_pairs)
    animation_detected2 = associate_animations_categories(transcript2, animations, category_keywords, valid_pairs)
    animation_detected3 = associate_animations_categories(transcript3, animations, category_keywords, valid_pairs)
    
    print(animation_detected)
    print(animation_detected2)
    print(animation_detected3)

    print(detected)
    print(transcript_split)