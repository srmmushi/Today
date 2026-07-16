"""Font management for ASCII art rendering."""

from typing import Dict, List, Optional, Set

from config.defaults import DEFAULT_FONT


class FontManager:
    """Manages font discovery, validation, and enumeration."""

    def __init__(self):
        self._font_names: Optional[Set[str]] = None
        self._font_cache: Dict[str, bool] = {}
        self.default_font = DEFAULT_FONT

    def get_available_fonts(self) -> List[str]:
        try:
            from art import FONT_NAMES
            self._font_names = set(FONT_NAMES)
            return sorted(self._font_names)
        except ImportError:
            return self._get_fallback_fonts()

    def _get_fallback_fonts(self) -> List[str]:
        return [
            "3-d", "3d_diagonal", "3x5", "4x4_offr",
            "acrobatic", "alligator", "alphabet", "arrows",
            "banner", "barbwire", "basic", "big",
            "bigfig", "binary", "block", "bubble",
            "bulbhead", "caligraphy", "caligraphy2", "catwalk",
            "chunky", "coinstak", "colossal", "computer",
            "contessa", "contrast", "cosmic", "cosmike",
            "crawford", "cricket", "cursive", "cyberlarge",
            "cybermedium", "cybersmall", "diamond", "digital",
            "doom", "dotmatrix", "double", "drpepper",
            "dwhistled", "eftiwater", "eight", "epic",
            "fender", "fourtops", "fraktur", "funky",
            "future", "ghost", "gothic", "graffiti",
            "grandprix", "grape", "green", "greek",
            "heart_left", "heart_right", "henry3d", "hex",
            "hieroglyphics", "hollywood", "iceland", "impossible",
            "invita", "isometric1", "isometric2", "isometric3",
            "isometric4", "italic", "ivrit", "jacky",
            "jolly", "journey", "kban", "keyboard",
            "knob", "konto", "kontoslant", "l4me",
            "larry3d", "lcd", "lean", "letters",
            "light", "linux", "lockergnome", "madrid",
            "marquee", "maxfour", "mike", "mini",
            "mirror", "mnemonic", "morse", "morse2",
            "moscol", "msku", "mugshot", "nancyj",
            "nancyj_fancy", "nancyj_improved", "nancyj_underlined",
            "nipples", "nvscript", "o8", "octal",
            "ogre", "oldbanner", "pawp", "pegs",
            "pencils", "penta", "pepper", "poison",
            "puffy", "pyramid", "radio", "raven",
            "rectangles", "red_phoenix", "relief", "relief2",
            "rev", "reverse", "roman", "rot13",
            "rotated", "rounded", "rowancap", "rozzo",
            "runic", "runyc", "sblood", "scary",
            "script", "sentence", "serifcap", "shadow",
            "shimrod", "short", "skate_ord", "skate_rod",
            "skater", "sketch", "slant", "slide",
            "slscript", "smile", "smkeyboard", "smscript",
            "smshadow", "smslant", "smtengwar", "space_op",
            "stacey", "stampatello", "standard", "starwars",
            "stellar", "stop", "straight", "sttangi",
            "sub_zero", "tarty1", "tarty10", "tarty11",
            "tarty12", "tarty13", "tarty14", "tarty15",
            "tarty16", "tarty17", "tarty18", "tarty19",
            "tarty2", "tarty20", "tarty21", "tarty22",
            "tarty23", "tarty24", "tarty25", "tarty26",
            "tarty27", "tarty28", "tarty29", "tarty3",
            "tarty30", "tarty31", "tarty32", "tarty33",
            "tarty34", "tarty35", "tarty36", "tarty37",
            "tarty38", "tarty39", "tarty4", "tarty40",
            "tarty41", "tarty42", "tarty43", "tarty44",
            "tarty45", "tarty46", "tarty47", "tarty48",
            "tarty49", "tarty5", "tarty50", "tarty51",
            "tarty52", "tarty53", "tarty54", "tarty55",
            "tarty56", "tarty57", "tarty58", "tarty59",
            "tarty6", "tarty60", "tarty61", "tarty62",
            "tarty63", "tarty64", "tarty65", "tarty66",
            "tarty67", "tarty68", "tarty69", "tarty7",
            "tarty70", "tarty71", "tarty72", "tarty73",
            "tarty74", "tarty75", "tarty76", "tarty77",
            "tarty78", "tarty79", "tarty8", "tarty80",
            "tarty81", "tarty82", "tarty83", "tarty84",
            "tarty85", "tarty86", "tarty87", "tarty88",
            "tarty89", "tarty9", "tarty90", "tarty91",
            "tarty92", "tarty93", "tarty94", "tarty95",
            "tarty96", "tarty97", "tarty98", "tarty99",
            "term", "test", "thick", "thin",
            "thorned", "tickertape", "ticks", "ticksslant",
            "tiles", "tinker-toy", "tomahawk", "tombstone",
            "train", "trek", "tsalagi", "tubular",
            "twin", "twisted", "two_point", "type_set",
            "ucf_fan", "ugalympi", "unbalanced", "unarmed",
            "univers", "usa_pq", "varsity", "wavy",
            "weird", "whimsy", "wizard",
        ]

    def is_valid_font(self, font_name: str) -> bool:
        if font_name in self._font_cache:
            return self._font_cache[font_name]
        if self._font_names is None:
            self.get_available_fonts()
        is_valid = font_name in (self._font_names or set())
        self._font_cache[font_name] = is_valid
        return is_valid

    def resolve_font(self, font_name: Optional[str]) -> str:
        if font_name and self.is_valid_font(font_name):
            return font_name
        return self.default_font

    def get_font_categories(self) -> Dict[str, List[str]]:
        fonts = self.get_available_fonts()
        return {
            "3d": [f for f in fonts if "3d" in f.lower() or "3-" in f.lower()],
            "tarty": [f for f in fonts if "tarty" in f.lower()],
            "digital": [f for f in fonts if any(w in f.lower() for w in ["digital", "cyber", "computer"])],
            "script": [f for f in fonts if any(w in f.lower() for w in ["script", "cursive", "hand"])],
            "decorative": [f for f in fonts if any(w in f.lower() for w in ["bubble", "chunky", "graffiti", "shadow"])],
            "retro": [f for f in fonts if any(w in f.lower() for w in ["doom", "epic", "retro", "vintage"])],
            "mini": [f for f in fonts if any(w in f.lower() for w in ["mini", "tiny", "small"])],
            "symbol": [f for f in fonts if any(w in f.lower() for w in ["emoji", "symbol", "morse", "binary"])],
        }
