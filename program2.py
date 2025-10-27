sentence=input("Enter a sentence:")
result=[]
for word in sentence.split():
    mid=len(word)//2
    first_half=word[:mid][::-1]
    second_half=word[mid:][::-1]
    result.append(first_half + second_half)

print(result)