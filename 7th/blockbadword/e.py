from better_profanity import profanity as p
from replit import db

annoylist = ["ur not pog", "ratio", "no u", "no one cares", "*you're", "maidenless", "asshat","stop trying already", "Not funny I didn't laugh. Your joke is so bad I would have preferred the joke went over my head and you gave up re-telling me the joke. To be honest this is a horrid attempt at trying to get a laugh out of me. Not a chuckle, not a hehe, not even a subtle burst of air out of my esophagus. Science says before you laugh your brain preps your face muscles but I didn't even feel the slightest twitch. 0/10 this joke is so bad I cannot believe anyone legally allowed you to be creative at all. The amount of brain power you must have put into that joke has the potential to power every house on Earth. Get a personality and learn how to make jokes, read a book. I'm not saying this to be funny I genuinely mean it on how this is just bottom barrel embarrassment at comedy. You've single handedly killed humor and every comedic act on the planet. I'm so disappointed that society has failed as a whole in being able to teach you how to be funny", "sus", "L", "radio", "don't care", "didn't ask", "who asked", "cope", "bozo", "https://tenor.com/view/rick-roll-gif-23595798", "Did u know? Ur mom is sus", "did anyone ever ask", "(:"]

if "whitelisted_words" not in db.keys():
    db["whitelisted_words"] = ['damn', 'ur mom', 'piss', 'lmao', 'stupid','crap','bastard','wtf','fuck', 'fucking','dang', 'frick', 'good', 'god', 'gay']

print(db["whitelisted_words"])

p.load_censor_words(whitelist_words = list(db["whitelisted_words"]))
print("Loaded whitelist")

def checkdupfilter(listofwords):
    emptylist = []
    for word in listofwords:
        newlist1 = [char for char in word]
        newlist2 = []
        for item in newlist1:
            if item not in newlist2:
                newlist2.append(item)
        newword = ""
        possiblecensoredword = "" 
        for letter in newlist2:
            newword += letter
            
        if '[c]' in p.censor(newword, '[c]'):
            for letter in [char for char in newword]:
                possiblecensoredword += "*"
            emptylist.append(possiblecensoredword)
        else:
            emptylist.append(word)


    #print(emptylist)

    return emptylist

                
                
        
        
    