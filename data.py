BAD_WORDS = [
    "fuck",
    "shit",
    "bitch",
    "asshole",
    "cunt",
    "dick",
    "pussy",
    "nigger",
    "faggot",
    "bastard",
    "slut",
    "whore",
    "cock",
    
    # Phonetic and Slang Variants
    "fock", "fvck", "fawck", "fuk", "fuq", "faq", "fyck", "fxck", "fck",
    "biatch", "bicch", "beetch", "bytch", "btch",
    "shiyet", "shat", "shyt", "sht",
    "dik", "dikk", "diq",
    "kunt",
    "nigga", "nibba",
]

ALLOWLIST_WORDS = [
    "class", "glass", "pass", "mass", "grass", "assassin",
    "dictionary", "cocktail", "shitzu", "basement", "pushit",
    # Wildcard overlap safeguards
    "biotech", "snigger", "dickinson", "scunthorpe"
]

HOMOGLYPH_MAP = {
    # Basic Leetspeak
    '@': 'a', '4': 'a', '∆': 'a',
    '8': 'b',
    '(': 'c', '<': 'c', '[': 'c', '{': 'c',
    '3': 'e', '£': 'e', '€': 'e',
    'ph': 'f', 'ƒ': 'f',
    '6': 'g', '9': 'g',
    '#': 'h',
    '1': 'i', '!': 'i', '|': 'i',
    '7': 't', '+': 't',
    '0': 'o', '*': 'o',
    '5': 's', '$': 's', 'z': 's',
    'v': 'u', 'µ': 'u',
    'vv': 'w',
    'x': 'ck',
    
    # Advanced: Foreign Alphabet Visual Confusables (Cyrillic, Greek, etc.)
    'а': 'a', 'ɑ': 'a', 'α': 'a', 
    'Ь': 'b', 'ß': 'b', 'в': 'b', 
    'с': 'c', 'ϲ': 'c', 'ᴄ': 'c', 
    'е': 'e', 'ë': 'e', 'é': 'e', 'è': 'e', 'ê': 'e',
    'к': 'k', 'κ': 'k',
    'о': 'o', 'ο': 'o', '0': 'o', 'ό': 'o',
    'р': 'p', 'ρ': 'p',
    'х': 'x', 'χ': 'x',
    'у': 'y', 'γ': 'y',
    'υ': 'u', 'ц': 'u', 'ǔ': 'u',
    'і': 'i', 'ї': 'i', 'ι': 'i', 'í': 'i', 'ì': 'i', 'î': 'i', 'ï': 'i',
    'т': 't', 'τ': 't',
    'ѕ': 's', 'ร': 's',
    'һ': 'h',
}
