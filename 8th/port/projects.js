/*
function getStyle(id, name) {
  var element = document.getElementById(id);
  return element.currentStyle ? element.currentStyle[name] : window.getComputedStyle ? window.getComputedStyle(element, null).getPropertyValue(name) : null;
}
*/

projectsgenerate_chunk = {
  "Notepad":{
    "image":"images/project-icons/notes.png",
    
    "card-title":"NOTEPAD",
    "card-code":"NONE",
    "card-demo":"https://notepad.leshui.repl.co/",
    "card-desc":"It's a notepad. Everything is stored in browser storage! I might add more functionality to it at some point, or I might not. <b>Note that the push notifications don't work.</b>",
    
    "card-tags":{
      "category":"Useful", //Usefultag
      "general": ["Notepad"],
      "date":"2022",
    }
  },
  
  "Triangle Solver":{
    "image":"images/project-icons/triangle.png",
    
    "card-title":"Triangle Solver",
    "card-code":"https://replit.com/@Leshui/triangle-solver?v=1",
    "card-demo":"https://replit.com/@Leshui/triangle-solver?v=1",
    "card-desc":"A trig solver to find the missing side of a triangle provided formation (like SSS)",
    
    "card-tags":{
      "category":"Useful", 
      "general": ["Python"],
      "date":"2022",
    }
  },

  "Canvas Engine":{
    "image":"images/project-icons/shapes.png",
    
    "card-title":"Canvas Engine",
    "card-code":"https://replit.com/@Leshui/canvas-game-engine-20?v=1",
    "card-demo":"https://swings.leshui.repl.co/",
    "card-desc":"A very simple and pretty easy-to-use JS canvas engine (pre defined objects and collision detection etc)",
    
    "card-tags":{
      "category":"Template", 
      "general": ["HTML-CSS-JS"],
      "date":"2023",
    }
  },

  "Autotyper":{
    "image":"images/project-icons/typy.png",
    
    "card-title":"TYPINGCLUB BM",
    "card-code":"https://github.com/3nt3r-A-U53rn4m3/typing-club-autotyper-bookmarklet",
    "card-demo":"NONE",
    "card-desc":`Cool little autotyper bookmarklet for <a href="https://typingclub.com">typingclub.com</a>. For speedrunning those impossible wpm lessons.`,
    
    "card-tags":{
      "category":"Misc", //Misctag
      "general": ["JS Bookmarklet"],
      "date":"2022",
    }
  },

  "PI(e) Game":{
    "image":"images/project-icons/pie.png",
    
    "card-title":"Pie game",
    "card-code":"https://replit.com/@Leshui/PIe-game?v=1",
    "card-demo":"https://replit.com/@Leshui/PIe-game?v=1",
    "card-desc":`Small game related to how many digits of pi you can count. Made this out of boredom lol`,
    
    "card-tags":{
      "category":"Game", //Misctag
      "general": ["Python", "ASCII"],
      "date":"2023",
    }
  },
}

function generateCards() {
  for (const [name, project_data] of Object.entries(projectsgenerate_chunk)) {
    project_image = project_data["image"];
    project_title = project_data["card-title"];
    project_code_link = project_data["card-code"];
    project_demo_link = project_data["card-demo"];
    project_desc = project_data["card-desc"];

    project_tags_chunk = project_data["card-tags"];
    project_category = project_tags_chunk["category"]; //
    project_date = project_tags_chunk["date"]; //

    project_tags_general = project_tags_chunk["general"];
    
    inside_project_tags_div = ``;
    inside_project_tags_div += `<p style="margin-right: 5px">Tags:</p>`;
    inside_project_tags_div += `\n<span id="project-tag" class="${project_category}tag">${project_category}</span>`;
    
    //for each in project tags general do msth
    for (const tag of project_tags_general) {
      inside_project_tags_div += `\n<span id="project-tag">${tag}</span>`;
    }

    inside_project_tags_div += `\n<span class="bookmark" style="border-bottom: 15px solid #eadccc;border-top: 14px solid #eee3d6;"><span>${project_date}</span></span>`;

    console.log(inside_project_tags_div);

    /*
    <div id="project-tags">
      <p style="margin-right: 5px">Tags:</p>
      <span id="project-tag" class="Usefultag">Useful</span>
      <span id="project-tag">Productivity</span>
      <span class="bookmark" style="border-bottom: 15px solid #eadccc;border-top: 14px solid #eee3d6;"><span>2020</span></span>
    </div>
    */

    generated_links_str = ``; //code, demo

    if (project_code_link !== "NONE") {
      generated_links_str = `<a class="link-opennew" target="_blank" rel="noopener" href="${project_code_link}">code</a>`
    }

    if (project_demo_link !== "NONE") {
      generated_links_str += `\n<a class="link-opennew" target="_blank" rel="noopener" href="${project_demo_link}">demo</a>`
    }

    entire_project_card = `
    <!--oh look, a project-->
    <div id="card" class="${project_category} project-card" style="display:inline-block">

      <!-- top portion, incase want to add more text to bottom?-->
      <div id="project-top">
      
        <!--the image-->
        <img id="project-top-img" src="${project_image}"></img>
        
        <!--to the left of the image-->
        <div id="project-top-desc">
        
          <!--top description-->
          <div id="project-top-title-flex">
            <p class="chonky-font card-title">${project_title}</p>
            <div>
              <!--there is an unholy amount of divs here-->
              ${generated_links_str}
            </div>
          </div>
          
          <p class="card-desc">${project_desc}</p>

          <!--a few tags here and there-->
          <div id="project-tags">
            ${inside_project_tags_div}
          </div>

          </div>
          <!--end the tags-->
        </div>
        <!--end left of image-->
        
      </div>
      
      <!--end entire top section-->
      <!--extra text, if it's needed-->
    </div>
    
    <!--it's finally over-->
    `;

    console.log(entire_project_card);

    document.getElementById("projects").innerHTML += entire_project_card;
    document.getElementById("projects").innerHTML += "\n\n\n";
  }
}

generateCards()

//move to vscode at some oint

//generate probescts
//check notnion
    
togglelist = {
  "Useful":true,
  "Game": true,
  "Fun":false,
  "Template":true,
  "Misc":false,
};

/*on page load, the first thing is that it:
- udpates button status (colors) according to togglelist
- updates divs visibility according to togglelist
*/

/*on button click, it
- button change color
- changes counter dictionary (togglelist)
- change divs with that one class to match dictionary (togglelist)

it still changes togglelist because 1. clarity 
and 2. too much work to find bg and get value true false and then 
change visibility based on that again, 

3. function cool
*/

function updateElWithClass(cn) { /*called on each button click*/ /*only disfunctional thing right now*/
  var els = document.getElementsByClassName(cn);
  var value = togglelist[cn];

  Array.prototype.forEach.call(els, function(el) {
    console.log(el);
    console.log("To change to", value);
    console.log("Is currently", el.style.display);

    if (value === true && el.style.display === "none") {
      el.style.display = "inline-block";
    } else if (value === false && el.style.display === "inline-block") {
      el.style.display = "none";
    };
  });
}

function updateToggleList() { /*sets the toggle list to same as togglelist dictionary*/
  for (const [ID, value] of Object.entries(togglelist)) {
    searchfor = ID + "-toggle"
    
    if (value == true) {
      document.getElementById(searchfor).style.backgroundColor = "var(--hover-lightest-gray)";
    } else {
      document.getElementById(searchfor).style.backgroundColor = "var(--lightest-gray)";
    }

    for (const [cn, value] of Object.entries(togglelist)) {
      updateElWithClass(cn); /*updates selection as well.*/
    }
  }
}

updateToggleList() /*only called once*/

function toggle(type) { /*runs when the buttons are clicked*/
  //type is class
  
  if (togglelist[type] === false) {
    togglelist[type] = true;
    document.getElementById(type + "-toggle").style.backgroundColor = "var(--hover-lightest-gray)";
  } else {
    togglelist[type] = false;
    document.getElementById(type + "-toggle").style.backgroundColor = "var(--lightest-gray)"
  }

  updateElWithClass(type); /*updates the selection*/
};
