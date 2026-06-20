"""
Approximate calorie values for the 101 Food-101 classes.

Values are rough estimates for a TYPICAL single serving and are meant for
demonstration only -- real calories vary widely with portion size, recipe,
and preparation. Each entry stores kcal and a short serving description.
"""

CALORIE_DB = {
    "apple_pie":               {"calories": 296, "serving": "1 slice"},
    "baby_back_ribs":          {"calories": 540, "serving": "half rack"},
    "baklava":                 {"calories": 245, "serving": "1 piece"},
    "beef_carpaccio":          {"calories": 190, "serving": "1 serving"},
    "beef_tartare":            {"calories": 250, "serving": "1 serving"},
    "beet_salad":              {"calories": 120, "serving": "1 bowl"},
    "beignets":                {"calories": 290, "serving": "3 pieces"},
    "bibimbap":                {"calories": 580, "serving": "1 bowl"},
    "bread_pudding":           {"calories": 300, "serving": "1 serving"},
    "breakfast_burrito":       {"calories": 480, "serving": "1 burrito"},
    "bruschetta":              {"calories": 190, "serving": "3 pieces"},
    "caesar_salad":            {"calories": 320, "serving": "1 bowl"},
    "cannoli":                 {"calories": 220, "serving": "1 piece"},
    "caprese_salad":           {"calories": 250, "serving": "1 serving"},
    "carrot_cake":             {"calories": 415, "serving": "1 slice"},
    "ceviche":                 {"calories": 180, "serving": "1 serving"},
    "cheesecake":              {"calories": 400, "serving": "1 slice"},
    "cheese_plate":            {"calories": 420, "serving": "1 serving"},
    "chicken_curry":           {"calories": 440, "serving": "1 serving"},
    "chicken_quesadilla":      {"calories": 510, "serving": "1 quesadilla"},
    "chicken_wings":           {"calories": 430, "serving": "6 wings"},
    "chocolate_cake":          {"calories": 350, "serving": "1 slice"},
    "chocolate_mousse":        {"calories": 250, "serving": "1 serving"},
    "churros":                 {"calories": 290, "serving": "2 pieces"},
    "clam_chowder":            {"calories": 200, "serving": "1 cup"},
    "club_sandwich":           {"calories": 590, "serving": "1 sandwich"},
    "crab_cakes":              {"calories": 160, "serving": "1 cake"},
    "creme_brulee":            {"calories": 300, "serving": "1 serving"},
    "croque_madame":           {"calories": 500, "serving": "1 serving"},
    "cup_cakes":               {"calories": 200, "serving": "1 cupcake"},
    "deviled_eggs":            {"calories": 130, "serving": "2 halves"},
    "donuts":                  {"calories": 250, "serving": "1 donut"},
    "dumplings":               {"calories": 280, "serving": "4 pieces"},
    "edamame":                 {"calories": 120, "serving": "1 cup"},
    "eggs_benedict":           {"calories": 460, "serving": "1 serving"},
    "escargots":               {"calories": 200, "serving": "6 pieces"},
    "falafel":                 {"calories": 330, "serving": "4 balls"},
    "filet_mignon":            {"calories": 350, "serving": "6 oz"},
    "fish_and_chips":          {"calories": 760, "serving": "1 serving"},
    "foie_gras":               {"calories": 460, "serving": "1 serving"},
    "french_fries":            {"calories": 365, "serving": "medium"},
    "french_onion_soup":       {"calories": 290, "serving": "1 bowl"},
    "french_toast":            {"calories": 350, "serving": "2 slices"},
    "fried_calamari":          {"calories": 300, "serving": "1 serving"},
    "fried_rice":              {"calories": 350, "serving": "1 cup"},
    "frozen_yogurt":           {"calories": 220, "serving": "1 serving"},
    "garlic_bread":            {"calories": 200, "serving": "2 slices"},
    "gnocchi":                 {"calories": 250, "serving": "1 cup"},
    "greek_salad":             {"calories": 210, "serving": "1 bowl"},
    "grilled_cheese_sandwich": {"calories": 400, "serving": "1 sandwich"},
    "grilled_salmon":          {"calories": 370, "serving": "1 fillet"},
    "guacamole":               {"calories": 230, "serving": "1 serving"},
    "gyoza":                   {"calories": 280, "serving": "5 pieces"},
    "hamburger":               {"calories": 540, "serving": "1 burger"},
    "hot_and_sour_soup":       {"calories": 160, "serving": "1 bowl"},
    "hot_dog":                 {"calories": 290, "serving": "1 with bun"},
    "huevos_rancheros":        {"calories": 450, "serving": "1 serving"},
    "hummus":                  {"calories": 180, "serving": "1 serving"},
    "ice_cream":               {"calories": 270, "serving": "1 serving"},
    "lasagna":                 {"calories": 450, "serving": "1 serving"},
    "lobster_bisque":          {"calories": 280, "serving": "1 bowl"},
    "lobster_roll_sandwich":   {"calories": 440, "serving": "1 roll"},
    "macaroni_and_cheese":     {"calories": 380, "serving": "1 serving"},
    "macarons":                {"calories": 180, "serving": "2 pieces"},
    "miso_soup":               {"calories": 70,  "serving": "1 bowl"},
    "mussels":                 {"calories": 290, "serving": "1 serving"},
    "nachos":                  {"calories": 560, "serving": "1 serving"},
    "omelette":                {"calories": 320, "serving": "1 serving"},
    "onion_rings":             {"calories": 410, "serving": "1 serving"},
    "oysters":                 {"calories": 110, "serving": "6 pieces"},
    "pad_thai":                {"calories": 500, "serving": "1 serving"},
    "paella":                  {"calories": 600, "serving": "1 serving"},
    "pancakes":                {"calories": 350, "serving": "3 pancakes"},
    "panna_cotta":             {"calories": 280, "serving": "1 serving"},
    "peking_duck":             {"calories": 420, "serving": "1 serving"},
    "pho":                     {"calories": 480, "serving": "1 bowl"},
    "pizza":                   {"calories": 285, "serving": "1 slice"},
    "pork_chop":               {"calories": 290, "serving": "1 chop"},
    "poutine":                 {"calories": 740, "serving": "1 serving"},
    "prime_rib":               {"calories": 540, "serving": "1 serving"},
    "pulled_pork_sandwich":    {"calories": 530, "serving": "1 sandwich"},
    "ramen":                   {"calories": 550, "serving": "1 bowl"},
    "ravioli":                 {"calories": 380, "serving": "1 serving"},
    "red_velvet_cake":         {"calories": 390, "serving": "1 slice"},
    "risotto":                 {"calories": 430, "serving": "1 serving"},
    "samosa":                  {"calories": 260, "serving": "2 pieces"},
    "sashimi":                 {"calories": 200, "serving": "1 serving"},
    "scallops":                {"calories": 200, "serving": "1 serving"},
    "seaweed_salad":           {"calories": 110, "serving": "1 serving"},
    "shrimp_and_grits":        {"calories": 450, "serving": "1 serving"},
    "spaghetti_bolognese":     {"calories": 520, "serving": "1 plate"},
    "spaghetti_carbonara":     {"calories": 580, "serving": "1 plate"},
    "spring_rolls":            {"calories": 220, "serving": "2 rolls"},
    "steak":                   {"calories": 480, "serving": "1 serving"},
    "strawberry_shortcake":    {"calories": 350, "serving": "1 serving"},
    "sushi":                   {"calories": 350, "serving": "1 roll"},
    "tacos":                   {"calories": 340, "serving": "2 tacos"},
    "takoyaki":                {"calories": 320, "serving": "6 pieces"},
    "tiramisu":                {"calories": 410, "serving": "1 serving"},
    "tuna_tartare":            {"calories": 230, "serving": "1 serving"},
    "waffles":                 {"calories": 310, "serving": "2 waffles"},
}

_DEFAULT = {"calories": None, "serving": "unknown"}


def _normalize(label: str) -> str:
    """Make a label robust to spaces / casing differences between backends."""
    return label.strip().lower().replace(" ", "_").replace("-", "_")


def get_calories(label: str) -> dict:
    """Return {'calories': int|None, 'serving': str} for a food label."""
    return CALORIE_DB.get(_normalize(label), dict(_DEFAULT))


if __name__ == "__main__":
    print(f"Total food classes in calorie DB: {len(CALORIE_DB)}")
    missing = [k for k, v in CALORIE_DB.items() if v["calories"] is None]
    print(f"Entries missing calories: {missing if missing else 'none'}")
