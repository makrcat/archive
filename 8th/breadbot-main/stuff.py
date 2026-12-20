#https://gist.github.com/thomasbnt/b6f455e2c7d743b796917fa3c205f812 
#embed colors

    #https://gist.github.com/JBlond/2fea43a3049b38287e5e9cefc87b2124
    #https://stackoverflow.com/questions/43539956/how-to-stop-the-effect-of-ansi-text-color-code-or-set-text-color-back-to-default

deathkitchen_safe = {"🥬":"safe", "🛁":"safe", "🍍":"safe", "🍞":"safe", "🍅":"safe", "🍤":"safe", "🥦":"safe", "🥒":"safe", "🥬":"safe", "✈️":"safe", "🚽":"safe", "🧯":"safe"}

deathkitchen_unsafe = {"🌋":"unsafe", "🪐":"unsafe", "🚲":"unsafe", "🧺":"unsafe", "🐦":"unsafe", "🐔":"unsafe", "🦶":"unsafe", "✋":"unsafe", "🍆":"unsafe"}

petbirb_data = {
  "the birb says SCREEEEEEeE.\nYour ears died from the sound.":[-5, "brebbirb-hiss.png"],
  "the birb says naur":[0, "brebbirb-bye.png"], ###
  "the birb is now wanting more":[5, "brebbirb-climb.png"],
  "the birb is now happi*":[20, "brebbirb-uwu.png"],
  "the birb is now angri":[-5, "brebbirb-hiss.png"],
  "\*the birb sees ur hand as foomd and chomps\*": [-10, "brebbirb-bite.png"],
  "\*the birb violently attacks you\*": [-20, "brebbirb-hiss.png"],
  "\*the birb requires millet\*":[-1, "brebbirb-climb.png"],
  "the birb wants scritch":[1, "brebbirb-scritch.png"], ###
  "\*the birb ignores you and flies off\*":[0, "brebbirb-bye.png"], ###
  "the birb is now satistfied":[15, "brebbirb-uwu.png"], ###
  "\*the birb is annoyed and bites you\*" :[-1, "brebbirb-bite.png"], ###
  "\*the birb agrees to be ur bestie\*" :[50, "brebbirb-uwu.png"], ###
  "The birb is proud of ur efforts.":[25, "brebbirb-uwu.png"],
  "The birb was very energized, and decided to go up a wall" :[5, "brebbirb-climb.png"] ###
}

bakery_data = {
  "1️⃣": [5, "Bag of 5 Croissants"], #{bread bucks(extra days), name}
  "2️⃣": [10, "Pita Bread"],
  "3️⃣": [15, "Baguette Loaf"],
  "4️⃣": [20, "Sourdough Bread"],
  "5️⃣": [25, "Bread Crumb Crunch"],
  "6️⃣": [30, "White Bread Loaf"],
}

bakery_data_raw = {
  "Bag of 5 Croissants":5,
  "Pita Bread":10,
  "Baguette Loaf":15,
  "Sourdough Bread":20,
  "Bread Crumb Crunch":25,
  "White Bread Loaf":30,
}

#don't need to have seperate images for each btw cuz some responses are similar :)

jobs_data = {
  "vet":["🦜", "care for pets at `#♧-pet-daycare` :)", 10],
  "librarian":["📚", "help write parodies for `#♧-public-library`", 10],
  "baker":["🥖", "bake some nice pastries at `#◈-whole-grain-produce`", 10],
  "device dealer":["💻", "sell devices at `#◈-bread-brand-devices`", 10],
  "movie producer": ["🎬", "animate movies for `#◈-cinnamon-cinema`", 10],
  "clothes designer": ["👗", "design clothes for `#◈-designer-store`", 10],
  "zookeeper": ["🐘", "care for various species at `#❀-breadland-petting-zoo`", 10],
  "amusement attendant": ["🎢", "operate rides at `#❀-breadland-amusement-park`", 10],
  "lifeguard": ["🏖", "supervise the beach at `#❀-bread-crumb-beach`", 10],
  
}

ANSI_escape_codes = ["\033[0;31m", "\033[0;33m", "\033[0;32m", "\033[0;34m", "\033[0;36m", "\033[0;35m"]

#["job name":["emoji", "description", startingsalarybreadbuck]]

petshop_data = [
  {
    "type":"Breb doggo",
    "image":"https://i.ibb.co/dGqhjtM/c.png",
    "description":'''Adopt a brebdoggo.
    
    Brebdoggos are named for their unique fur pattern, which looks like bread. This pattern is the result of their diet (consisting mainly of bread crumb crunch with other added foods for nutrition). Brebdoggos have been in the breb empire for a very long time. It also will eat human food when given the chance. 
    
    Brebdoggos may bark at owner if the owner has not built up enough `trust`. Usually, this does not happen, as `trust` values are very high when an owner adopts a brebdoggo. If `trust` value is too low, the brebdoggo will whine, then it will leave. The brebdoggo may steal a bit of bread before leaving if it is particularly disappointed.''',
    
    "cost":2000, #breadbucks
    "xp_requirement":300, #xp
    "abilities": "TBD",
  },
  
  {
    "type":"Breb cat",
    "image":"https://i.ibb.co/1XcCtFD/b.png",
    "description":'''Adopt a floofy brebcat.
    
    Brebcats are named for their unique fur pattern, which looks like bread. This pattern is the result of their diet (consisting mainly of bread crumb crunch with other added foods for nutrition). It also will eat human food when given the chance. Just don't feed it too much fish, or it will quickly become f a t
    
    Brebcats may scratch owner if the owner has not built up enough `trust`. `trust` will also decrease if the owner forgets to play with brebcat. After `trust` value is too low, the brebcat will run away. There is a small chance of the brebcat clawing the owner's face before leaving, which will decrease owner `xp` and `level`. ''',

    "cost":2000, #breadbucks
    "xp_requirement":300, #xp
    "abilities": "Can curl up into cinnamon bun. Can also stretch into baguette.",
  },
  
  {
    "type":"Breb birb",
    "image":"https://i.ibb.co/gzVt0Q4/a.png",
    "description":'''Adopt a brebbirb.
    
    Brebbirbs are named for their unique feather pattern, which looks like bread. These birds have evolved in the bread empire to digest bread very well, and as a result, this makes up a large portion of the starch in their diet. The brebbirb also can eat bread crumb crunch.
    
    Brebbirbs may peck at owner if the owner has not built up enough `trust`. `trust` will also decrease if the owner forgets to play with brebbirb. After `trust` value is too low, the brebbirb will fly away. There is a small chance of the brebbirb stealing a random set of foods out of the owner's food inventory. Brebbirbs are quite sneaky.''',

    "cost":1500, #breadbucks
    "xp_requirement":300, #xp
    "abilities": "TBD",
  }
]

pet_images = {
  "Breb cat":{
    "idle":"https://i.ibb.co/1XcCtFD/b.png",
  },

  "Breb doggo":{
    "idle":"https://i.ibb.co/dGqhjtM/c.png",
  },

  "Breb birb":{
    "idle":"https://i.ibb.co/gzVt0Q4/a.png",
  }
  
}


#pet stuff :D
'''
feedpet_data = {
  "your pet is already full and satisfied.": 0, 5, 5, 0,
  "your pet loved the meal.": 10, 10, 10, -1,
  "your pet enjoyed the meal.": 10, 7, 9, -1,
  "\*your pet is now satisfied\*": 10, 6, 9, -1,
  "\*your pet is now full\*": 10, 8, 5, -1,
  "your pet is still slightly hungry.": 8, , 3, -1,
  "your pet wants more food.": 5, 0, 1, -1,
  "your pet is still starving.": 2, -3, 0, -1,
  "your pet is overstuffed.": 0, -5, 0, 0
} 

#["pet reaction": ["pet hunger", "pet happiness", "pet affection", "bread crumb crunch"]]
#your pet = name of pet
#amound of bread crumb crunch taken away depends on amount of days without eating: the more days of starvation the more bread crumb crunch is removed
#the more days of starvation, the chance of a good reaction should drop as well


playwithpet_data = {
  "your pet LOVED the trip.": -1, 10, 10,
  "your pet enjoyed the trip.": -2, 9, 9,
  "\*your pet is now satisfied\*": -4, 8, 8,
  "your pet is sad because you left too soon.": -5, 5, 6,
  "your pet eventually got bored.": -6, 3, 6,
  "your pet is exhausted.": -8, 8, 5,
  "your pet hated the experience": -7, -1, 0
} 

#this shows when you go to a toursit attraction, is not an option to 'play with pet'
#["pet reaction": ["pet hunger", "pet happiness", "pet affection"]]
#your pet = name of pet?


petpet_data = {
  "\*your pet is now happi and tries to pat you back\*": 0, 5, 10, 10,
  "\*your pet is excited to see you\*": 0, 4, 9, 7,
  "\*your pet wants more\*": -1, 3, 6, 5,
  "\*your pet ignores you\*": -2, 0, 0, 0,
  "\*your pet bites you\*": -2, -5, -5, -5,
}

#["pet reaction": ["pet hunger", "pet happiness", "pet affection", "xpearned"]]
'''