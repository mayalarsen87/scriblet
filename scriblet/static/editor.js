// tiny live preview using fetch to /preview
(function () {
  var body = document.querySelector('textarea[name="body"]');
  var preview = document.getElementById('preview');
  if (!body || !preview) return;

  var t;
  function update() {
    clearTimeout(t);
    t = setTimeout(function () {
      fetch('/preview', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: 'body=' + encodeURIComponent(body.value)
      }).then(function (r) { return r.text(); })
        .then(function (html) { preview.innerHTML = html; });
    }, 200);
  }
  body.addEventListener('input', update);
  update();
})();
