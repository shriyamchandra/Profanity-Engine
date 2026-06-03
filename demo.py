from filter import ProfanityFilter

def main():
    engine = ProfanityFilter()
    print("=== Profanity Filter Demo ===")
    print("Type any string to test the engine. Type 'exit' to quit.\n")
    
    while True:
        try:
            text = input("User> ")
            if text.strip().lower() == 'exit':
                break
                
            result = engine.check_profanity(text)
            
            if result['is_profane']:
                censored = engine.censor(text)
                print(f"[BLOCKED] Profanity detected! Matched words: {result['matched_words']}")
                print(f"Censored version: {censored}\n")
            else:
                print("[ALLOW] Message is clean.\n")
                
        except (KeyboardInterrupt, EOFError):
            break

if __name__ == "__main__":
    main()
