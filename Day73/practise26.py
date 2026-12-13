def is_anagram(s1,s2):
    s1=s1.replace(" "," ").lower()
    s2=s2.replace(" "," ").lower()
    return sorted(s1) == sorted(s2)

print(is_anagram("listen","silent"))
print(is_anagram("Placement","MentPlace"))
print(is_anagram("hello","OLLEH"))


text="python is easy and python is powerful"
words=text.split()

from collections import Counter
count=Counter(words)
print(count)

freq={}
for w in words:
    freq[w]=freq.get(w,0)+1
print(freq)



s = "AIML Placement"
li = s.split()
print(li) # ['AIML', 'Placement']


li2 = ["Python", "for", "Placement"]
sentence = " ".join(li2)
print(sentence) # Python for Placement


chars = list("python")
print(chars) # ['p','y','t','h','o','n']


