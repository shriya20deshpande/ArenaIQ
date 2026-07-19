import json


def get_response(user_input):

    text = user_input.lower()

    if "food" in text or "hungry" in text:
        return (
            "🍔 I can help you find food.\n\n"
            "Please tell me:\n"
            "- Vegetarian or Non-Vegetarian?\n"
            "- Your budget?\n"
            "- Which gate are you near?"
        )

    elif "parking" in text:
        return "🚗 Parking A currently has 160 free spaces."

    elif "crowd" in text:
        return "👥 Current crowd level is Medium."

    elif "emergency" in text:
        return "🚑 Please go to the Medical Center near Gate 3."

    elif "navigation" in text or "gate" in text:
        return "🧭 Tell me your current gate and destination."

    elif "match" in text or "tournament" in text:
        return "🏆 Today's first match starts at 10:00 AM."

    else:
        return (
            "I can help with:\n"
            "• Navigation\n"
            "• Food\n"
            "• Parking\n"
            "• Crowd\n"
            "• Tournament\n"
            "• Emergency"
        )