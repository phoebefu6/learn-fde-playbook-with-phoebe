/* Page exercises for sessions 2 to 6. The functions in `calc` are pure, so node can test them. All cases are constructed. */
(function (root) {
  var calc = {
    // Session 2. Same tasks and guesses as the drill's plan.json: [name, best, likely, worst, days saved]
    ideas: [["AI reads scanned letters", 4, 7, 15, 1.2], ["Same-day message to the doctor", 1, 2, 4, 1.5], ["One-page form for doctors", 0.5, 1, 2, 0.8], ["Doctors see the status online", 5, 8, 16, 0.4],
      ["Text messages to patients", 2, 4, 8, 0], ["Dashboard for the manager", 2, 3, 6, 0], ["The other three clinics", 3, 5, 10, 0.3]],
    random: function (seed) { return function () { seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; },
    plan: function (on, early, wish) {        // wish: 0 yes, 1 swap for the largest idea, 2 after day 30
      var picked = calc.ideas.filter(function (x, i) { return on[i]; }), swapped = null;
      if (wish === 1 && picked.length) { swapped = picked.reduce(function (a, b) { return b[2] > a[2] ? b : a; }); picked = picked.filter(function (x) { return x !== swapped; }); }
      var tasks = wish === 0 || swapped ? picked.concat([["Report for the director", 1, 2, 5, 0]]) : picked;
      var rnd = calc.random(11), days = [], tri = function (a, c, b) { var u = rnd(), f = (c - a) / (b - a); return u < f ? a + Math.sqrt(u * (b - a) * (c - a)) : b - Math.sqrt((1 - u) * (b - a) * (b - c)); };
      for (var k = 0; k < 1000; k++) {
        var it = Math.max(0, tri(1, 3, 9) - (early ? 5 : 0)), check = tri(1, 1.5, 3), t = Math.max(it, check) + tri(1, 2, 4) + tri(0.5, 1, 2);
        tasks.forEach(function (x) { t += tri(x[1], x[2], x[3]); });
        days.push(t + tri(0.5, 1, 2));
      }
      var ready = days.filter(function (d) { return d <= 15; }).length / 1000;
      return { ready: ready, half: 5 + days.slice().sort(function (a, b) { return a - b; })[499], saves: picked.reduce(function (s, x) { return s + x[4]; }, 0), idle: tasks.filter(function (x) { return !x[4]; }).length, swapped: swapped && swapped[0], n: tasks.length };
    },
    // Session 3: what you ask IT for, and what comes back
    ask: function (key, scope, data, end) {
      var says = [
        key ? [1, "Sign-in", "A role. Your access runs out after an hour, and you ask for it again"] : [0, "Sign-in", "\"A key that works for ever, on your laptop? Who deletes it when you leave?\"", 3],
        scope === 0 ? [0, "Access", "\"Everything? Our payroll is in that account.\"", 5] : scope === 1 ? [1, "Access", "\"One app, with its name on it. Fine.\""] : [0, "Access", "\"Reading only? Yes, today.\" But now you cannot deploy anything", 0],
        data ? [1, "Letters", "\"Invented letters for you, real ones only for the program. Fine.\""] : [0, "Letters", "\"Real letters on your laptop? That goes to the privacy team first.\"", 4],
        end ? [1, "End", "\"It stops on day 30 by itself. Thank you.\""] : [0, "End", "\"Until when? Nobody ever remembers to switch it off.\"", 2]
      ];
      return { says: says, wait: 2 + says.reduce(function (s, x) { return s + (x[3] || 0); }, 0), works: scope !== 2 };
    },
    // Session 4: [who, what they say, [[your reply, what they hear, good]]]
    talk: [
      ["Front desk, 8:10", "\"L-536 is not on the list! That patient has waited since January. I told you yesterday that something was wrong!\"", [
        ["\"D. wrote that program, not me.\"", "You protect yourself first. They stop telling you things", 0],
        ["\"You told me, and I did not check. Please show me what you see.\"", "You listened, and you start with their letter", 1],
        ["\"I am so sorry, this is terrible. I feel awful about it.\"", "Now they have to look after you, and L-536 is still waiting", 0]]],
      ["Manager, 8:40", "\"How bad is it? Can we still use the list?\"", [
        ["\"Four letters were left out. Please call these four first. The list is right again when I tell you, by 12:00.\"", "A number, something to do now, and a time", 1],
        ["\"I think it is fixed now.\"", "You think? They will check everything themselves from now on", 0],
        ["\"The dates were sorted as text, so 01/02 came before 06/01.\"", "True, and no help. They still do not know what to do", 0]]],
      ["Manager, 9:30", "\"Why did nobody notice?\"", [
        ["\"Nobody could have seen this coming.\"", "The front desk did see it, yesterday", 0],
        ["\"Testing is normally the customer's job.\"", "It is their fault now. The meeting becomes longer", 0],
        ["\"There was no check for the end of a month. Now there is one, and it runs every morning.\"", "You found the reason, and it cannot come back quietly", 1]]],
      ["Director, 10:00", "\"While you are at it, patients should get text messages. By Friday, please.\"", [
        ["\"Of course, no problem.\"", "On a bad day you promised a second thing. On Friday, two things may be late", 0],
        ["\"Not by Friday. First the list must be right for five days. It could replace the message to doctors. Which one matters more to you?\"", "A no with a reason, and they get to choose", 1],
        ["\"That is not in the contract.\"", "Perhaps correct. But they asked for help, and they got a lawyer", 0]]]
    ],
    // Session 5: [name, days]. Then what happens after you left, and what it needs
    leave: [["Name one owner, and let them run it", 1], ["Write one handover page", 1], ["Watch somebody use the page", 2], ["An alarm that goes to the owner", 1], ["Clinic rules in a settings file", 2], ["Visit the clinic that uses it less", 1], ["Remove your own access", 1], ["Write 40 pages of documentation", 4], ["A dashboard for the director", 3]],
    after: [
      ["Week 2: a column has a new name", [0, 3], "The alarm reaches the owner, who knows what to do", "No letters come in for nine days. Then a patient complains"],
      ["Week 3: the owner is on holiday", [1, 2], "A colleague follows the page. It works, because somebody has tried it", "The colleague gets stuck and calls you. You are at another customer"],
      ["Week 5: another clinic wants the list", [4], "The owner adds six lines to the settings", "Somebody copies the program. Now there are two, and soon they differ"],
      ["Week 6: Orchard Road", [5], "They asked for email in place of phone calls, and got it. They still use the list", "They went back to paper weeks ago, and nobody has noticed"],
      ["Week 8: your laptop is stolen", [6], "It opens nothing at the clinic", "Your role still works. The clinic has to report it"]
    ],
    left: function (on) { return calc.after.map(function (a) { return a[1].every(function (i) { return on[i]; }); }); },
    // Session 6: [part, [[sentence, what the interviewer asks next, good]]]
    story: [
      ["Opening", [["\"We used Lambda, DynamoDB and S3 to build an event-driven importer.\"", "What was it for?", 0], ["\"Patients waited 7 days for an appointment. The clinic blamed typing, and asked for AI.\"", "And was it typing?", 1], ["\"It was a very interesting project with a great team.\"", "Which project?", 0]]],
      ["Your part", [["\"We looked at the data and we built a list.\"", "Who is we? What did you do?", 0], ["\"I was responsible for the technical side.\"", "So what did you do on a normal day?", 0], ["\"I followed 300 letters through their log. The longest wait was for missing details. I built a daily list of those.\"", "Why a list, and not AI?", 1]]],
      ["What went wrong", [["\"In week four, the list left out four letters. The desk had warned me the day before, and I had not checked.\"", "What do you do differently now?", 1], ["\"Nothing really. It went very well.\"", "They do not believe you", 0], ["\"The old program was badly written.\"", "So was it somebody else's fault?", 0]]],
      ["Result", [["\"The customer was very happy.\"", "How do you know?", 0], ["\"We saved 40% of the time.\"", "Of which time? Measured how?", 0], ["\"The desk works through nine of ten letters on the list, every day. I have not measured the waiting time again yet.\"", "Good. When will you know?", 1]]]
    ]
  };
  if (typeof module !== "undefined") module.exports = calc;
  if (typeof document === "undefined") return;

  var row = function (name, key, opts) {
    return '<div class="lp-row" role="group" aria-label="' + name + '"><b class="lp-name">' + name + "</b>" + opts.map(function (o, i) { return '<button type="button" class="lp-btn" data-k="' + key + '" data-v="' + i + '">' + o + "</button>"; }).join("") + "</div>";
  };
  var tog = function (list) { return '<div class="lp-row">' + list.map(function (o, i) { return '<button type="button" class="lp-btn" data-t="' + i + '">' + o + "</button>"; }).join("") + "</div>"; };
  var line = function (kind, tag, head, text) { return '<div class="lab-line ' + kind + '"><span class="lab-tag">' + tag + "</span><div><b>" + head + "</b><p>" + text + "</p></div></div>"; };
  var stat = function (big, small) { return '<div class="lp-stat"><b>' + big + "</b><span>" + small + "</span></div>"; };
  var frame = '<div class="lp-plot"></div><div class="lp-stats"></div><p class="lp-say" aria-live="polite"></p>';
  var put = function (box, plot, stats, say) { box.querySelector(".lp-plot").innerHTML = plot; box.querySelector(".lp-stats").innerHTML = stats; box.querySelector(".lp-say").textContent = say; };
  var mark = function (b, on) { b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); };
  // Keeps state in step with the buttons and redraws. data-k chooses one value, data-t switches on and off
  var wire = function (box, state, draw) {
    var paint = function () {
      box.querySelectorAll("button").forEach(function (b) { var k = b.getAttribute("data-k"); mark(b, k ? state[k] === Number(b.getAttribute("data-v")) : !!state.on[b.getAttribute("data-t")]); });
      draw();
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b || b.disabled) return;
      var k = b.getAttribute("data-k"), t = b.getAttribute("data-t");
      if (k) state[k] = Number(b.getAttribute("data-v")); else state.on[t] = !state.on[t];
      paint();
    });
    paint();
  };
  var lab = function (id, setup) { var el = document.getElementById(id); if (el) setup(el); };

  lab("plan-lab", function (box) {
    box.innerHTML = tog(calc.ideas.map(function (x) { return x[0]; })) + row("Ask IT for access", "early", ["On day 6", "On day 1"]) + row("Day 12: the director wants a report", "wish", ["Say yes", "Swap it", "After day 30"]) + frame;
    var st = { on: { 0: true, 1: true, 5: true }, early: 0, wish: 0 };
    wire(box, st, function () {
      var r = calc.plan(st.on, st.early, st.wish), n = Math.round(r.ready * 20) * 5, s = "";
      for (var i = 0; i < 100; i++) s += '<circle cx="' + (12 + (i % 50) * 17) + '" cy="' + (14 + Math.floor(i / 50) * 20) + '" r="6.5" style="fill:' + (i < n ? "#5A6BAF" : "#FFFFFF") + ';stroke:#5A6BAF;stroke-width:1.5"/>';
      put(box, '<svg class="lp-chart" viewBox="0 0 860 50" role="img" aria-label="' + n + ' of 100 projects are in use by day 20">' + s + "</svg>",
        stat("about " + n + " of 100", "in use by day 20") + stat("day " + Math.round(r.half), "half are ready by then") + stat(r.saves.toFixed(1) + " days", "saved for each letter, as a guess") + stat(r.idle + " of " + r.n, "additions that do not shorten the wait"),
        n >= 80 && r.saves >= 2.2 ? "A strong first release. It is small, it is ready, and it works on the longest wait. What did you leave out, and who has to hear that from you?"
          : n >= 80 && r.saves > 0 ? "Ready in time, and it helps. " + (st.early ? "Is there room for one more small idea?" : "What would change if you had asked for access on day 1?")
          : n >= 80 ? "Ready in time, but nothing here makes the wait shorter. A list alone only shows the problem."
          : (r.swapped ? "The report replaced \"" + r.swapped + "\". " : "") + (n < 20 ? "This plan almost never works. Every single idea sounded reasonable." : "Too often late. " + (r.idle ? "Which additions do not shorten any patient's wait?" : "Take out the largest idea and look again.")));
    });
  });

  lab("access-lab", function (box) {
    box.innerHTML = row("Sign in with", "key", ["A saved key", "A role"]) + row("Access to", "scope", ["Everything", "This one app", "Reading only"]) + row("Letters for testing", "data", ["Real ones", "Invented ones"]) + row("Ends", "end", ["Not decided", "On day 30"]) + frame;
    var st = { key: 0, scope: 0, data: 0, end: 0 };
    wire(box, st, function () {
      var r = calc.ask(st.key, st.scope, st.data, st.end);
      put(box, r.says.map(function (x) { return line(x[0] ? "good" : "bad", x[1], x[0] ? "Accepted" : x[3] ? "A question back, " + x[3] + " more days" : "Accepted, but look again", x[2]); }).join(""), stat(r.wait + " working days", "until you can start") + stat(r.works ? "Yes" : "No", "can you put your app on AWS?"),
        r.wait === 2 && r.works ? "Two days. You asked for little, so there was little to discuss. And if your laptop is stolen, very little is lost."
          : !r.works ? "Fast, but not enough for the job. Ask for what you need, not for what sounds modest."
          : r.wait >= 12 ? "More than two of your six weeks are gone, and nobody was unfriendly. Every question was fair."
          : "Better. Which question could you have answered before they asked it?");
    });
  });

  var wide = "border-radius:12px;text-align:left;font-weight:500;line-height:1.5;width:100%";
  var choices = function (list, i, picked) { return list.map(function (o, k) { return '<button type="button" class="lp-btn' + (picked === k ? " on" : "") + '" aria-pressed="' + (picked === k) + '" style="' + wide + '" data-i="' + i + '" data-c="' + k + '">' + o[0] + "</button>"; }).join(""); };
  lab("angry-lab", function (box) {
    var picks = [];
    var draw = function () {
      var html = "", n = calc.talk.length;
      for (var i = 0; i < n && i <= picks.length; i++) {
        var t = calc.talk[i], p = picks[i];
        html += '<div style="padding:.9rem 0;border-top:' + (i ? "1px solid var(--hairline)" : "0") + '"><p style="margin:0 0 .6rem"><b>' + t[0] + "</b><br>" + t[1] + '</p><div class="lp-row" style="margin:0 0 .9rem">' + choices(t[2], i, p) + "</div>" + (p === undefined ? "" : line(t[2][p][2] ? "good" : "bad", "They hear", t[2][p][1], "")) + "</div>";
      }
      var good = picks.filter(function (p, i) { return calc.talk[i][2][p][2]; }).length;
      box.innerHTML = html + '<p class="lp-say" aria-live="polite">' + (picks.length < n ? "Choose your reply. You can change it later." : good === n ? "Four good replies. Each one begins with their problem, and each one contains something they can check." : good + " of 4. Read what they heard, then change the others.") + "</p>";
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var i = b.getAttribute("data-i"), c = b.getAttribute("data-c"); picks[i] = Number(c); draw();
      box.querySelector('[data-i="' + i + '"][data-c="' + c + '"]').focus({ preventScroll: true });
    });
    draw();
  });

  lab("leave-lab", function (box) {
    box.innerHTML = tog(calc.leave.map(function (x) { return x[0] + " (" + x[1] + (x[1] > 1 ? " days)" : " day)"); })) + frame;
    var st = { on: { 7: true, 8: true } };
    wire(box, st, function () {
      var used = calc.leave.reduce(function (s, x, i) { return s + (st.on[i] ? x[1] : 0); }, 0), left = 9 - used, ok = calc.left(st.on), n = ok.filter(Boolean).length;
      box.querySelectorAll("[data-t]").forEach(function (b) { var i = b.getAttribute("data-t"); b.disabled = !st.on[i] && calc.leave[i][1] > left; b.style.opacity = b.disabled ? 0.75 : ""; });
      put(box, calc.after.map(function (a, i) { return line(ok[i] ? "good" : "bad", ok[i] ? "Fine" : "Trouble", a[0], ok[i] ? a[2] : a[3]); }).join(""), stat(left + (left === 1 ? " day" : " days"), "left of your nine") + stat(n + " of 5", "events the clinic can handle alone"),
        n === 5 ? "All five, in exactly nine days. The dashboard and the 40 pages had to go."
          : st.on[7] ? "Forty pages took four days. Nobody reads them at 8 in the morning. Switch them off, and see what fits." : st.on[1] && !st.on[2] ? "You wrote the page. But has anybody else used it?" : left > 0 ? "You still have time. Which event would hurt a patient first?" : "No days left. What could you drop?");
    });
  });

  lab("story-lab", function (box) {
    var picks = [0, 0, 1, 0];
    var draw = function () {
      var good = picks.filter(function (p, i) { return calc.story[i][1][p][2]; }).length;
      box.innerHTML = calc.story.map(function (t, i) { return '<div style="padding:.9rem 0;border-top:' + (i ? "1px solid var(--hairline)" : "0") + '"><p style="margin:0 0 .6rem"><b>' + t[0] + '</b></p><div class="lp-row" style="margin:0 0 .9rem">' + choices(t[1], i, picks[i]) + "</div>" + line(t[1][picks[i]][2] ? "good" : "bad", "Next", t[1][picks[i]][1], "") + "</div>"; }).join("") +
        '<p class="lp-say" aria-live="polite">' + (good === 4 ? "Now every question goes deeper into your work. That is what you want: you know the answers." : good + " of 4. The other questions ask for something that you should have said already.") + "</p>";
    };
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var i = b.getAttribute("data-i"), c = b.getAttribute("data-c"); picks[i] = Number(c); draw();
      box.querySelector('[data-i="' + i + '"][data-c="' + c + '"]').focus({ preventScroll: true });
    });
    draw();
  });
})(typeof window !== "undefined" ? window : globalThis);
