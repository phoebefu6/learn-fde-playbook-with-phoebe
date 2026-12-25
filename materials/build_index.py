"""Landing page."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagelib import *
donor = (ROOT.parent/"learn-ship-data-app-aws-with-phoebe/index.html").read_text()
style_css = re.search(r"<style>.*?</style>", donor, re.S).group(0)
G,Y,O,R = "#34D399","#FBBF24","#FB923C","#F87171"
S = [
 ("🔍",Y,"core","Take a request apart, spend the first three days well, and prove with the customer's own log where the problem is.","Follow 300 letters, and find where they wait",["Wish or problem?","Three days","Count the waiting"]),
 ("✂️",Y,"core","Break the problem down, agree one number for success, choose a first release, and write down what stays out.","Run your plan 1,000 times",["Cut along the problem","What stays out","How sure?"]),
 ("🧱",O,"stretch","Ask for little access in the customer's account, keep their data in place, and import from an old system.","Account for every row, also the refused ones",["Ask for little","Data stays","Every row"]),
 ("🌧️",O,"stretch","Find a fault in code you did not write, tell an angry customer what they need to know, and say no to a new wish.","Repair somebody else's program, then write the message",["See it first","Test, then repair","Bad news"]),
 ("🔑",O,"stretch","Find an owner, write a page that works, check that people use it, and serve a second clinic without a copy.","One program for two clinics",["Who owns it?","Really used?","Second clinic"]),
 ("🎤",R,"capstone","Learn what each interview round checks, think out loud, and tell one project in five minutes.","A coding round that changes halfway",["The rounds","Out loud","Five minutes"]),
]
cards = "".join(f'''<a class="course-card" href="courses/{PAGES[i][0]}" style="--diff:{d}"><span class="cicon">{ic}</span><span class="cnum">Session {i+1} · {lv}</span><h3>{PAGES[i][1]}</h3><p>{p}</p><p><strong>Drill:</strong> {dr}.</p>{'<span class="meta"><span class="pill amber">▶ Start here</span></span>' if i==0 else ''}</a>
''' for i,(ic,d,lv,p,dr,_) in enumerate(S))
LABCARD = f'''<a class="course-card" href="courses/{LAB[0]}" style="--diff:{R}"><span class="cicon">☁️</span><span class="cnum">AWS lab · after session 5</span><h3>Work as a guest</h3><p>Play the customer who gives access, and the engineer who deploys with it, hands over and leaves.</p><p><strong>You need:</strong> an AWS account and about two hours.</p><span class="meta"><span class="pill amber">☁️ real AWS</span></span></a>
'''
rows = cards.strip().split("\n")
cards = "\n".join([*rows[:5], LABCARD.strip(), rows[5]]) + f'''
<a class="course-card" href="courses/{MOCK[0]}" style="--diff:{R}"><span class="cicon">🗓️</span><span class="cnum">After session 6 · capstone</span><h3>Mock interview day</h3><p>Live build, breakdown, angry customer and your own project, with tasks that you have not seen.</p><p><strong>You need:</strong> about three hours, and a friend for one round.</p><span class="meta"><span class="pill amber">★ 4 rounds</span></span></a>
'''
mm = {"title":"The FDE\nPlaybook","centerColor":C["deep"],"sessions":[{"label":lab,"href":"courses/"+PAGES[i][0],"color":s[1],"concepts":[{"label":c,"href":"courses/"+PAGES[i][0]+f"#part-{k+1}"} for k,c in enumerate(s[5])]} for i,(s,lab) in enumerate(zip(S,["The real\nproblem","Cut it to\n30 days","Inside\ntheir walls","The bad\nTuesday","Leave it\nrunning","Tell the\nstory"]))]}
def path(name, ns, why):
    a = '<span class="parr">→</span>'.join(f'<a class="pstep" href="courses/{PAGES[n-1][0]}">{n}</a>' for n in ns)
    return f'<div class="path"><b>{name}</b>{a}<span style="font-size:.82rem;color:var(--muted)">{why}</span></div>'
desc = "Six sessions, one AWS lab and a mock interview day: run one 30-day project at a customer, from a vague request to the day you leave. For people who want to be a forward deployed engineer. Free, by Phoebe Fu."
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn The FDE Playbook with Phoebe">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{base}{SLUG}/">
<meta property="og:image" content="{base}{SLUG}/assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<!-- social:end -->
<title>Learn The FDE Playbook with Phoebe</title>
<link rel="stylesheet" href="assets/style.css{V}">
{style_css}
</head>
<body>
<header class="masthead"><div class="wrap">
<div class="eyebrow">Learn with Phoebe · Forward deployed engineering</div>
<h1>Learn <span class="accent">The FDE Playbook</span> with Phoebe</h1>
<p class="sub">A forward deployed engineer works at the customer: finds the real problem, builds something in weeks, and leaves it running. Take one project from a vague request on day 1 to the handover on day 30. Then practise telling the story in an interview.</p>
<div class="stats-row"><div class="stat"><b data-count="6">6</b><span>sessions</span></div><div class="stat"><b data-count="1">1</b><span>AWS lab</span></div><div class="stat"><b data-count="6">6</b><span>Python drills</span></div><div class="stat"><b data-count="4">4</b><span>mock interview rounds</span></div></div>
</div></header>
<main class="wrap">
<section class="section"><div class="paths" style="margin-top:0"><h2>The six sessions 🎯</h2>
<p class="plede">You are the engineer at <strong>Brackenhall Clinics</strong>, a constructed group of four clinics. The operations manager wants AI to read letters, because patients wait too long. Each session takes 45 minutes: 15 of ideas, a 25-minute drill and a short quiz. You need basic Python. You need an AWS account only for the lab.</p></div>
<div class="course-grid">
{cards}</div>
<div class="diff-legend"><span><i style="background:{G}"></i>foundations</span><span><i style="background:{Y}"></i>core</span><span><i style="background:{O}"></i>stretch</span><span><i style="background:{R}"></i>capstone</span></div></section>
<section class="section"><div class="paths"><h2>Choose your path 🗺️</h2><p class="plede">New to this? Go in order. Short of time? Choose the row that fits.</p>
{path("🧭 The whole project",[1,2,3,4,5,6],"in order, with the lab after 5 and the mock interviews at the end")}
{path("🎤 An interview next week",[1,2,4,6],"breakdown, trade-offs, the angry customer, then the mock interview day")}
{path("🏁 A project that starts on Monday",[1,2,3],"the problem, the plan, the access")}
{path("🚪 A project that is ending",[5,4],"handover first, then what to do when it breaks")}
</div></section>
<section class="section"><div class="paths" style="margin-top:0"><h2>Your passport 🎫</h2><p class="plede">Answer all three quiz questions in a session to stamp it. Stamps are saved in this browser only.</p></div><div class="pp-strip"></div></section>
<section class="section"><div class="not-this"><h3>Looking for something else? 🧭</h3><table class="clean">
<tr><th>If you want to</th><th>Go here</th></tr>
<tr><td>Prepare the first meeting, question by question</td><td>{lk("learn-asking-right-questions-as-ai-with-phoebe","Asking the Right Questions as an AI Developer")}</td></tr>
<tr><td>Find out who really decides, and what they fear</td><td>{lk("learn-stakeholder-management-with-phoebe","Stakeholder Management")}</td></tr>
<tr><td>Write requirements and acceptance tests</td><td>{lk("learn-requirements-specs-with-phoebe","Requirements and Specs")}</td></tr>
<tr><td>Build an AI assistant on AWS</td><td>{lk("learn-aws-genai-with-phoebe","Production GenAI on Bedrock")}</td></tr>
<tr><td>Practise SQL, statistics and a story bank</td><td>{lk("learn-interview-prep-with-phoebe","Interview Prep")}</td></tr></table></div></section>
<section class="section"><div class="paths" style="margin-top:0"><h2>What is real here 🧾</h2></div><table class="clean">
<tr><th>What</th><th>Status</th></tr>
<tr><td>What companies ask for</td><td><strong>Read in 46 job postings</strong> of OpenAI, AWS and Anthropic on 25 December 2026. A rough count, and 31 of them are from OpenAI</td></tr>
<tr><td>Interview rounds and times</td><td><strong>From three unofficial guides</strong> that do not agree with each other. Ask the recruiter</td></tr>
<tr><td>Brackenhall Clinics and all other customers</td><td><strong>Constructed</strong> for teaching. No real clinic or patient, and nothing here is medical or legal advice</td></tr>
<tr><td>The numbers that you calculate</td><td><strong>Really computed</strong> from that data. Every drill comes with tests and a worked answer</td></tr>
<tr><td>The AWS lab</td><td><strong>Tested on a local imitation of AWS.</strong> It has not been deployed to a real account yet. AWS facts were read on AWS's own pages in December 2026</td></tr>
<tr><td>A certificate</td><td><strong>There is none, and no exam.</strong> This is not a product of AWS or of any company named here</td></tr></table></section>
<section class="section mm-section"><h2>The knowledge map 🧠</h2><p class="mm-lede">Point at a session to highlight its ideas. Click any box to go there.</p><div class="mm-wrap"><div id="mindmap"></div></div></section>
<footer class="pagefoot"><span>{SLUG} · by Phoebe Fu</span><span>📚 <a href="{base}learn-with-phoebe/">Learn with Phoebe ↗</a></span></footer>
</main>
<script>window.MINDMAP_DATA = {json.dumps(mm)};</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js{V}"></script>
</body>
</html>
'''
(ROOT/"index.html").write_text(html); print("index")
