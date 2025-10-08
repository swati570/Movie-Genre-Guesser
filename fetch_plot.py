import requests
import os
from dotenv import load_dotenv

load_dotenv()
OMDB_API_KEY = os.getenv("OMDB_API_KEY")

def get_plot(movie_name: str) -> str:
    url = f"http://www.omdbapi.com/?t={movie_name.strip()}&apikey={OMDB_API_KEY}"
    response = requests.get(url)
    data = response.json()

    if data.get("Response") == "True":
        plot = data.get("Plot")
        if plot and plot != "N/A":
            return plot
        else:
            return "Plot is missing or not available for this movie."
    else:
        error_message = data.get("Error", "Unknown error occurred.")
        return f"Movie not found: {error_message}"

