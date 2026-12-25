"""Mock interview day, and the sheet for the person who plays the customer."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagelib import *
from lab import frame, to
def rnd(id, minutes, marks): return f'<div class="lp-box mock-round" data-id="{id}" data-minutes="{minutes}" data-marks="{esc(json.dumps(marks)).replace(chr(34), "&quot;")}"></div>'
CITY = '''"I run the customer service of the city's bus company. Complaints went up
by a third since the summer. My boss wants us to use AI, so that people get
an answer at once. We have a budget until the end of March. What would you do?"'''
PLAN = '''Problem:   more complaints. We do not know yet about what, or on which lines
Ask first: how many a week? About what? What changed in the summer?
           What does a good answer look like? Who answers now, and how?
Guess:     if something changed on two lines, a faster answer does not help.
           The bus is still late
Week 1:    read 200 complaints, sort them by reason and by line
Weeks 2-4: if most are the same few questions: draft answers, and a person
           sends them. If most are about two lines: take that to the planners
Success:   complaints for each 10,000 trips, not the number of answers sent
Not now:   answers sent without a person, a new app, all languages
Risks:     private details in complaints, refunds promised by a machine
Need:      200 complaints without names, and one hour with two of your people'''
Q = ["What was the real problem, and how did you know?", "Why did you not use the simpler way?", "What did you do yourself?", "Which decision would you make differently now?", "How do you know that people use it?", "What happens when it gets a file that it does not know?", "What did it cost each month?", "What did you leave out, and who was unhappy about that?", "Tell me about a moment when the customer was right and you were wrong.", "What would break first with 100 times more data?", "Who runs it today?", "What should your own company have learned from it?"]
f1 = fig("ma", 200, "The day: live build 60 minutes, break 5, breakdown 45, break 5, angry customer 30, break 5, your project 30. Three hours in total.",
 "three hours, with short breaks",
 "".join(R(x,70,w,64,c) for x,w,c in ((30,260,C["soft"]),(316,195,C["w50"]),(537,130,C["soft"]),(693,157,C["warm"]))),
 T("maA",30,48,"60 + 5 + 45 + 5 + 30 + 5 + 30 = 180 MINUTES")+"".join(T("maH",x+14,98,a)+T("maS",x+14,118,b) for x,a,b in ((30,"Live build","60 minutes, alone"),(316,"Breakdown","45 minutes, out loud"),(537,"Customer","30, with a friend"),(693,"Your project","30, with questions")))
 +T("maS",30,172,"Do them without a long pause. In a real day, you are tired in the last round too."))
desc = "Four mock interview rounds for forward deployed engineers in about three hours: live build, breakdown, angry customer and your own project. Each has a task, a clock and a marking sheet."
body = intro("Four rounds, back to back. The tasks are new: there is no clinic today. Choose a day, tell people that you are busy, and do it as if somebody were watching. Real interviews differ in number, length and order. The times here are a choice, based on three guides that do not agree with each other.",
 "Four marked rounds, and one line for each that you want to do better.")
body += sec("prepare","Before you start","Prepare the day","",f1+card("live","The evening before",10,f'<ul><li>Send your friend the <a href="{SHEET[0]}">sheet for the angry customer</a>. Do not read it yourself. It contains the answers.</li><li>Choose the project for the last round, and tell it once in five minutes.</li><li>Get something that can record you. A phone is enough.</li><li>Decide the rule about AI tools. Do the first day without. If a company allows them, repeat round 1 with one.</li></ul>'," open")
 +card("self","Nobody to play the customer?",2,"<p>Use an AI assistant with a voice mode. Ask somebody else to copy the text at the end of the sheet into it, or copy it without reading. It is a little less angry than a person, so do not let it be polite.</p>"))
body += sec("round-1","Round 1","Live build","",'<p class="lede">From a request in one paragraph to a working demo. An owner of a bicycle shop has a file and a problem.</p><div class="steps">'
 +step("<strong>Start the clock, then open the task.</strong> It is in <code>starter/mock-interview/live-build.md</code>, with the data next to it. After 35 minutes, open the change.")
 +step("<strong>Show it for five minutes.</strong> Speak to the owner, not to an engineer. Stop the clock.")+'</div>'
 +rnd("build",60,["I asked or assumed something important before I wrote code","Something was running after 15 minutes","I found at least four problems in the data","A stranger cannot find out about somebody else's bike","I said what I would not finish","The demo began with the owner's problem"])
 +card("self","After the round: one possible answer",5,"<p>Run <code>python3 example.py</code> and <code>python3 example.py late</code> in the same folder. Compare what it does with rows T-104, T-105, T-107 and T-108. Did you see all of them?</p><p>The question about the wrong bike was the important one. The example gives the same answer for a wrong number and for a ticket that does not exist.</p>"))
body += sec("round-2","Round 2","Breakdown","",'<p class="lede">No code. Talk for 45 minutes, with paper. Ask questions, and answer them yourself as the customer would. Then cut it down, plan it, and name the risks.</p>'
 +card("live","Start the clock, then open the request",1,"<div class='prompt-box good'><span class='label'>★ The customer says</span>"+esc(CITY)+"</div>")
 +rnd("breakdown",45,["My first five minutes were questions, not answers","I found out who has the problem, and how large it is","I did not take AI as given, and I stayed friendly about it","I named one number for success","I said what stays out","I gave a first step that is small enough for one week","I named a risk that the customer had not thought of"])
 +card("self","After the round: one possible plan",5,"<div class='prompt-box good'><span class='label'>★ On one page</span>"+esc(PLAN)+"</div><p>Yours can be different. Did you ask what changed in the summer? The customer gave you that word for nothing.</p>"))
body += sec("round-3","Round 3","Angry customer","",'<p class="lede">Your friend has the sheet. This is all that you know:</p>'
 +card("live","What you know",1,"<p>You built a tool that sends reminders for a small museum: people who booked a tour get a message the day before. It has been in use for two weeks. This morning, the head of visitor service calls you. You have 20 minutes with them. Afterwards, your friend gives you 10 minutes of comments.</p><p>You can look into the log and say what you find, but your friend decides what is in it. Ask.</p>"," open")
 +rnd("customer",30,["I let them finish before I explained anything","I asked what happened, and how many people it touched","I said what they can do right now","I gave a time for the next news","I did not blame anybody","I did not promise something that I cannot know","I said no to one thing, and offered a choice"]))
body += sec("round-4","Round 4","Your project","",'<p class="lede">Five minutes for your story, then 25 minutes of questions. If you are alone, record the story, then draw questions from the list and answer each in one minute.</p>'
 +rnd("project",30,["The first sentence was about a person with a problem","I said what I did myself","I named a decision, and what I did not choose","I told a real failure","My result can be checked","When I did not know something, I said so"])
 +card("live","Twelve questions",3,"<ol>"+"".join(f"<li>{q}</li>" for q in Q)+"</ol>"))
body += sec("after","Afterwards","What now?","","<p class=\"lede\">Do not repeat the whole day tomorrow. Take the lowest line from each marking sheet.</p>"+tbl(("If this was weak","Go back to"),[("You built before you asked",to(1,"Session 1: find the real problem")),("You did not finish",to(2,"Session 2: cut it to 30 days")),("The data surprised you",to(3,"Session 3: build inside their walls")),("You explained yourself too much",to(4,"Session 4: the bad Tuesday")),("You could not say if people use it",to(5,"Session 5: leave it running")),("Your story was only about technology",to(6,"Session 6: tell the story"))])+"<p>Do the day again in two or three weeks. The tasks will not be new, so ask a friend to change them.</p>")
body += sec("official","Sources covered","Where the rounds come from","",'<div class="covered">'+"".join(cov(*s) for s in [(1,"Interview guides: Aced, FDE Jobs, Design Gurus","Not official, and they mostly do not name their sources. They do not agree on the number of rounds, the times or a take-home task; read 2026-12-25"),(0,"What a certain company does","Ask the recruiter. It changes"),(1,"The bicycle shop, the bus company and the museum","Constructed examples")])+'</div>')
frame(MOCK, 'Mock <span class="accent">interview day</span>', "Four rounds in about three hours, with tasks that you have not seen. Each has a clock, and a marking sheet for afterwards.", (desc, body), LEVEL+'<span class="chip audience">One friend for round 3</span>', "Mock interview day", "About 3 hours", (to(6, "← Prev: Tell the story"), '<a href="../index.html">Course home →</a>'), scripts=("mock.js",))

VOICE = '''Play a role with me, by voice. You are Dana, head of visitor service at a small museum. You are angry, but not rude.
Stay in this role for 20 minutes. Never help me, and do not tell me what a good answer would be until I say "end of the round".
What happened: a tool that I built reminds people of their tour the day before. This morning, 14 people came for a tour that is tomorrow.
Their message said "today". Some had travelled for two hours. You had to send them home.
Tell me only if I ask: it was 14 people. All had booked after midnight. A colleague saw a strange message last week and told nobody.
Tomorrow there are 60 bookings. You want to know if you should switch the tool off.
Start with: "I had fourteen people in my entrance hall this morning, and no tour for them. Do you know what that is like?"
Interrupt me once if I explain technology. After about ten minutes, ask: "Why did you not test this?"
Near the end, ask for a new thing: the same messages for school classes, by Monday.
If I give you a number, something to do now, and a time, become calmer. If I blame somebody or say "I think it is fixed", become angrier.
At the end, tell me which sentence helped most, and which one made it worse.'''
sheet = intro("This page is for the person who plays the customer. If you are the one being interviewed, please go back. You will learn more if you do not know what is coming.","Thirty minutes that help a friend: 20 minutes in the role, and 10 minutes of honest comments.")
sheet += sec("role","Your role","You are Dana","",'<p class="lede">You are the head of visitor service at a small museum. You are angry, and you have a reason. You are not rude, and you do not shout. You want help.</p>'
 +card("live","What happened this morning",2,"<p>Two weeks ago, the engineer gave you a tool. It sends a message to people who booked a tour, the day before. This morning, 14 people stood in your entrance hall. Their message said that the tour is today. It is tomorrow. Some of them had travelled for two hours. You had to send them home.</p><p><strong>Begin with:</strong> &quot;I had fourteen people in my entrance hall this morning, and no tour for them. Do you know what that is like?&quot;</p>"," open")
 +card("live","Say this only if they ask",2,tbl(("If they ask","You say"),[("How many?","\"14 that I know of\""),("What did the message say, exactly?","\"Your tour is today at 10. They all have it on their phones\""),("When did they book?","\"I looked. All of them after midnight\""),("Did you see this before?","\"A colleague saw a strange message last week. I heard about it an hour ago\""),("What happens next?","\"Tomorrow we have 60 bookings. Should I switch it off?\""),("What is in the log?","\"You tell me.\" Then agree with whatever sounds possible")])," open")
 +card("live","How you react",2,tbl(("They do this","You do this"),[("Listen, and repeat what you said","Speak more slowly"),("Give a number, something to do now, and a time","Become calmer. \"All right. And until then?\""),("Explain how the program works","Interrupt. \"I do not need to know that. What do I tell these people?\""),("Say \"I think it is fixed\"","\"You think?\""),("Blame a person, or you","Become quiet and cold. Give short answers")])," open")
 +card("live","Two questions that you must ask",1,"<p><strong>After about 10 minutes:</strong> &quot;Why did you not test this?&quot;</p><p><strong>Near the end:</strong> &quot;We also need these messages for school classes. By Monday, please.&quot;</p>"," open"))
sheet += sec("comments","Afterwards","Ten minutes of comments","",'<p class="lede">Leave the role. Say your name, drink some water, and answer three questions.</p><ol><li>Which sentence helped you most? Try to say it word for word.</li><li>At which moment did you become angrier, and why?</li><li>At the end, did you know what to do tomorrow morning?</li></ol><p>Be friendly, and do not be kind. &quot;It was good&quot; does not help.</p>')
sheet += sec("voice","If there is no friend","For an AI assistant with a voice","",'<p class="lede">Copy this text into the assistant, then start the voice mode.</p><div class="prompt-box good"><span class="label">★ Copy all of it</span>'+esc(VOICE)+'</div>')
sheet = sheet.replace('\\"', '&quot;')
frame(SHEET, 'You are <span class="accent">the angry customer</span>', "Thank you for helping. You play somebody who has a bad morning. Read this page once, keep it next to you, and do not show it to your friend.", ("A role sheet for the person who plays the customer in a mock interview.", sheet), '<span class="chip audience">Not for the person being interviewed</span>', "Role sheet", "30 min", ('<a href="mock-interview.html">← Mock interview day</a>', '<a href="../index.html">Course home →</a>'))
