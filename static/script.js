(function () {
  var seconds = parseInt(document.body.dataset.timeout, 10) || 5;
  var TIMEOUT = seconds * 1000;

  var box = document.getElementById("box");
  var fill = document.getElementById("fill");
  var time = document.getElementById("time");
  var msg = document.getElementById("msg");
  var words = document.getElementById("words");

  var last = null;   // time of the last keystroke; null means "not started"
  var raf = null;

  function countWords() {
    var t = box.value.trim();
    return t ? t.split(/\s+/).length : 0;
  }

  function plural(n) {
    return n + (n === 1 ? " word" : " words");
  }

  function setDanger(d) {
    document.documentElement.style.setProperty("--danger-amount", d.toFixed(3));
  }

  function frame() {
    if (last === null) return;
    var remaining = Math.max(TIMEOUT - (performance.now() - last), 0);
    setDanger(1 - remaining / TIMEOUT);
    fill.style.transform = "scaleX(" + remaining / TIMEOUT + ")";
    time.textContent = (remaining / 1000).toFixed(1) + "s";
    if (remaining <= 0) {
      wipe();
      return;
    }
    raf = requestAnimationFrame(frame);
  }

  function wipe() {
    var lost = countWords();
    box.value = "";
    last = null;
    setDanger(0);
    fill.style.transform = "scaleX(1)";
    time.textContent = seconds + ".0s";
    words.textContent = "0 words";
    msg.textContent = "Gone. You lost " + plural(lost) + ". Start again when you're ready.";
    box.classList.remove("lost");
    void box.offsetWidth; // restart the shake animation
    box.classList.add("lost");
    box.focus();
  }

  box.addEventListener("input", function () {
    last = performance.now();
    words.textContent = plural(countWords());
    msg.textContent = "Don't stop.";
    if (raf) cancelAnimationFrame(raf);
    raf = requestAnimationFrame(frame);
  });
})();
