let diedtimes = 0;
var replacestr = "";
var achievedstr = "";

let diedintervals = {
  5:"︻╦╤─ just starting off...",
  25:"︻╦̵̵̿╤── A fire? Arson??",
  50:"Earthquake!",  
  69:"Y'know, that's a funny number",
  100:"A hundred :0",
  200:"A Massacre at its finest.",
  250:"Send help",
  300:"SOBS!!! SAVE OUR BLOODIED SOULS!!",
  400:"do you wish to let the blood flow freely?",
  500:"Headlines blare with your sins.",
  666:"lol",
  750:"What the??//",
  1000:"This is an autoclicker.",
  1500:"These sins are beyond comprehension.",
  2000:"You pass the Gates of Two Thousand..",
  5000:"...A sea of blood and pools of carnage. Is this truly the end?",
  7500:"Our paths cross again.",
  10000:"The blood seeps into your being.",
  20000:"Do you feel it? Do you feel the agony?",
  50000:"This is our final parting.",
  60000:"Wishing for redemption is futile.",
  69420:"Goodbye.",
  70000:"How..commendable.",
  80000:"...",
  90000:"Why are we still here?",
  100000:"We finally depart."
  
};

let achievements = [];

function play() {
  var audio = document.getElementById("audio");
  audio.play();
  diedtimes += 1;
  console.log(diedtimes)
  var replacestr = diedtimes.toString()+" deaths "
  document.getElementById("d").innerHTML = replacestr;

  checkd();
};

function checkd() {
  if (parseInt(diedtimes) in diedintervals) {

    /*animation*/
    /*change opacity to 0*/

    notif = diedintervals[diedtimes];
    
    document.getElementById("achieve").style.opacity = 1.0;
    document.getElementById("achieve").innerHTML = '<div id="achieve">'+notif+'</div>';
    
    achievements.push(notif);
    achievedstr += notif+"✓ \n";


    document.getElementById("achievements").innerHTML = achievedstr;
    console.log(achievements);
    console.log(achievedstr);
  }
};