let mousedown = false

const onMouseRelease = () => {
  mousedown = false
}

const onMouseClick = () => {
  mousedown = true
}

const onMouseDrag = (e) => {
  if(mousedown == true){
  let cursor = document.getElementById('nucleus');
  let cursors = document.getElementById('nucleusborder');
  eyecoords = cursors.getBoundingClientRect()
  eyecoordsX = parseFloat(eyecoords.left.toFixed())
  eyecoordsY = parseFloat(eyecoords.top.toFixed())
  definingPos = (e.pageX-eyecoordsX)**2+(e.pageY-eyecoordsY)**2 
  if(definingPos <= 4900){
  if ((e.pageX-eyecoordsX)**2+(e.pageY-eyecoordsY)**2 < 576) {
    cursor.style.left = e.pageX - 15 + 'px'; 
    cursor.style.top = e.pageY - 15+ 'px'
    newX1 = e.pageX
    newY1 = e.pageY
  } else {
    angleDeg = Math.atan2(e.pageY - eyecoordsY, e.pageX - eyecoordsX) * 180 / Math.PI;
    angleDeg = -(-(angleDeg)-90)
    angleDeg = angleDeg/180 * Math.PI
    firstY = -(24*Math.cos(angleDeg))
    firstX = (24*Math.sin(angleDeg))
    newX1 = firstX + eyecoordsX
    newY1 = firstY + eyecoordsY
      
    cursor.style.left = newX1 -15 + 'px'; 
    cursor.style.top = newY1 -15 + 'px'
  };
  
  linedistances=[]
  var c = document.getElementById("myCanvas");
    var ctx = c.getContext("2d");
    c.width = window.innerWidth-200;
    c.height = window.innerHeight-200;
  ctx.beginPath();
    ctx.strokeStyle = '#fcbc8c'
    ctx.lineWidth = 4
  for (let upgnum = 1; upgnum < 13; upgnum++){
    
    
    ctx.moveTo(newX1, newY1);
    upg1e = document.getElementById("upgrade"+upgnum)
    upg1 = upg1e.getBoundingClientRect();
    upg1x = upg1.left.toFixed()
    upg1y = upg1.top.toFixed()
    ctx.lineTo(upg1x, upg1y);
    ctx.stroke();
    linedistances += "upgrade"+upgnum+": " 
    linedistances += 60+(-((Math.abs(Math.sqrt((upg1x-newX1)**2+(upg1y-newY1)**2)))+30))+",";
    linedistances = linedistances.split(',');
  }
  console.log(linedistances)
}; }}

document.addEventListener('mousedown', onMouseClick);
document.addEventListener("mouseup", onMouseRelease);
document.addEventListener("mousemove", onMouseDrag);