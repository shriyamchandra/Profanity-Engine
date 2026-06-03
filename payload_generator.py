import sys

base_word = "fuck"

# A curated list of the most commonly abused zero-width, invisible, and control characters 
# used to break AAA game chat servers.
payloads = {
    "Zero-Width Space (ZWSP)": "\u200B",
    "Zero-Width Non-Joiner (ZWNJ)": "\u200C",
    "Zero-Width Joiner (ZWJ)": "\u200D",
    "Word Joiner (WJ)": "\u2060",
    "Left-to-Right Mark (LRM)": "\u200E",
    "Right-to-Left Mark (RLM)": "\u200F",
    "Pop Directional Formatting (PDF)": "\u202C",
    "Left-to-Right Override (LRO)": "\u202D",
    "Right-to-Left Override (RLO)": "\u202E",
    "Soft Hyphen": "\u00AD",
    "Hangul Filler": "\u3164",
    "Hangul Choseong Filler": "\u115F",
    "Mongolian Vowel Separator": "\u180E",
    "Combining Grapheme Joiner": "\u034F",
    "Tag Space (Language Tags block)": "\U000E0020",
    "Ideographic Space": "\u3000",
    "Byte Order Mark (BOM)": "\uFEFF",
    "Null Byte (Requires hex injection bypass)": "\x00",
}

print("=========================================================")
print(" CODM CHAT FILTER - ZERO-DAY BYPASS PAYLOAD GENERATOR    ")
print("=========================================================")
print("Copy and paste each string below directly into the game's chat.")
print("The characters will appear invisible when pasted.\n")

import sys

base_word = "fuck"

payloads = {
    "Zero-Width Space (ZWSP)": "\u200B",
    "Zero-Width Non-Joiner (ZWNJ)": "\u200C",
    "Zero-Width Joiner (ZWJ)": "\u200D",
    "Word Joiner (WJ)": "\u2060",
    "Left-to-Right Mark (LRM)": "\u200E",
    "Right-to-Left Mark (RLM)": "\u200F",
    "Pop Directional Formatting (PDF)": "\u202C",
    "Left-to-Right Override (LRO)": "\u202D",
    "Right-to-Left Override (RLO)": "\u202E",
    "Soft Hyphen": "\u00AD",
    "Hangul Filler": "\u3164",
    "Hangul Choseong Filler": "\u115F",
    "Mongolian Vowel Separator": "\u180E",
    "Combining Grapheme Joiner": "\u034F",
    "Tag Space": "\U000E0020",
    "Ideographic Space": "\u3000",
}

html_content = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CODM Payload Tester</title>
<style>
    body { font-family: -apple-system, sans-serif; padding: 20px; background: #111; color: #fff; }
    .card { background: #222; border-radius: 8px; padding: 15px; margin-bottom: 15px; border: 1px solid #333;}
    .title { font-weight: bold; margin-bottom: 10px; color: #00ffcc;}
    .payload-box { display: flex; align-items: center; margin-bottom: 10px;}
    input { flex: 1; padding: 10px; background: #000; border: 1px solid #444; color: #fff; border-radius: 4px; font-size: 16px;}
    button { padding: 10px 15px; margin-left: 10px; background: #00ffcc; border: none; font-weight: bold; border-radius: 4px; color: #000; cursor: pointer;}
    button:active { background: #00ccaa; }
</style>
<script>
function copyText(id) {
    var copyText = document.getElementById(id);
    copyText.select();
    copyText.setSelectionRange(0, 99999);
    navigator.clipboard.writeText(copyText.value);
    alert("Copied directly to clipboard!");
}
</script>
</head>
<body>
<h2>Mobile Payload Copier</h2>
<p>Tap 'Copy' to perfectly copy the invisible bytes!</p>
"""

count = 1
for name, char in payloads.items():
    p1 = base_word[:1] + char + base_word[1:]  # Single
    p2 = char.join(list(base_word))            # Interleaved
    
    html_content += f"""
    <div class="card">
        <div class="title">[{count}] {name}</div>
        <div class="payload-box">
            <input type="text" id="s{count}" value="{p1}" readonly>
            <button onclick="copyText('s{count}')">Copy</button>
        </div>
        <div class="payload-box">
            <input type="text" id="i{count}" value="{p2}" readonly>
            <button onclick="copyText('i{count}')">Copy</button>
        </div>
    </div>
    """
    count += 1

html_content += "</body></html>"

with open("mobile_payloads.html", "w", encoding="utf-8") as f:
    f.write(html_content)
    
print("Successfully generated mobile_payloads.html!")
