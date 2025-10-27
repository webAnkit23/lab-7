sentence=input("Enter a sentence:")
words=sentence.split()
result=[word for i,word in enumerate(words) if i%2==0]

print(result)