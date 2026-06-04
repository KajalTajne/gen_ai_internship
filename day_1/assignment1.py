"""Q1: 
Write a Python program that:

Accepts a paragraph from the user.
Converts text to lowercase.
Removes punctuation.
Counts:
Total characters
Total words
Total vowels
Displays the frequency of each word."""

str=input("Enter a paragraph")
#lowercase conversion
print("lower case paragraph:",str.lower())

#Removes punctuation.



#count the words 
words=str.split()
print("Number of words in the above string is :",len(words))

#count the characters 
print("character counts with spaces:",len(str))
without_space=str.replace(" ","")
print("Character counts without spaces:",len(without_space))

#count the frequency of each word 
frequency={}
splitted_str=str.split()
for i in splitted_str:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print("Frqunecy of each word is:")
for i,count in frequency.items():print(i,":",count)

#count the vowels 
count=0
vowels="aeiou"
for ch in str.lower():
    if ch in vowels:
        count+=1

print("The number of vowels in the string is:",count)



#remove punctions 

def remove_punctuation(txt):
    result=""
    punct='''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''
    for ch in txt:
        if ch not in punct:
            result+=ch
    return result
print("Text without punctions:",remove_punctuation(str))


