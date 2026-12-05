"""
persona.py  --  YOUR BOT'S PERSONALITY LIVES HERE.

This file is only data: a name, phrases, and word lists. You will edit it in
every stage. The more creative you get here, the more your bot feels like a
real character (a sarcastic coach? a pirate? a robot who loves pizza?).

Other files borrow this data with an import, like:
    from persona import BOT_NAME
"""

# ---------------------------------------------------------------------------
# BASICS
# ---------------------------------------------------------------------------
BOT_NAME = "COLT"  # TODO: rename your bot!

GREETING = "Hello, I am {name}. Tell me what is on your mind."
FAREWELL = "Goodbye. It was nice talking with you."

# ---------------------------------------------------------------------------
# STAGE 2: topic words and the replies the bot can choose from.
# Format:  "word the user types": ["reply 1", "reply 2", ...]
# TODO: add at least 5 topics of your own!
# ---------------------------------------------------------------------------
RESPONSES = {
    "school": [
        "What part of school is on your mind?",
        "Is school getting easier or harder lately?",
        "Tell me about your favorite class. Or your least favorite.",
    ],
    "family": [
        "Tell me more about your family.",
        "How do you get along with your family?",
        "Who in your family do you talk to the most?",
    ],
    "sports": [
        "What do you love most about playing sports?",
        "Do you play better alone or with a team?",
        "What is the hardest part of training?",
    ],
    "sad": [
        "I am sorry you feel that way. What happened?",
        "When did you start feeling sad?",
        "Is there anything that usually cheers you up?",
    ],
    "happy": [
        "That is great! What made you happy?",
        "Tell me more about what is going well.",
    ],
    "computer": [
        "Do you like working with computers?",
        "What would you build if you could build anything?",
    ],
    "food": [
        "What is your favorite meal?",
        "Do you cook, or do you just eat?",
    ],
    "friends": [
        "What do you like most about your friends?",
        "Do your friends feel the same way?",
    ],
     "college": [
            "Where do you want to go?",
            "What are you going to study?",
            "Is applying to college stressing you out?"
    ],
    "music": [
            "What kind of music do you like?",
            "Who is your favorite artist?",
            "Do you play an instrument?"
    ],
     "work": [
        "Where do you work?",
        "Is work something you enjoy or something you have to do?",
        "What is the best part of your job?",
    ],
     "movies": [
        "What is your favorite movie?",
        "Do you prefer to watch movies at home or in a theater?",
        "What is the last movie you saw?",
    ],
"pets": [
        "Tell me about your pet. What is its name?",
        "What is the funniest thing your pet has done?",
        "If you could have any pet, what would it be?",
    ],

}

DEFAULT_RESPONSES = [
    "Please go on.",
    "I see. Tell me more.",
    "Interesting. Why do you say that?",
    "How does that make you feel?",
]

# ---------------------------------------------------------------------------
# STAGE 3: words too boring to "riff" on, and templates to riff with.
# {word} gets replaced by the important word the bot found.
# TODO: add more stop words and at least 5 templates of your own.
# ---------------------------------------------------------------------------
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "so", "if", "of", "to", "in", "on",
    "at", "for", "with", "about", "as", "by", "from", "up", "out",
    "i", "me", "my", "mine", "you", "your", "we", "our", "they", "them",
    "he", "she", "it", "its", "his", "her", "this", "that", "these", "those",
    "am", "is", "are", "was", "were", "be", "been", "do", "does", "did",
    "have", "has", "had", "will", "would", "can", "could", "just", "very",
    "really", "not", "no", "yes", "like", "get", "got", "im", "dont", "its",
    "what", "when", "why", "how", "who", "there", "here", "then", "than", 
    "also", "too", "much", "many", "some", "any", "all", "one", "thing",
    "something", "because", "maybe", "still", "even", "pretty",
}

RIFF_TEMPLATES = [
    "Tell me more about {word}.",
    "Why does {word} matter to you?",
    "How does {word} make you feel?",
    "What comes to mind when you think about {word}?",
    "Let's talk about {word}. What happened?",
    "Is {word} something you think about often?",
    "I wonder what {word} means to you.",
    "What would your best friend say about {word}?",
    "Tell me about a time when {word} was on your mind.",
    "How long have you been thinking about {word}?",
    "What would make {word} feel easier?",
]

# ---------------------------------------------------------------------------
# STAGE 4: pronoun swapping, and groups of related words.
# ---------------------------------------------------------------------------
REFLECTIONS = {
    "i": "you",
    "me": "you",
    "my": "your",
    "mine": "yours",
    "myself": "yourself",
    "am": "are",
    "you": "I",
    "your": "my",
    "are": "am",
}

# Each topic (a key from RESPONSES) lists words that should ALL trigger it.
# This is a hand-made version of "words that mean similar things".
# TODO: add more words to every group, and add groups for your new topics.
TOPIC_GROUPS = {
    "family": ["family", "mom", "mother", "dad", "father", "parents", "sister", "brother", "uncle", "aunt", "grandma", "grandpa", "cousin"],
    "school": ["school", "homework", "teacher", "class", "test", "exam", "grade", "grades", "midterm", "finals", "syllabus", "professor", "teacher"],
    "sports": ["sports", "wrestling", "soccer", "football", "practice", "game", "team", "coach", "baseball", "basketball", "hockey", "tennis", "track"],
    "sad": ["sad", "unhappy", "upset", "down", "gloomy", "miserable", "lonely", "depressed", "crying", "stressed", "bummed"],
    "happy": ["happy", "excited", "glad", "cheerful", "thrilled", "joyful", "proud", "awesome", "pumped", "delighted"],
    "computer": ["computer", "code", "coding", "python", "laptop", "program", "robot", "keyboard", "software", "internet", "website", "tablet"],
    "food": ["food", "pizza", "hungry", "dinner", "lunch", "snack", "cooking", "breakfast", "burger", "pasta", "dessert", "cookies"],
    "friends": ["friends", "friend", "buddy", "classmates", "friendship", "bff", "pals", "day one", "squad"],
    "college": ["college", "university", "campus", "dorm", "tuition", "applications"],
    "music": ["music", "song", "songs", "guitar", "piano", "band", "concert", "singing"],
    "work": ["work", "job", "boss", "shift", "paycheck", "coworker", "internship"],
    "movies": ["movies", "movie", "film", "netflix", "cinema", "theater"],
    "pets": ["pets", "pet", "dog", "dogs", "cat", "cats", "puppy", "kitten"],
}
