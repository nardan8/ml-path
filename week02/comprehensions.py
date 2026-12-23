#Squares of the even numbers from 1 to 20
#num_squares = []
#for i in range(0, 20, 2):
#    num_squares.append(i ** 2)
#print(num_squares)

print([x ** 2 for x in range(0, 20, 2)])

#From a list of words, only words longer than 3 letters, in upper case
words = ["hello", "in", "way", "task", "if", "off", "dream"]
#res = []
#for word in words:
#    if len(word) < 3:
#        continue
#    res.append(word.upper())
#print(res)

print([word.upper() for word in words if len(word) >= 3])

#A dict {word: length}
words = ["hello", "in", "way", "task", "if", "off", "dream"]
#words_dict = {}
#for word in words:
#    words_dict[word] = len(word)
#print(words_dict)

print({word: len(word) for word in words})