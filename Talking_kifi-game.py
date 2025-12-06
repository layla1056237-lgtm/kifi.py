import time
import random

def say(text):
    """Print text with typewriter effect (0.02s per character)."""
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.02)
    print()  # newline

def get_choice(options):
    """Shows numbered options and returns the chosen option string."""
    while True:
        for i, opt in enumerate(options, start=1):
            print(f"{i}. {opt}")
        choice = input("> ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(options):
                return options[idx - 1]
        print("Kifi tilts their head. 'I didn't understand that, try a number.'")

def detect_mood(user_text):
    """
    Baby AI: tries to guess the player's mood from what they type.
    Returns one of: happy, sad, stressed
    """
    t = user_text.lower()
    
    happy_words = ["happy", "good", "great", "excited", "amazing", "fine"]
    sad_words = ["sad", "down", "depressed", "upset", "lonely", "hurt"]
    stressed_words = ["stressed", "anxious", "worried", "overwhelmed", "tense"]
    
    if any(w in t for w in happy_words):
        return "happy"
    if any(w in t for w in sad_words):
        return "sad"
    if any(w in t for w in stressed_words):
        return "stressed"
    
    # If we don't know, guess something
    return random.choice(["happy", "sad", "stressed"])

def intro():
    say("A soft glow appears on your screen, and a small creature pops up.")
    say('"Hi! I\'m Kifi, your talking buddy!"')
    name = input("Kifi: 'What should I call you? ' ")
    if not name.strip():
        name = "friend"
    say(f'"Nice to meet you, {name}!"')
    return name

def scene_happy(state):
    say("Kifi bounces in excitement. 'Happy mood unlocked! Time for an adventure!'")
    say("You appear in a glowing candy forest where the trees hum with cheerful music.")
    choice = get_choice([
        "Dance with Kifi under the gumdrop trees",
        "Sprint ahead down the neon path",
        "Sit quietly and enjoy the vibe"
    ])
    
    if "Dance" in choice:
        say("You and Kifi dance ridiculously. The trees clap their leaves with joy.")
        state["trust"] += 2
    elif "Sprint" in choice:
        say("You rush ahead. Kifi tries to keep up, laughing between breaths.")
        state["energy"] -= 1
    else:
        say("You sit together in comfortable silence. The forest hums around you.")
        state["trust"] += 1

def scene_sad(state):
    say("Kifi's glow softens. 'Okay... time for a gentle adventure.'")
    say("You appear in a cozy room with fairy lights, a soft chair, and a window showing rain.")
    choice = get_choice([
        "Tell Kifi what's been bothering you",
        "Ask Kifi for a distraction story",
        "Say you don't want to talk, just sit together"
    ])
    
    if "bothering" in choice:
        say("You talk. Kifi listens. They don't interrupt. The room feels safer.")
        state["trust"] += 2
    elif "distraction" in choice:
        say("Kifi tells a silly story to make you laugh.")
        state["energy"] += 1
    else:
        say("You sit in silence. Kifi leans against your arm, no words needed.")
        state["trust"] += 1

def scene_stressed(state):
    say("Kifi glows with a calming blue light. 'Stressed? Let's find you peace.'")
    say("You appear in a serene garden with gentle flowing water and soft grass.")
    choice = get_choice([
        "Take deep breaths with Kifi",
        "Walk slowly through the garden",
        "Lie down and watch the clouds drift by"
    ])
    
    if "deep breaths" in choice:
        say("You breathe in and out together. With each breath, you feel calmer.")
        state["energy"] += 1
    elif "Walk" in choice:
        say("You stroll through the garden at a peaceful pace. Your shoulders relax.")
        state["trust"] += 1
    else:
        say("You lie down. Kifi settles beside you as clouds float lazily overhead.")
        state["trust"] += 2

def run_scene_for_mood(mood, state):
    if mood == "happy":
        scene_happy(state)
    elif mood == "sad":
        scene_sad(state)
    else:
        scene_stressed(state)

def outro(name, state):
    say("The screen slowly fades to your normal desktop.")
    say(f'"Thanks for exploring with me today, {name}."')
    
    if state["trust"] >= 4:
        say('"I feel like I know you a tiny bit better now. That feels... nice."')
    else:
        say('"Next time, maybe we can explore even more together."')
    
    say("Kifi waves, then shrinks to a tiny icon in the corner of your screen.")

def main():
    state = {"trust": 0, "energy": 3}
    
    name = intro()
    
    say("Kifi hops in place. 'We can do a few short scenes based on your mood, okay?'")
    
    for round_num in range(3):
        say(f"\n--- Mood Round {round_num + 1} ---")
        mood_text = input("Kifi: 'How are you feeling right now? ' ")
        mood = detect_mood(mood_text)
        say(f'Kifi squints. "Hmm... I think you feel {mood} right now."')
        run_scene_for_mood(mood, state)
        
        if round_num < 2:
            cont = input("Kifi: 'Wanna do another scene? (yes/no) ' ").strip().lower()
            if cont not in ["yes", "y", "yeah", "ok", "okay", "sure"]:
                break
    
    outro(name, state)
    say("GAME OVER (for now).")

if __name__ == "__main__":
    main()

