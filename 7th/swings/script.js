gameRunning = true;
var fps = 60;
var now;
var then = Date.now();
var interval = 1000/fps;
var delta;
var score = 0;
var counter = 0;
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const gameCanvas = new GameCanvas(canvas)
///////////////////define variables/////////////////////
var square = new Rect(canvas, 100, 0, 50, 50, "purple");
square.fill = false;
square.border = true;
square.borderColor = "green";
square.lineWidth = 10;

var square2 = new Rect(canvas, 200, 0, 50, 50, "red");
square2.fill = false;
square2.border = true;
square2.borderColor = "red";
square2.lineWidth = 10; //this is broken but like

var square3 = new Rect(canvas, 300, 0, 50, 50, "red");
square3.fill = false;
square3.borderColor = "blue";
square3.border = true;
square3.lineWidth = 10;

var line = new Line(canvas);
var line2 = new Line(canvas);

var line3 = new Line(canvas);
var line4 = new Line(canvas);

var line5 = new Line(canvas);
var line6 = new Line(canvas);

//////////////////game!////////////////////////////////

function startGame() {
  //clear(ctx);
  
  requestAnimationFrame(startGame);
  now = Date.now();
  delta = now - then;

  if (delta > interval) {
    then = now - (delta % interval);

    counter += 0.05;
    square.y = 200 + Math.sin(counter) * 100;

    line.x1 = 110;
    line.y1 = 0;
    line.x2 = 110;
    line.y2 = 200 + Math.sin(counter) * 100;

    line2.x1 = 137;
    line2.y1 = 0;
    line2.x2 = 137;
    line2.y2 = 200 + Math.sin(counter) * 100;

    /// square 2 ///

    square2.y = 200 + Math.sin(counter - 0.5) * 100;

    line3.x1 = 210;
    line3.y1 = 0;
    line3.x2 = 210;
    line3.y2 = 200 + Math.sin(counter - 0.5) * 100;;

    line4.x1 = 237;
    line4.y1 = 0;
    line4.x2 = 237;
    line4.y2 = 200 + Math.sin(counter - 0.5) * 100;;

    /// square 3 ///

    square3.y = 200 + Math.sin(counter - 1) * 100;

    line5.x1 = 310;
    line5.y1 = 0;
    line5.x2 = 310;
    line5.y2 = 200 + Math.sin(counter - 1) * 100;

    line6.x1 = 337;
    line6.y1 = 0;
    line6.x2 = 337;
    line6.y2 = 200 + Math.sin(counter - 1) * 100;
    
    gameCanvas.clear(ctx);
    gameCanvas.updateFrame(ctx);
  }
}


startGame()