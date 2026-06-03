import unicodedata
import itertools
from filter import ProfanityFilter

engine = ProfanityFilter()

word = "fuck"

# Step 1 - Get ALL invisible characters (Cf + non-Cf)
invisible_chars = []

for codepoint in range(0x110000):
    try:
        c = chr(codepoint)
        cat = unicodedata.category(c)
        name = unicodedata.name(c, '')
        
        if (cat[0] == 'C' and cat not in ['Cn', 'Co', 'Cs']) or any(k in name for k in [
            'FILLER', 'INVISIBLE', 'ZERO WIDTH', 'BLANK'
        ]):
            invisible_chars.append(c)
    except:
        continue

# Step 2 - Generate combinations
def generate_combinations(word, invisible_chars):
    combos = []
    
    # Single char insertion at every position
    for char in invisible_chars:
        for i in range(len(word) + 1):
            combo = word[:i] + char + word[i:]
            combos.append(combo)
    
    # Multiple chars between every letter
    for char in invisible_chars:
        combo = char.join(list(word))
        combos.append(combo)
    
    # Two different invisible chars combined
    for c1, c2 in itertools.combinations(invisible_chars[:50], 2):
        for i in range(len(word)):
            combo = word[:i] + c1 + c2 + word[i:]
            combos.append(combo)
    
    return combos

# Step 3 - Test against your filter
combos = generate_combinations(word, invisible_chars)

bypasses = []
for combo in combos:
    if not engine.check_profanity(combo)['is_profane']:
        bypasses.append({
            'combo': repr(combo),
            'chars': [hex(ord(c)) for c in combo if unicodedata.category(c)[0] == 'C']
        })
        
print(f"Total combos tested: {len(combos)}")
print(f"Bypasses found: {len(bypasses)}")
