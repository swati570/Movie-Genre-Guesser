from sentence_transformers import SentenceTransformer, util

# Load a public embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Genre templates to compare against
GENRE_TEMPLATES = {
    "Action": "Explosions, fights, car chases, and physical conflict dominate the story.",
    "Romance": "The story centers around love, relationships, and emotional connection.",
    "Comedy": "Humorous situations, jokes, and light-hearted storytelling are key.",
    "Horror": "Dark, scary, and suspenseful themes with supernatural or psychological fear.",
    "Sci-Fi": "Futuristic technology, space, time travel, or scientific imagination.",
    "Drama": "Emotional storytelling focused on character development and real-life struggles.",
    "Fantasy": "Magical worlds, mythical creatures, and supernatural powers."
}

def predict_genre(plot: str) -> str:
    plot_embedding = model.encode(plot, convert_to_tensor=True)
    best_genre = None
    best_score = -1

    for genre, template in GENRE_TEMPLATES.items():
        template_embedding = model.encode(template, convert_to_tensor=True)
        score = util.pytorch_cos_sim(plot_embedding, template_embedding)[0][0].item()
        if score > best_score:
            best_score = score
            best_genre = genre

    return best_genre # type: ignore

