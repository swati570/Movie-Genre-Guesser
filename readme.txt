# Movie Genre Guesser 

This app predicts the genre of any movie using its plot summary from OMDb and a Hugging Face classifier.

## Features
- Fetches plot using OMDb API
- Classifies genre using DistilBERT
- Streamlit UI

## Setup
1. Clone repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add `.env` with your OMDb API key
4. Run: `streamlit run main.py`

## Example
Input: `Inception`  
Output: `Sci-Fi`
