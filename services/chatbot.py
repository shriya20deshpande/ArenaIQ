from utils.loader import load_json


def get_response(user_input, context):

    text = user_input.lower()

    # ---------------- Existing Food Conversation ---------------- #

    if context["intent"] == "food":

        # Step 2

        if context["food_type"] is None:

            context["food_type"] = text

            return "💰 What's your budget? (Example: 300)"

        # Step 3

        if context["budget"] is None:

            try:
                budget = int("".join(filter(str.isdigit, text)))
                context["budget"] = budget

                return "📍 Which gate are you near? (Example: Gate 2)"

            except:
                return "Please enter a valid budget."

        # Step 4

        if context["gate"] is None:

            context["gate"] = user_input

            stalls = load_json("food_stalls.json")

            recommendations = []

            for stall in stalls:

                if stall["price"] <= context["budget"]:

                    if (
                        context["food_type"] == "vegetarian"
                        and "veg" not in stall["name"].lower()
                    ):
                        continue

                    recommendations.append(stall)

            if not recommendations:
                context["intent"] = None
                context["food_type"] = None
                context["budget"] = None
                context["gate"] = None

                return "Sorry! No food stalls match your preferences."

            message = "🍔 Recommended Food Stalls\n\n"

            for stall in recommendations:

                message += (
                    f"**{stall['name']}**\n"
                    f"₹{stall['price']} | ⭐ {stall['rating']} | {stall['queue']} Queue\n\n"
                )

            context["intent"] = None
            context["food_type"] = None
            context["budget"] = None
            context["gate"] = None

            return message

    # ---------------- New Conversation ---------------- #

    if "food" in text or "hungry" in text:

        context["intent"] = "food"

        return "🥗 Are you Vegetarian or Non-Vegetarian?"

    elif "parking" in text:

        parking = load_json("parking.json")

        msg = "🚗 Parking Status\n\n"

        for p in parking:

            free = p["capacity"] - p["occupied"]

            msg += f"**{p['name']}** → {free} spaces available\n\n"

        return msg

    elif "crowd" in text:

        crowd = load_json("crowd.json")

        msg = "👥 Crowd Levels\n\n"

        for gate in crowd:
            msg += f"{gate['gate']} → {gate['level']}\n"

        return msg

    elif "emergency" in text:

        emergency = load_json("emergency.json")

        msg = "🚑 Emergency Facilities\n\n"

        for e in emergency:
            msg += f"{e['name']} near {e['gate']}\n"

        return msg

    elif "match" in text or "tournament" in text:

        schedule = load_json("schedule.json")

        msg = "🏆 Today's Matches\n\n"

        for match in schedule:
            msg += f"{match['match']}\n🕒 {match['time']}\n\n"

        return msg

    return (
        "I can help with:\n\n"
        "🍔 Food\n"
        "🚗 Parking\n"
        "👥 Crowd\n"
        "🏆 Tournament\n"
        "🚑 Emergency"
    )