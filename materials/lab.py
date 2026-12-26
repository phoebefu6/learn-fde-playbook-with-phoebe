"""The AWS lab guide. Uses the session page frame, with the session parts taken out."""
import re
import pagelib
from pagelib import *
code = lambda label, c: f'<div class="prompt-box good"><span class="label">★ {label}</span>{esc(c)}</div>'
f1 = fig("la", 360, "The customer owns the account. In it are three roles. The engineer may use the guest role, which can start a deployment. CloudFormation uses the deploy role to build the app. The app uses the importer role to read files and save letters.",
 "three roles, all made by the customer, and none of them can do everything",
 f'<rect x="206" y="40" width="650" height="280" rx="16" fill="{C["paper"]}" stroke-dasharray="7 6"/>'+R(30,86,130,64)+R(30,226,130,64)+R(230,86,170,64,C["soft"])+R(450,86,170,64,C["soft"])+R(670,86,160,64,C["soft"])+R(230,226,170,64,"#FFFFFF")+R(450,226,170,64,C["warm"])+R(670,226,160,64)
 +A("la","M164 118 L225 118")+A("la","M404 118 L445 118")+A("la","M535 154 L535 221")+A("la","M164 258 L225 258")+A("la","M404 258 L445 258")+A("la","M624 258 L665 258")+A("la","M700 154 L610 221",True),
 T("laA",222,66,"THE CUSTOMER'S ACCOUNT")+T("laH",46,114,"Engineer")+T("laS",46,134,"for one hour")+T("laH",246,114,"Guest role")+T("laS",246,134,"starts a deployment")+T("laH",466,114,"Deploy role")+T("laS",466,134,"builds this app only")+T("laH",686,114,"Importer role")+T("laS",686,134,"used by the app")
 +T("laH",46,254,"Customer")+T("laS",46,274,"copies the files")+T("laH",246,254,"Letters bucket")+T("laS",246,274,"files in incoming/")+T("laH",466,254,"Importer")+T("laS",466,274,"your session 3 code")+T("laH",686,254,"Table")+T("laS",686,274,"one row per letter")
 +T("laS",30,346,"The engineer never touches a letter. No arrow leads from the engineer to the bucket or to the table."))
PASS = '''              - Sid: UseTheDeployRole
                Effect: Allow
                Action: iam:PassRole
                Resource: !GetAtt DeployRole.Arn
                Condition: { StringEquals: { "iam:PassedToService": cloudformation.amazonaws.com } }'''
LOGS = '''              - Sid: ReadTheAppLog
                Effect: Allow
                Action: logs:FilterLogEvents
                Resource: !Sub "arn:${AWS::Partition}:logs:${AWS::Region}:${AWS::AccountId}:log-group:/brackenhall-letters/importer:*"'''
ACCESS = 'aws cloudformation deploy --stack-name brackenhall-access \\\n  --template-file customer/access.yaml --capabilities CAPABILITY_NAMED_IAM'
SIGNIN = "aws --version\naws login\naws sts get-caller-identity"
COUNT = 'aws dynamodb scan --table-name brackenhall-letters --select COUNT --query Count'
who = lambda w: f'<span class="chip audience">{w}</span> '
CU, EN = who("Customer window"), who("Engineer window")
desc = "Play both sides on your own AWS account: the customer who gives access, and the engineer who deploys, repairs, hands over and leaves. About 90 minutes, and one short visit the next day."
body = intro("In session 3 you asked for little access. In session 5 you wrote a handover page. Here you do both on a real account, and you play both people. As the customer, you decide who may do what. As the engineer, you get refused, and you ask politely for exactly one thing.",
 "An app that you deployed as a guest, a handover page that has been used once, and an account in which the engineer can do nothing any more.")
body += sec("prepare","Before the lab","Prepare your account","",f'''<p class="lede">If you did the lab in {lk("learn-aws-serverless-with-phoebe","Serverless and Event-Driven Apps")}, use the same account. If not, do its section "Prepare your account" first. Plan about 90 minutes, and 20 on the next day. This guide has not been timed yet.</p>
<div class="callout tip"><p><strong>Which AWS sign-up do you have?</strong> This lab uses the region <code>us-east-1</code>. AWS now has two ways to sign up, and the simple one, &quot;Sign up for AWS (new)&quot;, does not offer this region. For a new account, choose <a href="https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html">Sign up for AWS (advanced) ↗</a>. If you already have the simple one, you can <a href="https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html">activate the advanced features ↗</a>. But this needs the Paid plan, and it removes your spend limit, so set a budget alert first. Or write the name of your own region in the commands, in place of <code>us-east-1</code>, and also in <code>guest.sh</code>. Nobody has tested that yet.</p></div>
{card("live","1. What it costs",2,tbl(("Part","Price","This lab"),[("Lambda","The first million requests a month are free","Nothing"),("DynamoDB","Less than $1 for a million writes","Far below one cent"),("Logs","The first 5 GB a month are free","Nothing"),("S3","Paid for each request and each GB","Look at the S3 price page. You store a few small files")])+"<p>Read on AWS's pages in December 2026, for US East (N. Virginia). No AI model is used. Check that your budget alert is still there.</p>"," open")}
{card("live","2. Your tools",1,"<p>You need the AWS CLI, version 2.32 or later. The app is in the <code>lab</code> folder. Use your own user, not root.</p>"+code("Check, and sign in",SIGNIN))}
{card("live","3. Two windows",1,"<p>Open two terminal windows, and go to the <code>lab</code> folder in both. One is the customer. The other will be the engineer. Give them different colours or titles, because the whole lab depends on knowing who you are.</p>")}
{card("self","What is different in real life",2,"<p>There would be two accounts, owned by two companies. In <code>customer/access.yaml</code>, the line <code>Principal</code> would contain the number of the engineer's company, not your own.</p><p>The <strong>external ID</strong> in the same file would be made by the engineer's company, a different one for each customer. AWS says that it is not a secret. Here you practise the same steps with one account.</p>")}''')
body += sec("letin","Step 1","Let yourself in","",'<p class="lede">You are the customer. Read the file before you sign it. Real customers do.</p>'+f1+'<div class="steps">'
 +step(CU+"<strong>Read <code>customer/access.yaml</code>.</strong> Find the three roles. Which one can create new roles? Which one can read a letter?")
 +step(CU+"<strong>Create the access.</strong>","★ In the lab folder","export AWS_DEFAULT_REGION=us-east-1\n"+ACCESS)
 +step(EN+"<strong>Become the engineer.</strong> The last line on the screen should contain <code>assumed-role/brackenhall-guest/engineer</code>. After one hour, run it again.","★ In the other window","source guest.sh")
 +step(EN+"<strong>Look around, and be refused.</strong> Try to list the buckets in the account. You should get an error. Read who you are in it, and what you were not allowed to do.","★ Not your business","aws s3 ls")
 +'</div>'+tip("The answers.","No role here can create roles, so nobody can use one to give themselves more access. Only the importer role can read letters. The engineer writes the importer's code, so remember session 3: whoever changes the code can reach the data."))
body += sec("deploy","Step 2","Deploy as a guest","",'<p class="lede">The first try will fail. That is planned. You are looking for the one missing permission.</p><div class="steps">'
 +step(EN+"<strong>Try to deploy.</strong> The error names an action and a resource. Write both down.","★ In the lab folder","bash deploy.sh")
 +step(EN+"<strong>Ask for it.</strong> Write one sentence to the customer: which action, on what, and why you need it. Do not ask for more.")
 +step(CU+"<strong>Would you say yes?</strong> Decide, then add a statement below the marked line in <code>customer/access.yaml</code>. Try to write it yourself before you open the answer. Then create the access again with the same command.","★ The same command as before",ACCESS)
 +step(EN+"<strong>Deploy again.</strong> A new permission can take a few seconds to work. If the stack failed halfway, look at its events in the CloudFormation console, and at the box below.","★ Again","bash deploy.sh")
 +'</div>'+card("self","The statement for step 2",2,"<p>The guest may hand over one role, to one service. Copy the spaces too.</p>"+code("In customer/access.yaml",PASS))
 +card("self","If the deployment fails halfway",3,"<p>Read the first red event, not the last one. The deploy role may lack a permission that this guide does not know about: it was tested on an imitation of AWS, not on a real account. If so, it is a real refusal. Handle it in the same way: one action, one resource, one reason.</p><p>After a failed first deployment, the stack is in the state <code>ROLLBACK_COMPLETE</code>. The customer has to delete it before you can try again.</p>"+code("Customer window","aws cloudformation delete-stack --stack-name brackenhall-letters\naws cloudformation wait stack-delete-complete --stack-name brackenhall-letters")))
body += sec("use","Step 3","The first letters, and a surprise","",'<p class="lede">The files belong to the customer, so the customer copies them. All letters are invented.</p><div class="steps">'
 +step(CU+"<strong>Copy Monday's file, and count the letters.</strong> Wait a few seconds between the two. You should get 26.","★ In the lab folder",'ACCOUNT=$(aws sts get-caller-identity --query Account --output text)\naws s3 cp letters/monday.csv "s3://brackenhall-letters-$ACCOUNT/incoming/"\n'+COUNT)
 +step(CU+"<strong>Copy the same file again, and count again.</strong> Still 26? Then your import is safe to run twice. AWS says that an event can sometimes arrive more than once, so you need this.")
 +step(CU+"<strong>Copy <code>letters/thursday.csv</code>, and count.</strong> Nothing changes. As the customer, tell the engineer what you see, in the words of a front desk.",'★ Thursday','aws s3 cp letters/thursday.csv "s3://brackenhall-letters-$ACCOUNT/incoming/"\n'+COUNT)
 +step(EN+"<strong>Look into the log.</strong> You are refused again. Ask for exactly what is missing, and let the customer add it.","★ The log of the app","aws logs filter-log-events --log-group-name /brackenhall-letters/importer \\\n  --query 'events[].message' --output text")
 +step(EN+"<strong>Find the cause, and repair it.</strong> The log says why the file was refused, and shows its first line. Change one line in <code>app/importer/app.py</code>, and deploy again.","★ After the change","bash deploy.sh")
 +step(CU+"<strong>Copy Thursday's file again, and count.</strong> You should get 38. Three letters from Monday also have newer details now.")
 +'</div>'+card("self","The statement for step 4, and the repair",2,code("In customer/access.yaml",LOGS)+"<p>Reading the log is safe here only because the app never writes anything from a letter into it. In <code>app.py</code>, the old system has a new name for the patient number:</p>"+code("In app/importer/app.py",'"patient": ["patient no", "person no"],')))
body += sec("handover","Step 4","Hand it over","",'<p class="lede">Fill in <code>HANDOVER.md</code>. One page. Then stop, and come back tomorrow.</p><div class="steps">'
 +step("<strong>Write the page.</strong> Put in the real commands. What does a good log line look like? What do you do when a file is refused?")
 +step("<strong>Tomorrow, use only the page.</strong> Do not open this guide or the code. Copy <code>letters/friday.csv</code>, find out if it worked, and write down each moment when the page did not help you. You should have 41 letters. Even better: give the page to a friend, and say nothing while they try.")
 +step("<strong>Repair the page.</strong> Not the friend.")+'</div>')
body += sec("leave","Step 5","Leave","",'<p class="lede">Your last day. The customer takes your access away, and checks that nothing stops.</p><div class="steps">'
 +step(CU+"<strong>Remove the guest.</strong> One word in the settings, and the role is deleted.","★ In the lab folder",ACCESS+' \\\n  --parameter-overrides GuestAccess=no')
 +step(EN+"<strong>Try the door.</strong> First run the log command from step 3, while your old hour may still be running. Then run <code>source guest.sh</code> again. Write down what you see. It should say that this window is you, the customer.")
 +step(CU+"<strong>Does the app still work?</strong> Copy Friday's file again, and look for a new line in the log. The app has its own role, so it does not need you.","★ Without the engineer",'aws s3 cp letters/friday.csv "s3://brackenhall-letters-$ACCOUNT/incoming/"\naws logs tail /brackenhall-letters/importer --since 10m')
 +step(CU+"<strong>Can the customer change it without you?</strong> Change a comment in <code>app.py</code>, and run <code>bash deploy.sh</code> in this window. If this works, you have really handed it over.")
 +'</div>')
body += sec("remove","Step 6","Remove everything","",'<p class="lede">In the customer window. This deletes the practice letters too, and it cannot be undone. The order matters: CloudFormation needs the deploy role to remove the app, so the access goes last.</p><div class="steps">'
 +step("<strong>Empty the two buckets.</strong> Check the two names before you run the lines that delete.","★ The names first",'echo "brackenhall-letters-$ACCOUNT  brackenhall-code-$ACCOUNT"\naws s3 rm "s3://brackenhall-letters-$ACCOUNT" --recursive\naws s3 rm "s3://brackenhall-code-$ACCOUNT" --recursive')
 +step("<strong>Delete the app, and wait.</strong>","★ The app",'aws cloudformation delete-stack --stack-name brackenhall-letters\naws cloudformation wait stack-delete-complete --stack-name brackenhall-letters')
 +step("<strong>Delete the access.</strong>","★ The access",'aws cloudformation delete-stack --stack-name brackenhall-access\naws cloudformation wait stack-delete-complete --stack-name brackenhall-access')
 +step("<strong>Check that both are gone.</strong> AWS should answer twice that the stack does not exist. Look at Billing again tomorrow, because costs appear with a delay.","★ Check",'aws cloudformation describe-stacks --stack-name brackenhall-letters\naws cloudformation describe-stacks --stack-name brackenhall-access')
 +'</div>'+card("live","Write it down for an interview",10,"<ol><li>What were you refused, and what exactly did you ask for?</li><li>What could you still reach through the code, although your own role could not?</li><li>What was missing on your handover page?</li><li>What happened in the engineer's window after the role was deleted?</li></ol><p>Leave out your account number.</p>"))
body += sec("official","Sources covered","What this lab uses, and where it came from","",'<div class="covered">'+"".join(cov(*s) for s in [
 (1,"AWS IAM guide: access for third parties","The outside company makes the external ID, one for each customer, and AWS does not treat it as a secret; read 2026-12-25"),
 (1,"AWS CloudFormation guide: service role","CloudFormation keeps using the role that built a stack, also to delete it. Whoever may work on the stack uses this role too; read 2026-12-25"),
 (1,"Amazon S3 guide: event notifications","Delivered at least once, and sometimes twice or in another order; read 2026-12-25"),
 (1,"AWS price and Free Tier pages","Lambda, DynamoDB and S3 are on both plans; read 2026-12-25. The price of an S3 request was not checked"),
 (1,"The app in the lab folder","Checked with AWS's template checker, and tested on a local imitation of AWS. It has not been deployed to a real account yet"),
 (0,"What happens to open sessions when a role is deleted","AWS's page about deleting roles does not say. You find out in step 5"),
 (1,"Brackenhall Clinics","Constructed example. Never use real letters")])+'</div>')
body += '<div class="callout next"><span class="nx-pill">Next</span><p>Session 6, <a href="06-tell-the-story.html">Tell the story</a>. You now have a refusal, a repair and a handover to talk about, all on a real account.</p></div>'
def frame(page, h1, sub, body, chips, label, time, back, scripts=()):
    """A page outside the six sessions, in the same frame."""
    pagelib.PAGES.append(page)
    shell(7, h1, sub, body[0], chips, "x", body[1], scripts=scripts)
    pagelib.PAGES.pop()
    p = ROOT/"courses"/page[0]; h = p.read_text()
    for a, b in [("Session 7 · ", ""), ("Session 7 of 6", label), ('<span class="chip time">45 min</span>', f'<span class="chip time">{time}</span>'), (f'<a href="{PAGES[5][0]}">← Prev: {PAGES[5][1]}</a>', back[0]), (f'<a href="{MOCK[0]}">Next: {MOCK[1]} →</a>', back[1])]:
        assert a in h, a
        h = h.replace(a, b)
    h, k = re.subn(r'<div class="agenda">.*?</div>\n', "", h, count=1, flags=re.S); assert k
    p.write_text(h.replace(f'<script src="../assets/timer.js{V}"></script>\n', ""))
to = lambda n, t: f'<a href="{PAGES[n-1][0]}">{t}</a>'
if __name__ in ("__main__", "<run_path>"):
    frame(LAB, 'AWS lab: <span class="accent">work as a guest</span>', "You are the customer who gives access, and the engineer who gets it. Deploy with little, repair what breaks, hand it over, and leave.", (desc, body), LEVEL+'<span class="chip audience">Needs your own AWS account</span>', "AWS lab", "About 2 hours", (to(5, "← Prev: Leave it running"), to(6, "Next: Tell the story →")))
