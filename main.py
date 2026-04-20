import numpy as np
from scipy import spatial

class MovieRecommender:
    def __init__(self):
        self.users = {}
        self.movies = {}

    def add_user(self, user_id, name):
        self.users[user_id] = {'name': name, 'ratings': {}}

    def add_movie(self, movie_id, name):
        self.movies[movie_id] = {'name': name, 'ratings': {}}

    def add_rating(self, user_id, movie_id, rating):
        if user_id in self.users and movie_id in self.movies:
            self.users[user_id]['ratings'][movie_id] = rating
            self.movies[movie_id]['ratings'][user_id] = rating

    def get_similar_users(self, user_id):
        user_ratings = self.users[user_id]['ratings']
        similar_users = {}
        for other_user_id in self.users:
            if other_user_id != user_id:
                other_user_ratings = self.users[other_user_id]['ratings']
                similarity = 1 - spatial.distance.cosine(user_ratings, other_user_ratings)
                similar_users[other_user_id] = similarity
        return similar_users

    def get_recommendations(self, user_id):
        similar_users = self.get_similar_users(user_id)
        recommended_movies = {}
        for other_user_id, similarity in similar_users.items():
            if similarity > 0:
                other_user_ratings = self.users[other_user_id]['ratings']
                for movie_id, rating in other_user_ratings.items():
                    if movie_id not in self.users[user_id]['ratings']:
                        if movie_id not in recommended_movies:
                            recommended_movies[movie_id] = 0
                        recommended_movies[movie_id] += rating * similarity
        return recommended_movies

    def get_top_recommendations(self, user_id, num_recommendations):
        recommendations = self.get_recommendations(user_id)
        sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        return sorted_recommendations[:num_recommendations]

# Misol:
recommender = MovieRecommender()
recommender.add_user('1', 'John')
recommender.add_movie('1', 'Movie1')
recommender.add_movie('2', 'Movie2')
recommender.add_movie('3', 'Movie3')
recommender.add_rating('1', '1', 5)
recommender.add_rating('1', '2', 4)
recommender.add_rating('2', '1', 3)
recommender.add_rating('2', '3', 5)
recommender.add_rating('3', '2', 4)
recommender.add_rating('3', '3', 3)

print(recommender.get_top_recommendations('1', 2))
```

Bu kodda biz `MovieRecommender` klassini yaratib, unda foydalanuvchilar va filmlar ro'yxatlari yaratiladi. Foydalanuvchilar va filmlar uchun baholash qilish funksiyalari mavjud. Foydalanuvchiga o'xshash filmlarni tavsiya qilish uchun biz foydalanuvchilar orasidagi o'xshashlik darajasini hisoblaymiz va so'ng, foydalanuvchiga o'xshash filmlarni tavsiya qilamiz.
