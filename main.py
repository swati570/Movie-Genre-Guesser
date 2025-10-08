import streamlit as st
from fetch_plot import get_plot
from classify_genre import predict_genre

def set_background():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://wp.scoopwhoop.com/wp-content/uploads/2022/11/shree-420.jpg?w=1024");
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
            color: #ffffff;  /* White text for contrast */
        }
        /* Add a dark overlay */
        .stApp::before {
            content: "";
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);  /* 50% dark overlay */
            z-index: -1;
        }
        /* Style headers and labels */
        h1, h2, h3, .stTextInput label, .stSubheader {
            color: #ffffff !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


set_background()

st.set_page_config(page_title="Movie Genre Guesser", layout="centered")

st.title("Movie Genre Guesser")
movie_name = st.text_input("Enter a movie name:")

if movie_name:
    with st.spinner("Fetching plot..."):
        plot = get_plot(movie_name)
        st.subheader(" Plot Summary")
        st.write(plot)

        # Only predict genre if plot is valid
        if plot.startswith("Movie not found") or plot.startswith("Plot is missing"):
            st.warning("Cannot predict genre without a valid plot.")
        else:
            genre = predict_genre(plot)
            st.subheader(" Predicted Genre")
            st.success(genre)


