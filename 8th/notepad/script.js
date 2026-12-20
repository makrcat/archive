/*
storage = {
  1:[title, contents, date, color, notify], 
  2:[title, contents, date, color, notify]
}
*/

function get(id) {
  return document.getElementById(id);
};

const newShade = (hexColor, magnitude) => {
  hexColor = hexColor.replace('#', '');
  if (hexColor.length === 6) {
    const decimalColor = parseInt(hexColor, 16);
    let r = (decimalColor >> 16) + magnitude;
    r > 255 && (r = 255);
    r < 0 && (r = 0);
    let g = (decimalColor & 0x0000ff) + magnitude;
    g > 255 && (g = 255);
    g < 0 && (g = 0);
    let b = ((decimalColor >> 8) & 0x00ff) + magnitude;
    b > 255 && (b = 255);
    b < 0 && (b = 0);
    return `#${(g | (b << 8) | (r << 16)).toString(16)}`;
  } else {
    return hexColor;
  }
};

const toHexForm = (rgb) => `#${rgb.match(/^rgb\((\d+),\s*(\d+),\s*(\d+)\)$/).slice(1).map(n => parseInt(n, 10).toString(16).padStart(2, '0')).join('')}`;

/*
const toHexForm = (rgba) => `#${rgba.match(/^rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*(\d+\.{0,1}\d*))?\)$/).slice(1).map((n, i) => (i === 3 ? Math.round(parseFloat(n) * 255) : parseFloat(n)).toString(16).padStart(2, '0').replace('NaN', '')).join('')}`

 both rgb, rgba*/
//localStorage.clear()

var notes = JSON.parse(localStorage.getItem("notes"));
//console.log(Object.values(notes));

var num = 1;

if (notes) {
  num = parseInt(Object.keys(notes)[Object.keys(notes).length - 1]) + 1;
}

console.log("sdlfkjsd")

if (notes == null) {

  notes = {}

} else if (notes !== {}) {

  for (const [num, noteContents] of Object.entries(notes)) {
    title = noteContents[0];
    content = noteContents[1];
    duedate = noteContents[2];
    color = noteContents[3];
    notif = noteContents[4];

    x = noteContents[5];
    y = noteContents[6];

    if (notif == true) {
      notif = "🔔"
    } else {
      notif = "🔕"
    };

    darker = newShade(color, -30);

    notecontainer = document.createElement("div");
    notecontainer.id = "notecontainer" + num;
    notecontainer.style.top = x;
    notecontainer.style.left = y;
    notecontainer.classList.add("draggable"); //not sure if need

    note = document.createElement("note");
    note.id = "note" + num;
    note.style.backgroundColor = color;
    note.style.border = "2px solid " + darker;
    note.classList.add("note");

    divstr = `
      <p class="noteduedate">On <span style="display: inline-block;" id="duedate${num}">${duedate}</span></p>
      <h1 id="title${num}" class="notetitle">${title}</h1>
      <p id="content${num}" class="notecontent">${content}</p>

      <div id="top">
        <div>
          <button onclick="areYouSure('${num}')">X</button>
          <button onclick="edit('${num}')">edit</button>
        </div>

      &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
      <span id="notif${num}" style="display: inline-block;padding: none;margin: 0;">${notif}</span>
      </div>
    `;
    note.innerHTML = divstr;

    notecontainer.appendChild(note);
    get("notearea").appendChild(notecontainer);

    dragElement(notecontainer);
    console.log(notecontainer);

    get("addnewevent").style.display = "none";
    get("layer").style.display = "none";

    console.log("added the note and pdated num")
    console.log(color);

    //num += 1 ????WHY NO WORK
  }
}


function areYouSure(num) {
  const confirmation = confirm("Are you sure you want to delete this note?");

  if (confirmation) {
    deleteNote(num);
  }
}

function start() {
  get("addnewevent").style.display = "block";
  get("addnewevent").style.animation = "fadein 0.2s linear";
  get("layer").style.display = "block";
  get("layer").style.animation = "fadein 0.2s linear";
}

function cancelNew() {
  get("addnewevent").style.display = "none";
  get("editevent").style.animation = "none";
  get("layer").style.animation = "none";
  get("layer").style.display = "none";
}

function cancelEdit() {
  get("editevent").style.display = "none";
  get("editevent").style.animation = "none";
  get("layer").style.animation = "none";
  get("layer").style.display = "none";
}

function edit(idnum) {
  get("editevent").style.display = "block";
  get("saveedit").onclick = function() { editNote(idnum) };
  get("editevent").style.animation = "fadein 0.2s linear";
  get("layer").style.display = "block";
  get("layer").style.animation = "fadein 0.2s linear";

  get("editinputtitle").value = get("title" + idnum).innerHTML;
  get("editinputcontent").value = get("content" + idnum).innerHTML;
  console.log(get("duedate" + idnum).innerHTML);
  get("editinputduedate").value = get("duedate" + idnum).innerHTML;

  if (get("notif" + idnum).innerHTML == "🔕") {
    get("editinputnotif").checked = false;
  } else {
    get("editinputnotif").checked = true;
  }
  get("editinputcolor").value = toHexForm(get("note" + idnum).style.backgroundColor);

  console.log("Editing note, grabbed backgroundcolor")
  console.log(get("note" + idnum).style.backgroundColor);

}

function addDiv() {
  title = get("inputtitle").value;
  content = get("inputcontent").value;
  duedate = get("inputduedate").value;
  notif = get("inputnotif").checked;
  color = get("inputcolor").value;

  if (title.length > 0 && content.length > 0) {
    if (notif == true) {
      notif = "🔔"
    } else {
      notif = "🔕"
    };

    darker = newShade(color, -30);

    notecontainer = document.createElement("div");
    notecontainer.id = "notecontainer" + num;
    notecontainer.classList.add("draggable"); //not sure if need

    note = document.createElement("note");
    note.id = "note" + num;
    note.style.backgroundColor = color;
    note.style.border = "2px solid " + darker;
    note.classList.add("note");

    divstr = `
      <p class="noteduedate">On <span style="display: inline-block;" id="duedate${num}">${duedate}</span></p>
      <h1 id="title${num}" class="notetitle">${title}</h1>
      <p id="content${num}" class="notecontent">${content}</p>

      <div id="top">
      <div>
        <button onclick="areYouSure('${num}')">X</button>
        <button onclick="edit('${num}')">edit</button>
      </div>

      &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
      <span id="notif${num}" style="display: inline-block;padding: none;margin: 0;">${notif}</span>
      </div>
    `;
    note.innerHTML = divstr;

    notecontainer.appendChild(note);
    get("notearea").appendChild(notecontainer);

    dragElement(notecontainer);

    /////////////////////sdkfjdsfkdsklfjdlk
    notes[num] = [title, content, duedate, color, notif, notecontainer.style.top, notecontainer.style.left]

    localStorage.setItem("notes", JSON.stringify(notes));

    console.log(notecontainer);

    get("addnewevent").style.display = "none";
    get("addnewevent").style.top = toString(Math.floor(Math.random() * 60) + 1) + "%";
    get("addnewevent").style.left = toString(Math.floor(Math.random() * 60) + 1) + "%";

    get("layer").style.display = "none";

    num += 1;

  } else {
    alert("Make sure you filled out all the boxes!")
  }

  //reset
  title.value = "";
  content.value = "";
  duedate.value = "";
  notif.checked = false;
  color.value = "#8695f7";
}

function editNote(idnum) {
  get("editevent").style.display = "none";

  newtitle = get("editinputtitle").value;
  newcontent = get("editinputcontent").value;
  newduedate = get("editinputduedate").value;
  newnotif = get("editinputnotif").checked;
  newcolor = get("editinputcolor").value;

  console.log("adding color to note")
  console.log(newcolor);

  if (newnotif == true) {
    newnotif = "🔔"
  } else {
    newnotif = "🔕"
  };

  newdarker = newShade(newcolor, -30);

  get("title" + idnum).innerHTML = newtitle;
  get("content" + idnum).innerHTML = newcontent;
  get("duedate" + idnum).innerHTML = newduedate;
  get("notif" + idnum).innerHTML = newnotif;
  get("note" + idnum).style.backgroundColor = newcolor;
  get("note" + idnum).style.border = "2px solid " + newdarker;

  ///////////////kjlkjklkjjlk;jl';lj;/
  //delete notes[num]; NO NVM
  //notes[idnum] = [newtitle, newcontent, newduedate, newcolor, newnotif]; //error
  notes[idnum][0] = newtitle;
  notes[idnum][1] = newcontent;
  notes[idnum][2] = newduedate;
  notes[idnum][3] = newcolor;
  notes[idnum][4] = newnotif;
  localStorage.setItem("notes", JSON.stringify(notes));

  get("layer").style.display = "none";

  newtitle.value = "";
  newcontent.value = "";
  newduedate.value = "";
  newnotif.checked = false;
  newcolor.value = "#8695f7";

  //update the storage variable
}

function deleteNote(idnum) {
  get("note" + idnum).remove();
  delete notes[idnum];
  localStorage.setItem("notes", JSON.stringify(notes))
}

function dragElement(elmnt) {
  var pos1 = 0, pos2 = 0, pos3 = 0, pos4 = 0;
  if (document.getElementById(elmnt.id + "header")) {
    /* if present, the header is where you move the DIV from:*/
    document.getElementById(elmnt.id + "header").onmousedown = dragMouseDown;
  } else {
    /* otherwise, move the DIV from anywhere inside the DIV:*/
    elmnt.onmousedown = dragMouseDown;
  }

  function dragMouseDown(e) {
    e = e || window.event;
    e.preventDefault();
    // get the mouse cursor position at startup:
    pos3 = e.clientX;
    pos4 = e.clientY;
    document.onmouseup = closeDragElement;
    // call a function whenever the cursor moves:
    document.onmousemove = elementDrag;
  }

  function elementDrag(e) {
    e = e || window.event;
    e.preventDefault();
    // calculate the new cursor position:
    pos1 = pos3 - e.clientX;
    pos2 = pos4 - e.clientY;
    pos3 = e.clientX;
    pos4 = e.clientY;
    // set the element's new position:
    elmnt.style.top = (elmnt.offsetTop - pos2) + "px";
    elmnt.style.left = (elmnt.offsetLeft - pos1) + "px";

    notenum = elmnt.id.replace("notecontainer", "") //it's dragging the container, need id
    console.log(notes)

    notes[notenum][5] = elmnt.style.top; //current id
    notes[notenum][6] = elmnt.style.left;

    localStorage.setItem("notes", JSON.stringify(notes))
  }

  function closeDragElement() {
    /* stop moving when mouse button is released:*/
    document.onmouseup = null;
    document.onmousemove = null;
  }
}

//note to self: must be a <div>
//note to self 2: must have no margin