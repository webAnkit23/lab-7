sentence=input("Enter a sentence:")
words=sentence.split()
result=[word[::-1] if i%2==0 else word for i,word in enumerate(words)]

print(result)