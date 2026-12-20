Notification.requestPermission().then(function(permission) {
  console.log(permission);
});

function get(id) {
  return document.getElementById(id)
}

function Bob() {
  var title = get("title").value;
  icon = get("img").value;
  var body = get("content").value;
  
  var notification = new Notification(
    title, { body, icon }
  );
}
