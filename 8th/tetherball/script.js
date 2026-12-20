/*regardless of whether canvas is there or not*/
const canvas = document.getElementById("canvas");
gameRunning = true;
var things = [];

canvas.width = window.innerWidth; //
canvas.height = window.innerHeight;

////////////////check browser support//////////////

function checkBrowser() {
  if (canvas.getContext) {
    startGame()
  } else {
    console.log("no canvas sadge")
  }
}
////////////////game functions//////////////

function Rect(ctx, xpos, ypos, width, height, color = "rgb(200, 0, 0)") {
  this.xpos = xpos;
  this.ypos = ypos;
  this.width = width;
  this.height = height;
  this.color = color;
  
  this.topEdge = ypos;
  this.bottomEdge = ypos + height;
  this.leftEdge = xpos;
  this.rightEdge = xpos + width;
  
  this.id = things.length; //since id start from 0
  things.push(this);
  //why is 'things' needed? well every frame everything has to be redrawn
  this.die = function() {
    things.splice(this.id,1);
    ctx.clearRect(xpos, ypos, width, height)
  }
}

function drawIt(ctx, xpos, ypos, width, height, color) {
  ctx.fillStyle = color;
  ctx.fillRect(xpos, ypos, width, height);
}

function clear(ctx) {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
}

function isKeyDown() {
  this.ArrowUp = false; //filler
}
///frick this/////////////////////addeventlistenerthing///////////

document.addEventListener("keydown", function(event) {
  isKeyDown[event.key] = true;
  console.log('deteced key down', event.key)
});

document.addEventListener("keyup", function(event) {
  isKeyDown[event.key] = false;
  console.log("detectedf key up", event.key)
});

////////////////game logic//////////////

var fps = 30;
var now;
var then = Date.now();
var interval = 1000/fps;
var delta;
var score = 0;
var frames = 0;
const ctx = canvas.getContext("2d");

var square = new Rect(ctx, 0, 0, 50, 50);
var squarespeed = 5; // not needed anyways

var ball = new Rect(ctx, 100, 100, 50, 50, "rgb(200,200,200)");

var dot = new Rect(ctx, 300, 300, 30, 30, "rgb(69,69,69)")

document.onmousemove = whatareyourcoords;

clientx = 0;
clienty = 0;

var game = {
  airResistance: 0.98,
  swing: 40,
  xSpeed: 0,
  ySpeed: 0,
}

function whatareyourcoords(e) {
  clientx = e.clientX;
  clienty = e.clientY;
}

function drawLine(ctx, x1, y1, x2, y2, color='black', width=2) {
  ctx.strokeStyle = color;
  ctx.lineWidth = width;

  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}

function collision(a, b) {
  if (a.bottomEdge < b.topEdge) {
    return false;
  } else if (a.topEdge > b.bottomEdge) {
    return false;
  } else if (a.leftEdge > b.rightEdge) {
    return false;
  } else if (a.rightEdge < b.leftEdge) {
    return false;
  }
  return true;
}

function startGame() {
  //clear(ctx);
  
  requestAnimationFrame(startGame);
  now = Date.now();
  delta = now - then;

  if (delta > interval) {
    then = now - (delta % interval);

    clear(ctx)
    //while game runnin g, redraw everything in things.
    for (const thing of things) {

      xpos = thing.xpos;
      ypos = thing.ypos;
      width = thing.width;
      height = thing.height; 
      color = thing.color;

      thing.topEdge = ypos;
      thing.bottomEdge = ypos + height;
      thing.leftEdge = xpos;
      thing.rightEdge = xpos + width;

      drawIt(ctx, xpos, ypos, width, height, color);
      console.log("drew it")
    }  

    ctx.font = "30px sans-serif";
    ctx.fillText("Score: "+score, 50, 50);
    
    square.xpos = clientx - square.width / 2;
    square.ypos = clienty - square.height / 2;

    drawLine(
      ctx,
      square.xpos + square.width / 2,
      square.ypos + square.height / 2,
      ball.xpos + ball.width / 2, 
      ball.ypos + ball.height / 2,
    )
    
    game.xSpeed += (square.xpos - ball.xpos) / game.swing;
    game.ySpeed += (square.ypos - ball.ypos) / game.swing;

    game.xSpeed *= game.airResistance;
    game.ySpeed *= game.airResistance;

    ball.xpos += game.xSpeed;
    ball.ypos += game.ySpeed;

    if (collision(ball, dot)) {
      score += 1;
      dot.xpos = Math.floor(Math.random() * (canvas.width - dot.width));
      dot.ypos = Math.floor(Math.random() * (canvas.height - dot.height));
    }
  }
}


startGame()