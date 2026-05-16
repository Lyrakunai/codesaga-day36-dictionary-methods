# Day 36 - Dictionary Methods Practice


# get() Method
student = {
    "name": "Riya",
    "age": 20
}
print(student.get("name"))
print(student.get("marks"))
print(student.get("marks", "No Marks"))


# update() Method
game = {
    "name": "BGMI",
    "level": 5
}
game.update({
    "level": 10,
    "coins": 500
})
print(game)


# pop() Method
user = {
    "username": "naina",
    "followers": 1200,
    "email": "abc@gmail.com"
}
user.pop("email")
print(user)


# Safe pop()
movie = {
    "name": "Interstellar"
}
print(movie.pop("rating", "No Rating"))


# popitem()
data = {
    "a": 10,
    "b": 20,
    "c": 30
}

print(data.popitem())
print(data)