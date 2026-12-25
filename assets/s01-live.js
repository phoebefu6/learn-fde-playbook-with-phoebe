/* Plan the first three days: six half days, eight things to do. plan() is pure, so node can test it. The clinic is constructed. */
(function (root) {
  var TODO = {
    manager: ["Ask the manager what \"too long\" means", 1, "\"More than two weeks. That is when patients complain.\""],
    access: ["Ask IT for access to the log", 1, "\"You will have it in a day and a half.\""],
    log: ["Follow letters through the log", 1, "Now you can see where the days go, for every letter"],
    watch: ["Sit at the front desk", 1, "When something is missing, the desk asks the doctor by post"],
    doctor: ["Phone a doctor who sends letters", 1, "\"Nobody ever told us what you need in a letter.\""],
    nurse: ["Meet the nurse who checks letters", 1, "\"Without a blood test result, some scans are not safe. I send those back.\""],
    letters: ["Read 20 real letters", 1, "Eight of them lack something. They are easy to read, even the old ones"],
    demo: ["Build an AI demo", 3, "It types letters well. You still do not know if typing is the problem"]
  };
  var ASK = [["Where do the days go?", ["log"]], ["Why there?", ["watch", "doctor"]], ["What would be good enough?", ["manager"]], ["Who can say that it is not safe?", ["nurse"]]];
  var HALF = 6, IT = 3; // half days in total, and until IT answers
  function plan(list) {
    var used = 0, asked = null, learned = {}, days = [];
    list.forEach(function (k) {
      var t = TODO[k], early = k === "log" && (asked === null || used < asked + IT);
      if (used + t[1] > HALF) return;
      if (k === "access" && asked === null) asked = used;
      days.push({ k: k, from: used, size: t[1], early: early, text: early ? (asked === null ? "You have no access. Half a day is gone" : "IT has not answered yet. Half a day is gone") : t[2] });
      if (!early) learned[k] = true;
      used += t[1];
    });
    var know = ASK.map(function (a) { return a[1].some(function (k) { return learned[k]; }); });
    return { used: used, days: days, learned: learned, know: know, score: know.filter(Boolean).length };
  }
  if (typeof module !== "undefined") module.exports = { plan: plan, TODO: TODO };
  if (typeof document === "undefined") return;
  var box = document.getElementById("days-lab");
  if (!box) return;
  var list = [];
  box.innerHTML = '<div class="lp-row">' + Object.keys(TODO).map(function (k) { return '<button type="button" class="lp-btn" data-k="' + k + '">' + TODO[k][0] + (TODO[k][1] > 1 ? " (3 half days)" : "") + "</button>"; }).join("") +
    '</div><div class="lp-plot"></div><div class="lp-stats"></div><p class="lp-say" aria-live="polite"></p><div class="lp-row" style="margin:.9rem 0 0"><button type="button" class="lp-btn" data-do="back">Undo</button><button type="button" class="lp-btn" data-do="new">Start again</button></div>';
  var when = function (i) { return "Day " + (Math.floor(i / 2) + 1) + (i % 2 ? " pm" : " am"); };
  function say(r) {
    var left = HALF - r.used;
    if (!r.used) return "You have three days, so six half days. Choose what to do first.";
    if (left) return left + (left === 1 ? " half day" : " half days") + " left. You can answer " + r.score + " of 4 questions.";
    if (r.score === 4) return r.learned.letters || (r.learned.watch && r.learned.doctor) ? "All four, and a second source for what the log says. Now you can disagree with the manager, politely and with numbers." : "All four. You can now say what the problem is, and prove it.";
    if (r.learned.demo) return "You have a nice demo, and " + r.score + " of 4 answers. The manager likes it, so now it is hard to say that you have not found the problem yet.";
    if (!r.know[0]) return r.learned.access ? "IT gave you access, but you did not use it, or you tried too early. So you cannot say where the days go. Ask on the first morning." : "You never asked IT for access. You have opinions about where the days go, but no numbers.";
    return r.score + " of 4. " + (!r.know[3] ? "You did not meet the person who can stop the project." : !r.know[2] ? "You do not know when the manager would be happy." : "You know where the days go, but not why.");
  }
  function draw() {
    var r = plan(list);
    box.querySelectorAll("[data-k]").forEach(function (b) {
      var k = b.getAttribute("data-k"); b.classList.toggle("on", !!r.learned[k]); b.disabled = !!r.learned[k] || r.used + TODO[k][1] > HALF; b.style.opacity = r.learned[k] ? 1 : b.disabled ? 0.75 : "";
    });
    box.querySelector('[data-do="back"]').disabled = !list.length;
    box.querySelector(".lp-plot").innerHTML = r.days.map(function (d) {
      return '<div class="lab-line ' + (d.early ? "bad" : "good") + '"><span class="lab-tag">' + (d.size > 1 ? "3 half days" : when(d.from)) + "</span><div><b>" + TODO[d.k][0] + "</b><p>" + d.text + "</p></div></div>";
    }).join("");
    box.querySelector(".lp-stats").innerHTML = ASK.map(function (a, i) { return '<div class="lp-stat"><b>' + (r.know[i] ? "Yes" : "Not yet") + "</b><span>" + a[0] + "</span></div>"; }).join("");
    box.querySelector(".lp-say").textContent = say(r);
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b || b.disabled) return;
    var d = b.getAttribute("data-do");
    if (d === "back") list.pop(); else if (d) list = []; else list.push(b.getAttribute("data-k"));
    draw();
  });
  draw();
})(typeof window !== "undefined" ? window : globalThis);
