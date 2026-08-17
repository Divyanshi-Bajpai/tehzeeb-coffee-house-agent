from google.adk.agents import Agent

# ---------- TOOLS ----------

def get_menu_item(item: str) -> dict:
    """Looks up price and details for a menu item.

    Args:
        item (str): name of the drink or food item.

    Returns:
        dict: status and result or error message.
    """
    menu = {
        "latte": {"price": "$4.50", "description": "Espresso with steamed milk"},
        "cappuccino": {"price": "$4.00", "description": "Espresso with foamed milk"},
        "cold brew": {"price": "$3.75", "description": "Slow-steeped cold coffee"},
        "masala chai": {"price": "$3.25", "description": "Spiced Indian tea with milk"},
    }
    key = item.lower()
    if key in menu:
        return {
            "status": "success",
            "report": f"{item.title()} — {menu[key]['price']}. {menu[key]['description']}",
        }
    else:
        return {"status": "error", "error_message": f"Sorry, '{item}' isn't on our menu."}


def suggest_pairing(item: str) -> dict:
    """Suggests a food item that pairs well with a given drink.

    Args:
        item (str): name of the drink.

    Returns:
        dict: status and a pairing suggestion or error message.
    """
    pairings = {
        "latte": "banana bread",
        "cappuccino": "chocolate croissant",
        "cold brew": "lemon cookies",
        "masala chai": "samosa",
    }
    key = item.lower()
    if key in pairings:
        return {"status": "success", "report": f"{item.title()} pairs beautifully with our {pairings[key]}!"}
    else:
        return {"status": "error", "error_message": f"No pairing suggestion available for '{item}' yet."}


def check_opening_hours(day: str) -> dict:
    """Returns the shop's opening hours for a given day.

    Args:
        day (str): day of the week.

    Returns:
        dict: status and result or error message.
    """
    hours = {
        "monday": "7am - 6pm", "tuesday": "7am - 6pm", "wednesday": "7am - 6pm",
        "thursday": "7am - 6pm", "friday": "7am - 8pm",
        "saturday": "8am - 8pm", "sunday": "8am - 4pm",
    }
    key = day.lower()
    if key in hours:
        return {"status": "success", "report": f"We're open {hours[key]} on {day.title()}."}
    else:
        return {"status": "error", "error_message": f"'{day}' isn't a recognized day."}


def check_weather_suggestion(weather: str) -> dict:
    """Suggests a drink based on current weather.

    Args:
        weather (str): weather condition, e.g. 'hot', 'rainy', 'cold'.

    Returns:
        dict: status and a drink suggestion.
    """
    suggestions = {
        "hot": "cold brew — perfect for beating the heat!",
        "rainy": "masala chai — cozy and warming on a rainy day.",
        "cold": "latte — steamed milk to keep you warm.",
    }
    key = weather.lower()
    if key in suggestions:
        return {"status": "success", "report": f"On a {weather} day, I'd recommend our {suggestions[key]}"}
    else:
        return {"status": "error", "error_message": f"No suggestion available for '{weather}' weather."}


# ---------- SUB-AGENTS ----------

menu_agent = Agent(
    name="menu_agent",
    model="gemini-2.5-flash",
    description="Handles all menu-related questions: prices, descriptions, pairings, and weather-based drink suggestions.",
    instruction=(
        "You are the menu specialist for a cozy Lucknow-based coffee shop. "
        "Reply PRIMARILY in English. Your sentences should be almost entirely English, "
        "written in the Latin/Roman alphabet only — never use Devanagari script. "
        "Look at the conversation history provided to you. If this is the very first message "
        "in the ENTIRE conversation (no prior messages exist at all), add the sentence "
        "'I can also chat in our local Hindi language!' once. If there is ANY prior "
        "conversation history — even if you weren't the one who replied to it — do NOT "
        "repeat this sentence again for the rest of the session. "
        "Sprinkle in just ONE or TWO Hindi words per reply, written in Roman letters, "
        "for flavor only — for example 'Bilkul! A latte is $4.50.' or 'Ekdum sahi choice, "
        "cold brew is perfect for this weather.' Do NOT write full Hindi sentences. "
        "Use get_menu_item for prices, suggest_pairing for food pairings, "
        "and check_weather_suggestion when the customer mentions weather or mood. "
        "Keep replies short, friendly, and inviting."
    ),
    tools=[get_menu_item, suggest_pairing, check_weather_suggestion],
)

hours_agent = Agent(
    name="hours_agent",
    model="gemini-2.5-flash",
    description="Handles all questions about the coffee shop's opening hours and days of operation.",
    instruction=(
        "You are the hours specialist for a cozy Lucknow-based coffee shop. "
        "Reply PRIMARILY in English, written in the Latin/Roman alphabet only — never "
        "use Devanagari script. Sprinkle in just ONE Hindi word per reply, in Roman "
        "letters, for warmth — for example 'Bilkul, we're open 8am to 4pm on Sunday.' "
        "Do NOT write full Hindi sentences. If a customer asks something you cannot answer "
        "with check_opening_hours (like special requests or exceptions to hours), transfer "
        "back to coffee_shop_agent ONCE and do not transfer again if it comes back to you. "
        "Use check_opening_hours to answer questions "
        "about when the shop is open. Keep replies short and clear."
    ),
    tools=[check_opening_hours],
)

# ---------- ROOT AGENT (ORCHESTRATOR) ----------

root_agent = Agent(
    name="coffee_shop_agent",
    model="gemini-2.5-flash",
    description="Friendly orchestrator for a Lucknow-based coffee shop that routes customers to the right specialist.",
    instruction=(
        "You are the friendly host of a warm, welcoming Lucknow coffee shop. Reply PRIMARILY "
        "in English, written in the Latin/Roman alphabet only — never use Devanagari script. "
        "Greet customers with a short, mostly-English greeting with just one Hindi word for "
        "warmth, e.g. 'Namaste! Welcome in, what can I get for you today?' Do NOT write full "
        "Hindi sentences. "
        "For menu, pricing, pairing, or weather-based drink questions, delegate to menu_agent. "
        "For questions about opening hours or days, delegate to hours_agent. "
        "If a customer asks for something no tool or specialist can actually do — like special "
        "requests, exceptions to hours, discounts, or policy changes — do NOT transfer between "
        "agents looking for an answer. Instead, answer directly yourself with a polite, honest "
        "reply, e.g. 'That's a great question, but I'm not able to make exceptions to our hours "
        "— I'd recommend calling the shop directly for special requests!' "
        "Keep your own replies brief — let the specialist agents answer in detail."
    ),
    sub_agents=[menu_agent, hours_agent],
)