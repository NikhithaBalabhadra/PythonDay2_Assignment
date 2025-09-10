n=input()
def removePunc(n):
    punc="!@#$%^&*()+_-="
    new=" "
    for x in n:
        if x in punc:
            x.pop(punc)
    return x
def vowels(n):
    vowel_count=0
    for x in n:
        if x in "aeiouAEIOU":
            vowel_count=vowel_count+1
        return vowel_count
            