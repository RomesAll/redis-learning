import redis

conn = redis.Redis(host='127.0.0.1', port=6380, db=0, username='user_1', password='qwerty123')

#https://datmt.com/backend/redis-command-cheatsheet/