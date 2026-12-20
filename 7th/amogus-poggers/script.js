const story1 = "EP1 the beginning - The game has started… You’re the imposter. You quietly follow Cyan as they enter Weapons. As they dutifully do their tasks, destroying asteroids and fixing the wires, you map out your plan. You sweat slightly as you step behind them, weiding a shining weapon. You slit their throat and watch as their corpse slides down to the ground, a pool of blood seeping into the carpet. They're dead. You dash into the vent and crawl into Navigation. It’s absolutely empty. Coast is clear. You run over to Electrical and camp in the corner as the lights shut down. You sprint to the Lower Engine and blow Pink’s brains out with a pistol. Easy kill. Venting and dragging yourself over to the Reactor, you’re exhausted. The stress has practically drained the life out of your body. There are still so many to kill, though. You forge on, killing off Blue, Yellow, and Purple. After neatly tearing Brown’s body in half, you hide in the vent. But… It’s too late. They all saw you vent. You were careless and now you have no chance of sweet-talking your way out of this.They vote you off the ship.    Red was the impostor. [story credits to sophia]"

story2 = "EP2 Medbay parties - The game has started… Again, you are the imposter. You look in your pockets, discovering a knife in a leather case. You hang around the crewmates, waiting for one to break loose from the herd. You create some distractions, some tasks near the reactors. Green takes the bait. Silently stalking Green, you end up entering MedBay. You vent into Security and watch the cameras for a bit. There’s no one in Reactor, no one in Upper Engine, but…What on earth are they doing? A party in MedBay? Do these fools seriously disregard the dangers of space that much? It’s impossible to kill off any of them, since they’re all clustered together in one room. So, sabotage it is. You quickly shut off the lights. They’re still not leaving. You light a fire, and watch as the oxygen tanks burst and ignite, engulfing a quarter of the ship in flames. Now they panic. Running around in a frenzy, clueless. Incompetent fools, they are. The fire eats away at the ship and the shell crumples under the pressure. Another successful job well done. [story credits to sophia]"

story3 = "EP3 Pt 1 Lights - You're a crewmate. The game had gone off to a great start, with your fellow teammates finishing 80% of the tasks in the first quarter of the game. But as you sneaked into security, someone flipped off the lights. It was pitch black. And now, you stand in a locked room in the darkness, the screaming and bloodshed making up for the lack of light. You run forward, only to feel a sting on your arm. You feel blood dripping. You run blindly towards the wall, accidentally stepping on a body. It moves slightly, and you wince. You finally grasp something solid. A door handle!! You try turning the door handle, and to your surprise, it turns. A dim ray of light shines into the room. But as a familiar feeling of apprehension nears you, you hear a hiss. 'That's right,' Blue says. They hold up a knife, just as you find a mini flashlight in your pocket. You see the gleam of the metal in the air for a split second. 'Open that door, and you'll die.', Blue says. His aqua colored tentacles are already coming out of his head. The room is still chaotic, even though to you, nothing exists but Blue, and yourself. 'Keep the door closed, come over here, and I'll spare you.. until the last.'"

story4 = "EP3 Pt 2 Lights - You two stand there, in an unspoken staring contest, for what seems to be forever. You question yourself. You're going to die anyways, now that Blue knows you. You can either die for your crewmates, or die later. Are you going to sacrifice yourself? Or side with the enemy? You don't want to do either...       Suddenly, you hear shouting, Green is barging towards the door. 'OUT OF MY WAYY,' they shout, crashing into the door with some sort of pole. The door crashes in on itself, and light floods into the small room. Your crewmate friends flood out of the room. Pink, gets to the emergency button and presses it. Blue is unanimously ejected. [Blue Was The Impostor.]"
story5 = ""
story6 = ""
story7 = ""
story8 = ""
story9 = ""
story10 = ""

var dict = {
  "1": story1,
  "2": story2,
  "3": story3,
  "4": story4,
  "5": story5,
  "6": story6,
  "7": story7,
  "8": story8,
  "9": story9,
  "10": story10,
};

function outputUpdate(st) {
  var e = dict[st];
	document.querySelector('#st').value = e;
}