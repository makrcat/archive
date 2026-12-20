const foods = [
  ["tomato soup",[5,5,5,4],],
  ["apples",[7,-16,3,2],],
  ["big caik",[20,20,-4,7],],
  ["boba",[25,10,16,3],],
  ["burger",[15,15,2,9],],
  ["chalice",[-23,0,4,10],],
  ["icecream",[15,-9,3,3],],
  ["meaty meal", [12,8,-7,3],],
  ["nuggets",[-9,8,3,3], ],
  ["ramen",[25,10,4,6], ],
  ["salad",[ 1,-5,30,1],],
  ["seeb", [40,10,-10,12],],
  ["smol caik",[10,15,-19,7],],
  ["soup",[10,-8,2,5],]
];

var featheramount = 100;
var happival = 160;
var chonkival = 160;
var hyval = 160;

var cdc = false;
var cdp = false;
var cdf = false;

setInterval(happisubtract, 1000);
setInterval(chonkisubtract, 1300);
setInterval(hygienesubtract, 1500);

setInterval(checkimageupdate, 1000);

/*----------------------------------*/

function happisubtract() {
  if (happival > 0) { happival -= 1; };
  mod = document.getElementById("happinessbar");
  mod.style.width = happival + "px";
};

function chonkisubtract() {
  if (chonkival > 0) { chonkival -= 1; };
  mod = document.getElementById("chonkibar");
  mod.style.width = chonkival + "px";
};

function hygienesubtract() {
  if (hyval > 0) { hyval -= 1; };
  mod = document.getElementById("hygienebar");
  mod.style.width = hyval + "px";
};

function notif(msg) {
  document.getElementById("achievespace").style.opacity = 1.0;
    document.getElementById("achievespace").innerHTML = '<div id="achieve">'+msg+'</div>';
};

/*----------------------------------*/

function clean() {

  if (hyval < 150 && cdc == false) {

    document.getElementById("animate").innerHTML = "<img src='actions/clean.png'>";
    document.body.style.cursor = '"soap.png"'

    setTimeout(() => { document.getElementById("animate").innerHTML = "<img src='actions/blank.png'";document.body.style.cursor = 'default'}, 3000);

    happival -= 5;
    hyval += 10;
    feathersummon()
    checkbars();

    cdc = true;
    setTimeout(() => { cdc = false; }, 3000);

  }

  else if (hyval >= 150) {
    notif("Your bird is already clean!");
  }

  else if (cdc == true) {
    notif("[Cooldown] You just took a bath!");
  };
};

function play() {

  if (happival < 150 && cdp == false) {

    document.getElementById("animate").innerHTML = "<img src='actions/petpet.gif'>";

    setTimeout(() => { document.getElementById("animate").innerHTML = "<img src='actions/blank.png'" }, 3000);


    happival += 10;
    chonkival -= 5;
    feathersummon2()
    checkbars();
    cdp = true;
    setTimeout(() => { cdp = false; }, 5000);
  }

  else if (hyval >= 150) {
    notif("Your bird is already very happy!");
  }

  else if (cdp == true) {
   notif("[Cooldown] You just played with your bird!");
  };
};

//up to this point it seems right
//i fixed it
function feed() {

  if (chonkival < 150 && cdf == false) {
    
    

    feathersummon();
    checkbars();

  } else if (chonkival >= 150) {
    notif("Your bird already has enough energy!");

  } else if (cdf == true) {
    notif("[Cooldown] Your bird already ate");
  };
};

// still right

/*----------------------------------*/

function checkimageupdate() {

  //console.log(happival, chonkival, hyval)

  /*----------------mood------------------*/
//i fixed itttttt ttt  lol i was trying to get more feathers thingy lol ok but still rn there's supposed to be lines connecting to all the dots hmm
//the nucleus connects to the dots or something
  //
  if (happival <= 160 && happival > 120) {

    if (!(document.getElementById("img").innerHTML == "<img src='birbstatusimg/hap5.gif' class='w'>")) {
      document.getElementById("img").innerHTML = "<img src='birbstatusimg/hap5.gif' class='w'>"; //if image is NOT hap5, then change it (to prevent browser from loading image over and over)
    };

  } else if (happival <= 120 && happival > 80) {

    if (!(document.getElementById("img").innerHTML == "<img src='birbstatusimg/hap4.gif' class='w'>")) {
      document.getElementById("img").innerHTML = "<img src='birbstatusimg/hap4.gif' class='w'>";
    };

  } else if (happival <= 80 && happival > 40) {

    if (!(document.getElementById("img").innerHTML == "<img src='birbstatusimg/hap3.gif' class='w'>")) {
      document.getElementById("img").innerHTML = "<img src='birbstatusimg/hap3.gif' class='w'>";
    };

  } else if (happival <= 40 && happival > 0) {

    if (!(document.getElementById("img").innerHTML == "<img src='birbstatusimg/hap2.gif' class='w'>")) {
      document.getElementById("img").innerHTML = "<img src='birbstatusimg/hap2.gif' class='w'>";
    };

  } else if (happival == 0) {

    if (!(document.getElementById("img").innerHTML == "<img src='birbstatusimg/hap1.gif' class='w'>")) {
      document.getElementById("img").innerHTML = "<img src='birbstatusimg/hap1.gif' class='w'>";

    };

  };

  /*-----------------hygiene-----------------*/

  mod = document.getElementById("dirt");

  if (hyval <= 160 && hyval > 120) {

    if (!(mod.innerHTML == "<img src='birbstatusimg/dirt5.png'>")) {
      mod.innerHTML = "<img src='birbstatusimg/dirt5.png'>";
    };

  } else if (hyval <= 120 && hyval > 80) {

    if (!(mod.innerHTML == "<img src='birbstatusimg/dirt4.png' class='w'>")) {
      mod.innerHTML = "<img src='birbstatusimg/dirt4.png' class='w'>";
    };

  } else if (hyval <= 80 && hyval > 40) {

    if (!(mod.innerHTML == "<img src='birbstatusimg/dirt3.png' class='w'>")) {
      mod.innerHTML = "<img src='birbstatusimg/dirt3.png' class='w'>";
    };

  } else if (hyval <= 40 && hyval > 0) {

    if (!(mod.innerHTML == "<img src='birbstatusimg/dirt2.png' class='w'>")) {
      mod.innerHTML = "<img src='birbstatusimg/dirt2.png' class='w'>";
    };

  } else if (hyval == 0) {

    if (!(mod.innerHTML == "<img src='birbstatusimg/dirt1.png' class='w'>")) {
      mod.innerHTML = "<img src='birbstatusimg/dirt1.png' class='w'>";

    };

  };

  /*----------------chonkiness------------------*/

  var elements = document.getElementsByClassName("w");

  Array.prototype.forEach.call(elements, function(e) {
    e.style.width = 270 + chonkival * 0.125 + "px";
    e.style.height = "300px";
  });

};


function checkbars() {
  if (happival > 160) {
    happival = 160;
  }

  if (chonkival > 160) {
    chonkival = 160
  }

  if (hyval > 160) {
    hyval = 160;
  };

  if (happival < 0) {
    happival = 0;
  }

  if (chonkival < 0) {
    chonkival = 0;
  }

  if (hyval < 0) {
    hyval = 0;
  };
};

//-----------------------------------//

/* --chat--





*/

newfeatherplus = 0; //? tracks amount of feathers and also creates a new id every time a feather is summoned
newfeather = 0;

let featherlist = [];
function feathersummon() {
  newfeather = document.createElement('feather');

  newfeather.onclick = function() {

    featheramount += 1;

    uniquefeather = this.id;
    document.getElementById(uniquefeather).remove();
    document.getElementById("achieve2space").style.opacity = 1.0;
    document.getElementById("achieve2space").innerHTML = '<div id="achieve2">You found a feather!</div>';
    document.getElementById("feathercount").innerHTML = "Feathers: " + featheramount;
    featherlist.slice(featherlist.indexOf(uniquefeather), 1);

  };

  newfeatherplus += 1;
  newfeather.id = "newfeather" + newfeatherplus;
  featherlist += newfeather.id + ",";
  featherlist = featherlist.split(',');
  newfeather.style.position = "absolute";

  featherplacementX = Math.floor(Math.random() * (90 - 10) + 10);
  featherplacementY = Math.floor(Math.random() * (90 - 10) + 10);

  newfeather.style.top = featherplacementY + "%";
  newfeather.style.left = featherplacementX + "%";
  newfeather.innerHTML = "feather"
  newfeather.style.fontFamily = "'Grape Nuts', cursive"
  document.body.appendChild(newfeather);

  setTimeout(feathersmite, 3000);

  function feathersmite() {
    featherid = featherlist[0];
    featherlist.shift();

    uniquefeathere = document.getElementById(featherid);
    uniquefeathere.remove();
  }

};
function feathersummon2() {
  newfeather = document.createElement('feather');
  newfeatherplus += 1;
  newfeather.id = "newfeather" + newfeatherplus;
  featherlist += newfeather.id + ",";
  featherlist = featherlist.split(',');
  newfeather.style.position = "absolute";
  console.log(newfeather.id)

  newfeather.onclick = function() {

    featheramount += 1;

    uniquefeather = this.id;
    document.getElementById(uniquefeather).remove();
    document.getElementById("achieve2space").style.opacity = 1.0;
    document.getElementById("achieve2space").innerHTML = '<div id="achieve2">You found a feather!</div>';
    document.getElementById("feathercount").innerHTML = "Feathers: " + featheramount;
    featherlist.slice(featherlist.indexOf(uniquefeather), 1);

  };

  
  featherplacementX = Math.floor(Math.random() * (90 - 10) + 10);
  featherplacementY = Math.floor(Math.random() * (90 - 10) + 10);

  newfeather.style.top = featherplacementY + "%";
  newfeather.style.left = featherplacementX + "%";
  newfeather.innerHTML = "feather"
  newfeather.style.fontFamily = "'Grape Nuts', cursive"
  document.body.appendChild(newfeather);

  setTimeout(feathersmite, 3000);

  function feathersmite() {
    featherid = featherlist[0];
    featherlist.shift();

    uniquefeathere = document.getElementById(featherid);
    uniquefeathere.remove();
    
  }

};


//ok iwk it looks a lot less impressive now lol ;-;


//document.addEventListener('mousemove', onMouseClick);


//trying to make it so that an element needs a certain about of feathers to show
var foodamount = [
  ["tomato soup",[0],],
  ["apples",[0],],
  ["big caik",[0],],
  ["boba",[0],],
  ["burger",[0],],
  ["chalice",[0],],
  ["icecream",[0],],
  ["meaty meal", [0],],
  ["nuggets",[0], ],
  ["ramen",[0], ],
  ["salad",[0],],
  ["seeb", [0],],
  ["smol caik",[0],],
  ["soup",[0],]
];
function buyfood(food){
  if(featheramount >= foods[food][1][3]){
    featheramount -= foods[food][1][3];
document.getElementById("feathercount").innerHTML = "Feathers: " + featheramount;
 foodamount[food][1] = parseFloat(foodamount[food][1])+1
    notif("Bought: " +foods[food][0])
    foodamount[food][0]
  console.log("foodbought" + foodamount[food][1])
    document.getElementById(foods[food][0]).innerHTML = foodamount[food][1]
  }
  else{
    
  notif("Insufficient feathers!")
    console.log("foodnotbought")}
}

function eatfood(food) {
  funcfoodamount = document.getElementById(foods[food][0]).innerHTML
  if (cdf == false && funcfoodamount>=1) {
    pickedfood = foods[food][0];
    notif("<img src='actions/birbsays.png' height='20px'> Yum, "+pickedfood+"!")

    happival += foods[food][1][0]
    chonkival += foods[food][1][1];
    hyval += foods[food][1][2];
    funcfoodamount = parseFloat(funcfoodamount)-1
    document.getElementById(foods[food][0]).innerHTML = funcfoodamount
    foodamount[food][1] = parseFloat( foodamount[food][1])-1
    cdf = true;
    setTimeout(() => { cdf = false; }, 300);

    if (happival > 160) {
      happival = 160;
    };

    if (chonkival > 160) {
      chonkival = 160;
    };

    if (hyval > 160) {
      hyval = 160;
    }
    if(pickedfood = 'tomate soup'){}
  } else if (cdf==true){
    notif("[Cooldown] Your bird just ate!")
  }
  else{
    notif("You can't eat food that doesn't exist!")
  }
};
isshowing = true
function help(){ //hidden doesn't work wait what the
  if (isshowing == false) {
    helppanel = document.getElementById('helppanel');
    helppanel2 = document.getElementById('helppanel2');
    helppanel.style.display = 'block'; //basically setting it so that it shows up IT WORKS: :D:D wow that was quick
    isshowing = true
    helppanel.classList.add('fadeanimation');
    helppanel.classList.remove('byeanimation')
    helppanel2.classList.add('fadeanimation');
    helppanel2.classList.remove('byeanimation');
    helppanel.style.zIndex = "9999"
    helppanel2.style.zIndex = "9999"
  } else {
    helppanel = document.getElementById('helppanel');
    helppanel2 = document.getElementById('helppanel2');
    helppanel.classList.add('byeanimation')
    helppanel2.classList.add('byeanimation')
    isshowing = false
    helppanel.classList.remove('fadeanimation')
    helppanel2.classList.remove('fadeanimation')
    zindexclear = setTimeout(zindexclear, 1000)
    function zindexclear (){helppanel.style.zIndex = "-9999"
    helppanel2.style.zIndex = "-9999"}
  }
}