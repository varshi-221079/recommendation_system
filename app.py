import streamlit as st 
import pandas as pd
import pickle
import requests
movies_dict=pickle.load(open('movie_dict.pkl','rb'))
similarity=pickle.load(open('similarity.pkl','rb'))
movies=pd.DataFrame(movies_dict)

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)

    try:
        data = requests.get(url, timeout=5)
        data.raise_for_status()

        data = data.json()
        print(data)

        poster_path = data.get('poster_path')

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

        return None

    except requests.exceptions.RequestException:
        return None

def recommend(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distances=sorted(list(enumerate(similarity[movie_index])),reverse=True,key=lambda x:x[1])
    recommended_movies=[]
    recommended_movies_posters=[]
    for i in distances[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movies.iloc[i[0]].movie_id))
    return recommended_movies,recommended_movies_posters
st.title("Recommendation System")
selected_movie_name=st.selectbox("Search for a movie:",movies['title'].values)
if st.button("Recommend"):
    recommended_movies, recommended_movies_posters = recommend(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movies[0])
        st.image(recommended_movies_posters[0])
    with col2:
        st.text(recommended_movies[1])
        st.image(recommended_movies_posters[1])

    with col3:
        st.text(recommended_movies[2])
        st.image(recommended_movies_posters[2])
    with col4:
        st.text(recommended_movies[3])
        st.image(recommended_movies_posters[3])
    with col5:
        st.text(recommended_movies[4])
        st.image(recommended_movies_posters[4])
    '''for i in range(len(recommended_movies)):
        st.write(recommended_movies[i])
        if recommended_movies_posters[i] is not None:
            st.image(recommended_movies_posters[i])
        else:
            st.write("Poster not available")'''
        
