
//ok iwk it looks a lot less impressive now lol ;-;
const onMouseMove = (e) => {
  let cursor = document.getElementById('poopil');
  let cursors = document.getElementById('eyesoc');
  let cursor2 = document.getElementById('poopil2');
  eyecoords = cursors.getBoundingClientRect()
  eyecoordsX = parseFloat(eyecoords.left.toFixed())
  eyecoordsY = parseFloat(eyecoords.top.toFixed())
  
  if ((e.pageX-eyecoordsX)**2+(e.pageY-eyecoordsY)**2 < 100) {
    cursor.style.left = e.pageX + 'px'; 
    cursor.style.top = e.pageY + 'px'
    cursor2.style.left = e.pageX + 'px'; 
    cursor2.style.top = e.pageY + 'px'
  } else {
    angleDeg = Math.atan2(e.pageY - eyecoordsY, e.pageX - eyecoordsX) * 180 / Math.PI;
    angleDeg = -(-(angleDeg)-90)
    angleDeg = angleDeg/180 * Math.PI
    firstY = -(10*Math.cos(angleDeg))
    firstX = (10*Math.sin(angleDeg))
    newX = firstX + eyecoordsX
    newY = firstY + eyecoordsY
      
    cursor.style.left = newX + 'px'; 
    cursor.style.top = newY + 'px'
    cursor2.style.left = newX + 'px'; 
    cursor2.style.top = newY + 'px'
  }
  
};

document.addEventListener('mousemove', onMouseMove);

//which are arranged in a circular fashion. how close u are to each circle determines how much the upgrade (border circles are upgrades) are amplified 
//probably gonna add a color key or something and change the circle's colors

//that part uh which circle is which upgrade
//shore lol 
//should i like make a popup-type div that tells you what the circles represent
//or at least an outline yes pls