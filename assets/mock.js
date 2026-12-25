/* Mock interview day: a clock and a marking sheet for each round. Marks stay in this browser. */
(function () {
  var KEY = "lwp-mock:fde-playbook:", fmt = function (s) { return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); };
  document.querySelectorAll(".mock-round").forEach(function (box) {
    var id = box.getAttribute("data-id"), limit = Number(box.getAttribute("data-minutes")) * 60, list = JSON.parse(box.getAttribute("data-marks")), start = null, tick = null, marks = {};
    try { marks = JSON.parse(localStorage.getItem(KEY + id) || "{}"); } catch (e) {}
    box.innerHTML = '<div class="lp-row"><span class="lp-clock">' + fmt(limit) + '</span><button type="button" class="lp-btn main" data-go>Start the round</button></div><details><summary style="cursor:pointer;font-weight:700">Marking sheet. Open it after the round</summary><div class="lp-plot">' +
      list.map(function (t, i) { return '<div class="lp-row" role="group" aria-label="' + t + '" style="margin:.8rem 0 0"><span style="flex:1 1 20rem">' + t + "</span>" + ["No", "Partly", "Yes"].map(function (o, v) { return '<button type="button" class="lp-btn" data-i="' + i + '" data-v="' + v + '">' + o + "</button>"; }).join("") + "</div>"; }).join("") +
      '</div><p class="lp-say" aria-live="polite"></p></details>';
    var clock = box.querySelector(".lp-clock"), go = box.querySelector("[data-go]");
    var draw = function () {
      var n = 0, sum = 0;
      box.querySelectorAll("[data-i]").forEach(function (b) { var on = marks[b.getAttribute("data-i")] === Number(b.getAttribute("data-v")); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); if (on) { n++; sum += Number(b.getAttribute("data-v")); } });
      box.querySelector(".lp-say").textContent = n < list.length ? n + " of " + list.length + " marked." : sum + " of " + 2 * list.length + " points. Choose the line that you would most like to change, and practise only that.";
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b === go) {
        if (tick) { clearInterval(tick); tick = null; go.textContent = "Start again"; return; }
        start = Date.now(); go.textContent = "Stop the clock"; clock.textContent = fmt(limit);
        tick = setInterval(function () { var left = limit - Math.floor((Date.now() - start) / 1000); clock.textContent = left >= 0 ? fmt(left) : "+" + fmt(-left); }, 250);
        return;
      }
      marks[b.getAttribute("data-i")] = Number(b.getAttribute("data-v"));
      try { localStorage.setItem(KEY + id, JSON.stringify(marks)); } catch (e) {}
      draw();
    });
    draw();
  });
})();
