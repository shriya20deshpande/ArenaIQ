from utils.loader import load_json


def get_response(user_input):

    text = user_input.lower()

    # ---------------- Food ---------------- #

    if "food" in text or "hungry" in text:

        stalls = load_json("food_stalls.json")

        message = "🍔 Available Food Stalls\n\n"

        for stall in stalls:
            message += (
                f"**{stall['name']}**\n"
                f"- Type: {stall['type']}\n"
                f"- Price: ₹{stall['price']}\n"
                f"- Near: {stall['gate']}\n"
                f"- Queue: {stall['queue']}\n"
                f"- Rating: ⭐ {stall['rating']}\n\n"
            )

        return message

    # ---------------- Parking ---------------- #

    elif "parking" in text:

        parking = load_json("parking.json")

        message = "🚗 Parking Status\n\n"

        for area in parking:

            free = area["capacity"] - area["occupied"]

            message += (
                f"**{area['name']}**\n"
                f"- Capacity: {area['capacity']}\n"
                f"- Free Spaces: {free}\n\n"
            )

        return message

    # ---------------- Crowd ---------------- #

    elif "crowd" in text:

        crowd = load_json("crowd.json")

        message = "👥 Crowd Status\n\n"

        for gate in crowd:

            message += (
                f"**{gate['gate']}** : {gate['level']}\n"
            )

        return message

    # ---------------- Emergency ---------------- #

    elif "emergency" in text:

        emergency = load_json("emergency.json")

        message = "🚑 Emergency Facilities\n\n"

        for item in emergency:

            message += (
                f"**{item['name']}** near **{item['gate']}**\n"
            )

        return message

    # ---------------- Accessibility ---------------- #

    elif "wheelchair" in text or "accessibility" in text:

        facilities = load_json("accessibility.json")

        message = "♿ Accessibility Facilities\n\n"

        for item in facilities:

            message += (
                f"**{item['facility']}** near **{item['gate']}**\n"
            )

        return message

    # ---------------- Tournament ---------------- #

    elif "tournament" in text or "match" in text:

        schedule = load_json("schedule.json")

        message = "🏆 Match Schedule\n\n"

        for match in schedule:

            message += (
                f"**{match['match']}**\n"
                f"🕒 {match['time']}\n\n"
            )

        return message

    else:

        return """
I can help with:

🧭 Navigation

🍔 Food

🚗 Parking

👥 Crowd

🏆 Tournament

🚑 Emergency

♿ Accessibility
"""