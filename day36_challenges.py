# Day 36 - Dictionary Methods Challenges


# Challenge 1
player = {
    "name": "Shadow",
    "coins": 150,
    "health": 80
}
print(player.get("gems", "No Gems"))
player.update({
    "level": 5,
    "weapon": "Sword",
    "health": 100
})
player.pop("coins")
print(player)


# Challenge 2
student = {
    "name": "Riya",
    "class": 10,
    "marks": 92
}
print(student.get("city", "No City"))
student.update({
    "class": 11,
    "section": "A"
})
student.pop("marks")
print(student)


# Challenge 3
account = {
    "username": "naina",
    "email": "abc@gmail.com",
    "followers": 1200
}
print(account.pop("password", "No Password"))
account.update({
    "verified": True,
    "bio": "Python Learner",
    "followers": 1500
})
account.pop("email")
print(account.get("phone", "No Phone"))
print(account)