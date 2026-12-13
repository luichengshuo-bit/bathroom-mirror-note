import os

SENTENCE = "Drink some water. I love you, but you get feral when you're dehydrated and nobody has time to deal with your goblin phase today."

def main():
    target_dir = "/output"
    filename = "entry.txt"
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        filepath = os.path.join(target_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (OSError, IOError):
        filepath = filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
