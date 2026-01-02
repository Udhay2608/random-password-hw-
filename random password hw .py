import random

letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
all_chars = letters + numbers

password = ''.join(random.sample(all_chars, 8))
print("Password:", password)
