document.body.innerHTML += `
<div id="side">
    <a id="side-link" class="large-side-text" href="https://port.leshui.repl.co">
      <p class="chonky-font">Stuff</p>
    </a>
    
    <a id="side-link" href="projects.html" class="pr">
      <p id="lg">✏️ Projects</p><p id="sm">✏️</p>
    </a>
    <a id="side-link" href="htmlpage" class="pg">
      <p id="lg">Page</p><p id="sm">p</p>
    </a>
    <a id="side-link" href="htmlpage" class="pg">
      <p id="lg">Page</p><p id="sm">p</p>
    </a>
    <a id="side-link" href="htmlpage" class="pg">
      <p id="lg">Page</p><p id="sm">p</p>
    </a>
    <a id="side-link" href="note.html" class="no">
      <p id="lg">📄 Note</p><p id="sm">📄</p>
    </a>
    
    <a id="side-link" class="cat" href="https://www.youtube.com/watch?v=JxS5E-kZc2s">
      <img id="side-image" src="images/cat-pencil.png"></img>
    </a>
  </div>
`;
// yeah yeah, it a messy way of doing it. but I'm too lazy to keep copy pasting that chunk
// in addition MEDIA QUERIES!!! YES
// no js >:(

/*
function changeTextToIcons() {
  document.getElementsByClassName("pr")[0].innerHTML = "✎";
  document.getElementsByClassName("pg")[0].innerHTML = "⧉";
  document.getElementsByClassName("pg")[1].innerHTML = "⧉";
  document.getElementsByClassName("pg")[2].innerHTML = "⧉";
  document.getElementsByClassName("no")[0].innerHTML = "✉";
}

function changeItBack() {
  document.getElementsByClassName("pr")[0].innerHTML = "Projects";
  document.getElementsByClassName("pg")[0].innerHTML = "Page";
  document.getElementsByClassName("pg")[1].innerHTML = "Page";
  document.getElementsByClassName("pg")[2].innerHTML = "Page";
  document.getElementsByClassName("no")[0].innerHTML = "Note";
}

var changecounter;

if (window.innerWidth < 500) { // mobile
  changeTextToIcons();
} else {
  changeItBack();
}

window.onresize = function() {
    clearTimeout(changecounter);
    changecounter = setTimeout(function() {
      if (window.innerWidth < 500) { // mobile
        changeTextToIcons();
      } else {
        changeItBack();
      }
    }, 100);
};
*/
