#!/usr/bin/env python3
# Advanced Body Systems Game (Text Mode)
# Run with: python body_systems_quiz.py
import json, random, os, sys

DATA_FILE = os.path.join(os.path.dirname(__file__), "questions.json")

def load_questions(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def clear():
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        pass

def banner():
    print("="*60)
    print("  ADVANCED BODY SYSTEMS — Learn & Play")
    print("="*60)

def ask_question(qobj, number=None):
    if number is not None:
        print(f"\nQ{number}. {qobj['q']}")
    else:
        print(f"\n{qobj['q']}")
    for i, c in enumerate(qobj["choices"]):
        print(f"  {i}) {c}")
    while True:
        ans = input("Your choice (0-3), or 'q' to quit: ").strip().lower()
        if ans == 'q':
            return None, False
        if ans.isdigit() and int(ans) in range(len(qobj["choices"])):
            idx = int(ans)
            correct = (idx == qobj["answer"])
            if correct:
                print("✅ Correct! +10 points")
            else:
                print(f"❌ Not quite. Correct answer: {qobj['choices'][qobj['answer']]}")
            print(f"Fact: {qobj['fact']}")
            print(f"{qobj.get('tip', '')}")
            return idx, correct
        else:
            print("Please enter 0, 1, 2, 3 or 'q'.")

def choose_mode(systems):
    print("\nChoose a body system to play:")
    for i, s in enumerate(systems):
        print(f"  {i}) {s}")
    print(f"  {len(systems)}) Play ALL systems (recommended)")
    print(f"  x) Exit")
    while True:
        choice = input("Your pick: ").strip().lower()
        if choice == 'x':
            return None
        if choice.isdigit():
            choice = int(choice)
            if 0 <= choice < len(systems):
                return [systems[choice]]
            if choice == len(systems):
                return systems
        print("Invalid choice. Try again.")

def award_badge(score, max_score):
    pct = (score / max_score) * 100 if max_score else 0
    if pct >= 70:
        return "⭐ Body Systems Pro"
    if pct >= 40:
        return "👍 On Your Way"
    return "🌱 Starter Scientist"

def main():
    clear()
    banner()
    try:
        data = load_questions(DATA_FILE)
    except FileNotFoundError:
        print("Could not find questions.json. Make sure it is next to this script.")
        sys.exit(1)

    systems = list(data.keys())
    while True:
        picks = choose_mode(systems)
        if picks is None:
            print("Goodbye! Stay curious.")
            break

        score = 0
        asked_total = 0
        max_score = 0

        for system in picks:
            clear()
            banner()
            print(f"System: {system}")
            qlist = data[system][:]  # copy
            random.shuffle(qlist)
            # Ask up to 3 questions per system
            subset = qlist[:3]
            for i, q in enumerate(subset, start=1):
                ans, correct = ask_question(q, number=i)
                if ans is None:  # user quit
                    print("\nReturning to main menu...")
                    break
                asked_total += 1
                max_score += 10
                if correct:
                    score += 10
            else:
                # Completed this system
                input("\nPress Enter for next system...")
                continue
            # If we broke due to quit
            break

        clear()
        banner()
        if max_score > 0:
            print(f"Final Score: {score}/{max_score}")
            print(f"Badge: {award_badge(score, max_score)}")
        print("\nThanks for playing!")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != 'y':
            print("See you next time!")
            break

if __name__ == "__main__":
    main()
