import re
from data import BAD_WORDS, ALLOWLIST_WORDS, HOMOGLYPH_MAP

class ProfanityFilter:
    def __init__(self, bad_words=BAD_WORDS, allowlist=ALLOWLIST_WORDS, homoglyph_map=HOMOGLYPH_MAP):
        self.bad_words = set(bad_words)
        self.allowlist = set(allowlist)
        self.homoglyph_map = homoglyph_map
        
        # Precompile regex for invisible characters and symbols
        # Includes zero-width space, joiners, directional overrides, NO-BREAK space
        # Includes Hangul Fillers (\u115F, \u1160, \u3164, \uFFA0) which are invisible but classify as letters
        self.invisible_regex = re.compile(r'[\u200B-\u200D\uFEFF\u202A-\u202E\u00A0\u115F\u1160\u3164\uFFA0]')
        
        # Matches common delimiters used to space out words: periods, spaces, dashes
        self.delimiter_regex = re.compile(r"[_.,\-\s\'\"]+")
        
        # Create a deduped dictionary of bad words
        self.deduped_bad_words = {self.deduplicate_chars(w): w for w in self.bad_words}

    def deduplicate_chars(self, text: str) -> str:
        """Squashes consecutive identical characters to a single character."""
        if not text:
            return text
        result = [text[0]]
        for char in text[1:]:
            if char != result[-1]:
                result.append(char)
        return "".join(result)

    def process_texts(self, raw_text: str) -> list:
        """Fully normalizes text into multiple variations for strict evaluation."""
        normalized = raw_text.lower()
        normalized = self.invisible_regex.sub('', normalized)
        
        # Variation 1: Map homoglyphs, then remove typical delimiters
        var1 = normalized
        for key, value in sorted(self.homoglyph_map.items(), key=lambda x: len(x[0]), reverse=True):
            var1 = var1.replace(key, value)
        var1 = self.delimiter_regex.sub('', var1)
        
        # Variation 2: Aggressively strip ALL non-alphanumeric characters (ignores homoglyphs)
        # This catches f*u*c*k where * is mapped to 'o' in homoglyphs but is used as a delimiter here.
        aggressive_regex = re.compile(r"[^\w]+")
        var2 = aggressive_regex.sub('', normalized)

        return [var1, var2]

    def check_profanity(self, raw_text: str) -> dict:
        """Checks for profanity using multiple layers of detection."""
        variations = self.process_texts(raw_text)
        
        # Add fully reversed string permutations for Anagram bypass detection
        reversed_variations = [v[::-1] for v in variations]
        all_variations = variations + reversed_variations
        
        matched = []
        
        for processed in all_variations:
            deduped = self.deduplicate_chars(processed)
            safe_processed = processed
            safe_deduped = deduped
            
            # Mask out allowlist words
            for allowed in self.allowlist:
                if allowed in safe_processed:
                    safe_processed = safe_processed.replace(allowed, '')
                allowed_deduped = self.deduplicate_chars(allowed)
                if allowed_deduped in safe_deduped:
                    safe_deduped = safe_deduped.replace(allowed_deduped, '')
            
            # Standard & Deduped text checks
            for bad_word in self.bad_words:
                if bad_word in safe_processed:
                    matched.append(bad_word)
            for dedup_bad, real_bad in self.deduped_bad_words.items():
                if dedup_bad in safe_deduped:
                    matched.append(real_bad)
                    
            # --- PHASE 2 INTERLEAVING PROTECTION ---
            # Builds a regex like f.?u.?c.?k to catch f x u a c q k
            for bad_word in self.bad_words:
                # Compile wildly aggressive regex per bad word
                interleaved_pattern = r'.?'.join(list(self.deduplicate_chars(bad_word)))
                if re.search(interleaved_pattern, safe_processed):
                    matched.append(bad_word)
                    
        matched_set = list(set(matched))
                
        return {
            'is_profane': len(matched_set) > 0,
            'matched_words': matched_set
        }
        
    def censor(self, text: str, censor_char='*') -> str:
        """Returns fully masked string if profane, otherwise original text."""
        result = self.check_profanity(text)
        if result['is_profane']:
            return censor_char * len(text)
        return text
