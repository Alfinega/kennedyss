#!/usr/bin/env python3
"""Builds the 8 pages, sitemap.xml, robots.txt and llms.txt. Run from the repo root: python3 tools/build.py
Edit the text here, never in the generated .html files. When the school's own domain is ready, change BASE and run again.
Every fact is listed with its source in brain/FACTS.md. Do not add a fact that is not there."""
import html, json, re, datetime
BASE = "https://kennedyss.dev.alfinega.com"
SCHOOL = "Kennedy Secondary School"
MAIL = "kennedysecondaryschool97@gmail.com"
WA = "https://wa.me/256701576101"
WAQ = WA + "?text=Hello%20Kennedy%20Secondary%20School%2C%20I%20would%20like%20to%20ask%20about%20admission."
SOC = [("Facebook", "https://www.facebook.com/KssEntebbe/"), ("Instagram", "https://www.instagram.com/kennedysecondaryschool/"),
       ("TikTok", "https://www.tiktok.com/@kennedy.secondary.school"), ("YouTube", "https://www.youtube.com/@Kennedy.Sec.School")]
NAV = [("index", "Home"), ("about", "About"), ("academics", "Academics"), ("student-life", "Student life"),
       ("admissions", "Admissions"), ("news", "News"), ("gallery", "Gallery"), ("contact", "Contact")]
PH = {  # file: (width, height, caption, video)
 "students-uniform": (1548, 454, "Students in the Kennedy uniform", ""),
 "flock-lawn": (1280, 580, "Shepherd&rsquo;s Flock Choir performing Mpanirira", "dl-V7-sqx8A"),
 "flock-garden": (1280, 680, "Shepherd&rsquo;s Flock Choir performing Oweweera", "bQKgTzR9yaA"),
 "flock-yellow": (1280, 426, "Shepherd&rsquo;s Flock Choir performing Babiziika", "XLvk-Iicgcc"),
 "choir-nansana": (1280, 720, "Stream of Life Choir at Worship House, Nansana", "qukXyEnc3mM"),
 "choir-stage-lights": (1280, 720, "Stream of Life Choir performing Gwe Katonda", "bnGb0mIdSVM"),
 "choir-makindye-church": (1115, 370, "Stream of Life Choir singing at Makindye SDA Church", "TBcRHfaeo6w"),
 "choir-nzijukira": (1280, 626, "Stream of Life Choir in the Nzijukira video", "ATQn8N4Sc8c"),
 "choir-ggangu-smiles": (1010, 336, "Stream of Life Choir performing Onvirideyo at Ggangu SDA Church", "iNUIKrv8dzs"),
 "choir-ggangu-soloist": (1010, 336, "Stream of Life Choir performing Gwe Katonda at Ggangu SDA Church", "nISBWl_eOQ8"),
 "choir-one-voice-run": (1280, 580, "Stream of Life Choir at the One Voice 27 Run", "g5g-TuxUmZs"),
 "choir-navy-dresses": (850, 630, "Stream of Life Choir filming Nkwagale Onkoowe", "CrcuXAqLN64"),
 "choir-open-stage": (1280, 650, "Stream of Life Choir performing Onvirideyo", "bPM_Su9ZpYE"),
 "choir-batujoze": (1280, 600, "Stream of Life Choir performing Batujoze", "xszTZebelV4"),
 "choir-outdoors": (1280, 720, "Stream of Life Choir performing Asukka Nze outdoors", "8UVCCeLguHw"),
 "choir-pearl-junior": (1280, 620, "Stream of Life Choir at Pearl Junior School, Mbalala", "6or4y1aMsmw"),
 "choir-masajja-church": (1055, 600, "Stream of Life Choir at Masajja SDA Church", "eXX2ezhEht8")}


def img(f, alt=None, lazy=True):
    w, h, c, _ = PH[f]
    return f'<img src="images/photos/{f}.webp" alt="{alt or c}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} />'

def fig(f): return f'<figure class="ph">{img(f)}<figcaption>{PH[f][2]}</figcaption></figure>'

def vids(items):
    o = '<div class="vids">'
    for y, title, f in items:
        o += (f'<figure><button type="button" class="vid" data-yt="{y}" data-title="{title}" aria-label="Play video: {title}">{img(f, " ").replace(chr(34)+" "+chr(34), chr(34)*2)}<span>Play</span></button>'
              f'<figcaption>{title}<small><a href="https://www.youtube.com/watch?v={y}" target="_blank" rel="noopener">Open on YouTube</a></small></figcaption></figure>')
    return o + "</div>"

def rows(items, cls="rows"): return f'<ul class="{cls}">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items) + "</ul>"
def tags(s): return '<ul class="tags">' + "".join(f"<li>{x.strip()}</li>" for x in s.split(",")) + "</ul>"
def faq(items): return '<div class="faq">' + "".join(f'<details{" open" if i == 0 else ""}><summary><h3>{q}</h3></summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + "</div>"
def head(t, l, crumb, ph, pos="center"): return f'<section class="pagehead dark" style="--ph:url(../images/photos/{ph}.webp);--pos:{pos}"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {crumb}</p><h1>{t}</h1><p class="lead">{l}</p></div></section>'

def field(i, label, typ="text", need="", extra="", full=False):
    opt = "" if need else ' <span class="hint">(optional)</span>'
    a = f'id="{i}" name="{i}" aria-describedby="{i}-e"' + (f' required data-need="{need}"' if need else "") + (" " + extra if extra else "")
    if isinstance(typ, list): c = f'<select {a}><option value="">Choose one</option>' + "".join(f"<option>{x}</option>" for x in typ) + "</select>"
    elif typ == "area": c = f"<textarea {a}></textarea>"
    else: c = f'<input type="{typ}" {a} />'
    return f'<div{" class=full" if full else ""}><label for="{i}">{label}{opt}</label>{c}<span class="err" id="{i}-e" role="alert"></span></div>'

SEND = ('<div class="full"><p class="hint">Your details open as a ready-written message to the school. Nothing is stored on this website.</p>'
        '<div class="acts"><button class="btn btn-g" type="submit" value="wa">Send on WhatsApp</button><button class="btn btn-o" type="submit" value="email">Send by email</button></div>'
        '<p class="status" role="status" style="margin-top:18px"></p></div>')
CLASSES = ["Senior 1", "Senior 2", "Senior 3", "Senior 4", "Senior 5", "Senior 6"]
CTA = f'''<section class="sec dark"><div class="wrap two"><div><h2>Bring your child to Kennedy</h2></div>
<div><p class="lead">Call or WhatsApp the admissions line, or fill in the short form and send it from your phone.</p>
<div class="acts"><a class="btn btn-y" href="admissions.html#apply">Start an application</a><a class="btn btn-o" href="tel:+256701576101">Call 0701 576 101</a></div></div></div></section>'''

QA = [
 ("Where is Kennedy Secondary School?", "The school is at Kawuku, near Kisubi, about 22 km from Kampala along the Entebbe road, in Wakiso District. The turning is the Kawuku to Nakawuka road."),
 ("Is it a day or a boarding school?", "Both. Kennedy is a mixed school, so boys and girls can join as day students or as boarders."),
 ("Which classes can my child join?", "Senior 1 to Senior 6. Senior 1 to 4 is O-Level and leads to the UCE. Senior 5 and 6 is A-Level and leads to the UACE."),
 ("Is it a church school?", "Kennedy is a Seventh-day Adventist school. Worship and Christian character are part of school life."),
 ("How much are the fees?", "School fees are UGX 1,000,000 for boarders and UGX 460,000 for day students. New students also pay a UGX 100,000 admission fee, and there are costs for uniform and requirements. These are the figures the school published on 15 December 2026. Confirm them on 0701 576 101 before you pay."),
 ("How do I apply?", f'Fill in the <a href="admissions.html#apply">application form</a> and send it on WhatsApp, or call 0701 576 101. That number handles admissions only.')]
V3 = [("ATQn8N4Sc8c", "Nzijukira, official video", "choir-nzijukira"), ("g5g-TuxUmZs", "Sikyereega at the One Voice 27 Run", "choir-one-voice-run"), ("bQKgTzR9yaA", "Oweweera by Shepherd&rsquo;s Flock", "flock-garden")]

P = {}
P["index"] = ("Kennedy Secondary School Kawuku | O-Level and A-Level, Entebbe Road",
 "Kennedy Secondary School is a mixed day and boarding Seventh-day Adventist school at Kawuku, off Entebbe Road in Wakiso, teaching Senior 1 to Senior 6.",
f'''<section class="hero dark"><div class="wrap"><div class="hero-t"><h1>Education is our priority</h1>
<p class="lead">Kennedy is a mixed day and boarding Seventh-day Adventist school at Kawuku, off Entebbe Road. We teach Senior 1 to Senior 6, and we are home to the Stream of Life Choir.</p>
<p class="open">Admissions are open for 2027</p><div class="acts"><a class="btn btn-y" href="admissions.html#apply">Apply for a place</a><a class="btn btn-o" href="{WAQ}" target="_blank" rel="noopener">WhatsApp admissions</a></div></div>
<figure><img src="images/brand/hero-students.webp" alt="Seven Kennedy Secondary School students standing together in school uniform" width="1127" height="828" fetchpriority="high" /></figure></div></section>
<section class="facts" aria-label="The school at a glance"><div class="wrap"><dl><div><dt>Classes</dt><dd>Senior 1 to 6</dd></div><div><dt>Places</dt><dd>Day and boarding</dd></div><div><dt>Exams</dt><dd>UCE and UACE</dd></div><div><dt>Where</dt><dd>Kawuku, Entebbe Road</dd></div></dl></div></section>
<section class="sec"><div class="wrap two"><div><h2>Good teaching, faith and a stage to stand on</h2>
<p class="lead">Our motto is on the school badge: Education is Our Priority. Lessons come first here, and they sit beside worship, sport and music.</p>
<p>Head Teacher George Bamuleseyo leads the school and is patron of its choirs. About 1,000 students learn here, most of them boarders.</p>
<div class="acts"><a class="btn btn-g" href="about.html">About the school</a></div></div>{fig("flock-lawn")}</div></section>
<section class="sec mist"><div class="wrap"><div class="head"><h2>Six years, two national exams</h2></div>
<div class="pathgrid"><div class="path dark"><p class="lv">Senior 1 to 4</p><h3>O-Level</h3><p>The lower secondary curriculum: languages, mathematics, sciences, humanities and practical subjects, ending in the Uganda Certificate of Education.</p><div class="acts"><a class="btn btn-y" href="academics.html#olevel">See O-Level</a></div></div>
<div class="path sun"><p class="lv">Senior 5 to 6</p><h3>A-Level</h3><p>Science or arts combinations with General Paper, ending in the Uganda Advanced Certificate of Education.</p><div class="acts"><a class="btn btn-g" href="academics.html#alevel">See A-Level</a></div></div></div></div></section>
<section class="sun"><div class="wrap sec"><p class="award">The first school to win Artist of the Year</p><div class="two top" style="margin-top:36px"><p class="lead">At the 2024 HiPipo Music Awards, our Stream of Life Choir beat Uganda&rsquo;s professional musicians to Artist of the Year. Their song Lukusuuta was also Song of the Year.</p>
<div><p>Students started the choir in 2006 so they could worship and grow as musicians. It now has around 85 singers.</p><div class="acts"><a class="btn btn-g" href="https://www.youtube.com/watch?v=-_ue8IiSrVU" target="_blank" rel="noopener">Watch Lukusuuta</a><a class="btn btn-o" href="student-life.html#choirs">Meet our choirs</a></div></div></div></div>
<figure class="wide">{img("choir-makindye-church")}</figure></section>
<section class="sec mist"><div class="wrap two top"><div><h2>Fees you can plan for</h2><p class="lead">The school publishes its fees, so you know the cost before you visit.</p><div class="acts"><a class="btn btn-g" href="admissions.html#fees">See all fees</a></div></div>
<table class="fees"><tbody><tr><th scope="row">Boarding fees</th><td>UGX 1,000,000</td></tr><tr><th scope="row">Day fees</th><td>UGX 460,000</td></tr><tr><th scope="row">Admission fee</th><td>UGX 100,000</td></tr></tbody></table></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>Watch them sing</h2><p>Videos from Kennedy Schools&rsquo; Music UG, our YouTube channel with 156,000 subscribers. We also have 30,000 followers on TikTok.</p></div>{vids(V3)}</div></section>
<section class="sec mist"><div class="wrap two top"><div><h2>What parents ask first</h2><p class="lead">Can&rsquo;t find your question? Message the admissions line and ask.</p><div class="acts"><a class="btn btn-g" href="{WAQ}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div>{faq(QA)}</div></section>''' + CTA)

P["about"] = ("About Kennedy Secondary School | Kawuku, Wakiso",
 "Kennedy Secondary School is a Seventh-day Adventist day and boarding school at Kawuku, led by Head Teacher George Bamuleseyo. Read its vision, mission and values.",
 head("About Kennedy", "A Seventh-day Adventist secondary school at Kawuku, between Kampala and Entebbe.", "About", "students-uniform") +
f'''<section class="sec"><div class="wrap two"><div><h2>Who we are</h2><p class="lead">Kennedy Secondary School is a private, mixed school for day students and boarders. About 1,000 students follow the Ugandan national curriculum here, from Senior 1 to Senior 6.</p>
<p>We are part of Kennedy Schools, which also has a primary section. Our students have been making music for a long time: the Shepherd&rsquo;s Flock Choir began in 1997, and the Stream of Life Choir followed in 2006.</p></div>{fig("flock-garden")}</div></section>
<section class="sec sun"><div class="wrap"><div class="two top"><div><h2>Our vision</h2><p class="lead">To be the best centre of holistic learning at secondary level, with a global impact, producing God-fearing and productive citizens.</p></div>
<div><h2>Our mission</h2><p class="lead">To provide quality, holistic education that turns students into productive and engaged members of society, in a Christ-centred environment.</p></div></div></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>What we hold to</h2></div>''' + rows([
 ("Faith", "We trust God as the source of all wisdom, and worship is part of the school week."), ("Integrity", "We expect honesty and openness from students and staff alike."),
 ("Excellence", "We ask for the best each student can give, in class and in character."), ("Service", "We help one another and the community around us."),
 ("Stewardship", "We take care of the talents and the things we have been given.")]) +
'''</div></section><section class="sec dark"><div class="wrap two"><div><h2>Our students come back to teach</h2></div><div><p class="lead">Mr. Lawrence is an old boy of Kennedy. Today he teaches mathematics to our Senior 4 students.</p><p>We are proud of leaders who return to build others.</p></div></div></section><section class="sec mist"><div class="wrap two"><div><h2>Leadership</h2></div><div><h3>George Bamuleseyo</h3><p class="lead">Head Teacher, and patron of the school&rsquo;s choirs.</p><p>To speak to the school office, call <a href="tel:+256752796456">0752 796 456</a>.</p></div></div></section>''' + CTA)

P["academics"] = ("Academics: O-Level and A-Level | Kennedy Secondary School",
 "O-Level (UCE) and A-Level (UACE) at Kennedy Secondary School Kawuku: subjects, combinations and how we teach from Senior 1 to Senior 6.",
 head("Academics", "The Ugandan national curriculum, from Senior 1 to the UACE.", "Academics", "choir-nzijukira") +
f'''<section class="sec" id="olevel"><div class="wrap two top"><div><h2>O-Level, Senior 1 to 4</h2><p class="lead">Four years on the lower secondary curriculum, ending in the Uganda Certificate of Education (UCE).</p><p>Students cover a broad range before they specialise. Class projects and tests through the year count alongside the final exam.</p></div>
<div><h3>Subjects</h3>{tags("English Language,Mathematics,Physics,Chemistry,Biology,Agriculture,Geography,History,Commerce,Accounts,Political Education,Christian Religious Education,Entrepreneurship,Fine Art,Computer Studies")}</div></div></section>
<section class="sec dark" id="alevel"><div class="wrap two top"><div><h2>A-Level, Senior 5 and 6</h2><p class="lead">Two years in a science or arts combination, ending in the Uganda Advanced Certificate of Education (UACE).</p><p>Every student also takes General Paper.</p><div class="acts"><a class="btn btn-y" href="{WAQ}" target="_blank" rel="noopener">Ask about a combination</a></div></div>
<div><h3>Subjects</h3>{tags("General Paper,Mathematics,Physics,Chemistry,Biology,Agriculture,Geography,History,Economics,Entrepreneurship,Literature,Christian Religious Education,Fine Art,Computer Studies")}<p style="margin-top:22px">Combinations are confirmed at registration, because they depend on numbers and on your UCE results.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>How we teach</h2></div>''' + rows([
 ("Practical work", "Science and computer lessons use the school&rsquo;s laboratories, so students handle what they read about."),
 ("Regular checks", "Teachers test through the term and use the results to see who needs help and where."),
 ("Beyond the classroom", "Students have learned about wildlife through the Ngamba Island chimpanzee sanctuary&rsquo;s outreach programme.")]) +
'''</div></section><section class="sec mist"><div class="wrap two"><h2>Exam results</h2><div><p class="lead">We sit UCE and UACE each year as Kennedy Secondary School, Kisubi.</p><p>For the latest results, ask the school office on <a href="tel:+256752796456">0752 796 456</a>.</p></div></div></section>''' + CTA)

P["student-life"] = ("Student life, choirs and boarding | Kennedy Secondary School",
 "Life at Kennedy Secondary School Kawuku: the Stream of Life and Shepherd's Flock choirs, worship, sport, facilities, day and boarding.",
 head("Student life", "Music, worship, sport and the everyday life of a day and boarding school.", "Student life", "choir-stage-lights") +
f'''<section class="sec" id="choirs"><div class="wrap"><div class="head"><h2>Two choirs, one school</h2></div><div class="two"><div>{fig("choir-navy-dresses")}</div><div><h3 class="big">Stream of Life</h3><p class="lead">Started by students in 2006. Around 85 singers.</p><p>Artist of the Year and Song of the Year at the 2024 HiPipo Music Awards, and the first school to take the top prize. The choir is led by Mwesigwa Isaac and Muwanguzi Hope Patrick.</p><div class="acts"><a class="btn btn-g" href="https://www.youtube.com/@streamoflifechoir" target="_blank" rel="noopener">Hear Stream of Life</a></div></div></div>
<div class="two flip"><div>{fig("flock-yellow")}</div><div><h3 class="big">Shepherd&rsquo;s Flock</h3><p class="lead">The older of the two, singing since 1997.</p><p>They perform in churches and at school and community events, with songs such as Mpanirira, Oweweera and Babiziika.</p><div class="acts"><a class="btn btn-g" href="https://www.youtube.com/@Shepherdsflockchoir" target="_blank" rel="noopener">Hear Shepherd&rsquo;s Flock</a></div></div></div></div></section>
<section class="sec dark"><div class="wrap"><div class="head"><h2>Beyond the stage</h2></div>''' + rows([
 ("Worship", "Devotions, Sabbath services and Bible study are part of life in a Seventh-day Adventist school."),
 ("Sport", "Football, volleyball, basketball, rugby and athletics, with a Sports Week on the school calendar. Every student takes part in at least two activities outside class."),
 ("Day and boarding", "Most of our students are boarders, and boys and girls can also come in daily. The admissions line will tell you what a boarder needs to bring."),
 ("Facilities", "Science laboratories, a computer laboratory, a library, sports facilities and a school clinic.")]) +
f'''</div></section><section class="sec"><div class="wrap"><div class="head"><h2>On stage</h2></div>{vids([("xszTZebelV4","Batujoze, live performance","choir-batujoze"),("dl-V7-sqx8A","Mpanirira, live performance","flock-lawn"),("eXX2ezhEht8","Nzijukira at Masajja SDA Church","choir-masajja-church")])}</div></section>''' + CTA)

form = (f'<form data-title="Application to Kennedy Secondary School" novalidate>' + field("student", "Student&rsquo;s full name", need="Enter the student&rsquo;s full name.", extra='autocomplete="off"', full=True) +
 field("klass", "Class applying for", CLASSES, "Choose a class.") + field("place", "Day or boarding", ["Day", "Boarding"], "Choose day or boarding.") +
 field("former", "Current or last school") + field("results", "PLE or UCE results") + field("parent", "Parent or guardian&rsquo;s name", need="Enter your name.", extra='autocomplete="name"') +
 field("phone", "Your phone number", "tel", "Enter a phone number we can call.", 'autocomplete="tel" inputmode="tel"') + field("note", "Anything we should know", "area", full=True) + SEND + "</form>")
P["admissions"] = ("Admissions 2027, fees and how to apply | Kennedy Secondary School",
 "Apply to Kennedy Secondary School Kawuku for Senior 1 to Senior 6, day or boarding. See the fees, documents to bring and application form.",
 head("Admissions", "Admissions are open for 2027, in Senior 1 to Senior 6, for day students and boarders.", "Admissions", "students-uniform") +
f'''<section class="sec"><div class="wrap"><div class="head"><h2>How to join</h2></div><ol class="steps"><li><h3>Ask</h3><p>Call or WhatsApp 0701 576 101, or visit the school at Kawuku.</p></li><li><h3>Apply</h3><p>Send the form below, or collect one from the school office.</p></li><li><h3>Meet us</h3><p>Your child comes for a short interview and placement assessment.</p></li><li><h3>Confirm</h3><p>You receive an admission letter with the list of school requirements.</p></li></ol></div></section>
<section class="sec mist" id="fees"><div class="wrap"><div class="head"><h2>School fees</h2><p>Published by the school on 15 December 2026. All amounts are in Uganda shillings.</p></div><div class="two top">
<table class="fees"><caption>School fees and joining</caption><tbody><tr><th scope="row">Boarding school fees</th><td>1,000,000</td></tr><tr><th scope="row">Day school fees</th><td>460,000</td></tr><tr><th scope="row">Admission fee</th><td>100,000</td></tr><tr><th scope="row">Development</th><td>100,000</td></tr><tr><th scope="row">Functional fees</th><td>100,000</td></tr></tbody></table>
<table class="fees"><caption>Uniform and requirements</caption><tbody><tr><th scope="row">Boarders&rsquo; uniforms</th><td>400,000</td></tr><tr><th scope="row">Day students&rsquo; uniforms</th><td>280,000</td></tr><tr><th scope="row">School jumper</th><td>50,000</td></tr><tr><th scope="row">School jersey</th><td>50,000</td></tr><tr><th scope="row">Academic requirements, O-Level</th><td>200,000</td></tr><tr><th scope="row">Academic requirements, A-Level</th><td>150,000</td></tr></tbody></table></div>
<p style="margin-top:32px">Before you pay, ask the school which items are paid once and which are paid every term. Only use payment details given by the school on its official lines.</p><div class="acts"><a class="btn btn-g" href="{WA}?text=Hello%2C%20please%20confirm%20the%20current%20fees%20and%20how%20to%20pay." target="_blank" rel="noopener">Confirm fees on WhatsApp</a></div></div></section>
<section class="sec"><div class="wrap two top"><div><h2>What to bring</h2><p class="lead">The office will confirm the list for your child&rsquo;s class.</p></div><div><p>Parents are usually asked for:</p><ul><li>PLE results slip for Senior 1, or UCE results slip for Senior 5</li><li>Recent report cards, if your child is changing school</li><li>A copy of the birth certificate</li><li>Passport-size photos</li></ul></div></div></section>
<section class="sec dark" id="apply"><div class="wrap two top"><div><h2>Apply now</h2><p class="lead">It takes about three minutes. Your answers open in WhatsApp or email, ready to send to the admissions office.</p><p>Prefer to talk? Call <a href="tel:+256701576101">0701 576 101</a>.</p></div>{form}</div></section>
<section class="sec mist" id="faq"><div class="wrap two top"><h2>Questions parents ask</h2>{faq(QA)}</div></section>''')

def art(d, t, b, f="", link=""): return f'<article><time>{d}</time><div><h2>{t}</h2><p>{b}</p>{link}</div>{img(f) if f else ""}</article>'
yt = lambda y: f'<p><a href="https://www.youtube.com/watch?v={y}" target="_blank" rel="noopener">Watch the performance</a></p>'
P["news"] = ("News | Kennedy Secondary School", "News from Kennedy Secondary School Kawuku: performances, exam thanksgiving and the Stream of Life Choir's awards.",
 head("News", "What our students have been doing.", "News", "choir-one-voice-run") + '<section class="sec"><div class="wrap news">' +
 art("December 2026", "Admissions open for 2027", "Places are open in all classes. The school has also published its fees structure for parents.", "students-uniform", '<p><a href="admissions.html">See how to apply</a></p>') +
 art("18 November 2026", "End of Third Term", "The school closed for the holidays on Wednesday 18 November 2026. Watch our Facebook page for the reporting date.") +
 art("18 October 2026", "Visitation Day", "Parents and guardians of all classes were invited to Visitation Day at the school.") +
 art("2026", "Choir sings at the One Voice 27 Run", "The Stream of Life Choir performed Sikyereega and Ndeese for the crowd at the One Voice 27 Run.", "choir-one-voice-run", yt("g5g-TuxUmZs")) +
 art("2026", "A morning at Makindye SDA Church", "The choir sang Ndi Mugagga, Njayaana, Batujoze and Sandiyinziza at Makindye Seventh-day Adventist Church.", "choir-makindye-church", yt("TBcRHfaeo6w")) +
 art("21 February 2026", "Thanksgiving for the 2025 UCE results", "The school held a Sabbath thanksgiving service for its 2025 UCE results.") +
 art("January 2026", "Twabibasaba released", "The Stream of Life Choir opened the year with a new song and video, written by choir director Isaac Magezi.", "", yt("_pkPncU9rEc")) +
 art("November 2024", "First school to win Artist of the Year", "The Stream of Life Choir won Artist of the Year at the HiPipo Music Awards, a first for any school. Lukusuuta was named Song of the Year.", "choir-nzijukira", yt("-_ue8IiSrVU")) + "</div></section>" + CTA)

P["gallery"] = ("Gallery and videos | Kennedy Secondary School", "Photos and videos of Kennedy Secondary School students and the Stream of Life Choir on stage, in church and outdoors.",
 head("Gallery", "Our students on stage, in church and outdoors. Tap a photo to see it larger.", "Gallery", "flock-yellow") + '<section class="sec"><div class="wrap"><div class="gal">' +
 "".join(f'<button type="button">{img(f, lazy=i > 2)}<span>{PH[f][2]}</span></button>' for i, f in enumerate(PH)) + '</div><p class="hint" style="margin-top:20px">Photos come from the school&rsquo;s and choirs&rsquo; official YouTube and Facebook pages.</p></div></section><section class="sec mist"><div class="wrap"><div class="head"><h2>Videos</h2></div>' + vids(V3) +
 '</div></section><dialog aria-label="Larger photo"><img src="images/brand/badge.webp" alt="" /><p></p><button type="button">Close</button></dialog>' + CTA)

cf = ('<form data-title="Message to Kennedy Secondary School" novalidate>' + field("cname", "Your name", need="Enter your name.", extra='autocomplete="name"') + field("cphone", "Phone number", "tel", "Enter a phone number we can call.", 'autocomplete="tel" inputmode="tel"') +
 field("cmsg", "Your message", "area", "Write your message.", full=True) + SEND + "</form>")
P["contact"] = ("Contact and directions | Kennedy Secondary School", "Call, WhatsApp or visit Kennedy Secondary School at Kawuku, about 22 km from Kampala on the Entebbe road. Phone numbers, email and map.",
 head("Contact us", "Call, message, or come and see the school.", "Contact", "choir-open-stage") +
f'''<section class="sec"><div class="wrap two top"><dl class="contact lead"><dt>Admissions, call or WhatsApp</dt><dd><a href="tel:+256701576101">0701 576 101</a></dd><dt>School office</dt><dd><a href="tel:+256752796456">0752 796 456</a><br /><a href="tel:+256790469802">0790 469 802</a></dd><dt>Email</dt><dd><a href="mailto:{MAIL}" style="overflow-wrap:anywhere">{MAIL}</a></dd><dt>Where we are</dt><dd>Kawuku, near Kisubi, Entebbe Road, Wakiso District. Turn onto the Kawuku to Nakawuka road.</dd><dt>Follow us</dt><dd>{", ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOC)}</dd></dl><div><h2 style="margin-bottom:26px">Send a message</h2>{cf}</div></div></section>
<iframe class="map" id="map" title="Map showing Kennedy Secondary School, Kawuku" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3989.805779841989!2d32.532890300000005!3d0.14365429999999998!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x177d9a5b4e09683d%3A0x773fc3b8bf0cd5e5!2sKennedy%20Secondary%20School!5e0!3m2!1sen!2sug!4v1774538014172!5m2!1sen!2sug"></iframe>''')

ORG = {"@type": "HighSchool", "@id": BASE + "/#school", "name": SCHOOL, "alternateName": ["Kennedy SS Kawuku", "Kennedy Secondary School Kisubi", "KSS"], "slogan": "Education is Our Priority",
 "description": "A mixed day and boarding Seventh-day Adventist secondary school at Kawuku, Wakiso District, Uganda, teaching Senior 1 to Senior 6 (UCE and UACE).",
 "url": BASE + "/", "logo": BASE + "/images/brand/badge.webp", "image": BASE + "/images/brand/share-card.jpg", "email": MAIL, "telephone": "+256752796456",
 "address": {"@type": "PostalAddress", "streetAddress": "Kawuku to Nakawuka Road, off Entebbe Road", "addressLocality": "Kawuku, Kisubi", "addressRegion": "Wakiso District", "addressCountry": "UG"},
 "geo": {"@type": "GeoCoordinates", "latitude": 0.1436543, "longitude": 32.5328903},
 "contactPoint": {"@type": "ContactPoint", "contactType": "admissions", "telephone": "+256701576101", "areaServed": "UG"}, "sameAs": [u for _, u in SOC]}
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

for k, name in NAV:
    title, desc, body = P[k]; url = BASE + ("/" if k == "index" else f"/{k}.html"); de = html.escape(desc)
    g = [ORG if k == "index" else {"@type": "HighSchool", "@id": BASE + "/#school", "name": SCHOOL, "url": BASE + "/"},
         {"@type": {"about": "AboutPage", "contact": "ContactPage", "gallery": "CollectionPage", "news": "CollectionPage"}.get(k, "WebPage"), "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": "en-UG", "about": {"@id": BASE + "/#school"}}]
    if k != "index": g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": name, "item": url}]})
    qa = re.findall(r"<summary><h3>(.*?)</h3></summary><p>(.*?)</p>", body)
    if qa: g.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in qa]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")
    menu = "".join(f'<li><a href="{a}.html"{" aria-current=page" if a == k else ""}>{b}</a></li>' for a, b in NAV)
    page = f'''<!DOCTYPE html>
<html lang="en-UG">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{de}" />
<link rel="canonical" href="{url}" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<meta name="theme-color" content="#0c3b23" />
<meta property="og:type" content="website" /><meta property="og:site_name" content="{SCHOOL}" /><meta property="og:locale" content="en_UG" />
<meta property="og:title" content="{title}" /><meta property="og:description" content="{de}" /><meta property="og:url" content="{url}" />
<meta property="og:image" content="{BASE}/images/brand/share-card.jpg" /><meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Kennedy Secondary School students in uniform beside the words Education is our priority" /><meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/png" href="images/brand/badge-192.png" /><link rel="apple-touch-icon" href="images/brand/badge-192.png" />
<link rel="preload" href="fonts/sofia-sans-extra-condensed-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="css/style.css" />
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="nav"><div class="wrap"><a class="brand" href="index.html"><img src="images/brand/badge-192.png" alt="" width="192" height="192" /><span><b>Kennedy Secondary School</b><small>Education is Our Priority</small></span></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav aria-label="Main"><ul class="menu" id="menu">{menu}<li><a class="btn btn-y" href="admissions.html#apply">Apply</a></li></ul></nav></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap"><div class="cols"><div><h2>Kennedy Secondary School</h2><p>A mixed day and boarding Seventh-day Adventist school at Kawuku, off Entebbe Road, Wakiso District, Uganda.</p><p>{" &nbsp; ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOC)}</p></div>
<div><h2>Pages</h2><ul class="links">{"".join(f'<li><a href="{a}.html">{b}</a></li>' for a, b in NAV)}</ul></div>
<div><h2>Reach us</h2><p>Admissions and WhatsApp: <a href="tel:+256701576101">0701 576 101</a><br />Office: <a href="tel:+256752796456">0752 796 456</a> or <a href="tel:+256790469802">0790 469 802</a><br /><a href="mailto:{MAIL}" style="overflow-wrap:anywhere">{MAIL}</a></p></div></div>
<p class="end">&copy; {datetime.date.today().year} Kennedy Secondary School. Website by <a href="https://alfinega.com" target="_blank" rel="noopener">Alffy</a>.</p></div></footer>
<div class="bar"><a href="tel:+256701576101">Call</a><a href="{WAQ}" target="_blank" rel="noopener">WhatsApp</a><a href="admissions.html#apply">Apply</a></div>
<script src="js/main.js" defer></script>
</body>
</html>
'''
    open(k + ".html", "w", encoding="utf-8").write(page)
today = datetime.date.today().isoformat()
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}/{'' if k == 'index' else k + '.html'}</loc><lastmod>{today}</lastmod></url>\n" for k, _ in NAV) + "</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open("llms.txt", "w").write(f"# {SCHOOL}\n\n> {ORG['description']}\n\n- Motto: Education is Our Priority\n- Head Teacher: George Bamuleseyo\n- Fees published 15 December 2026 (UGX): boarding 1,000,000; day 460,000; admission 100,000. Full list on the admissions page\n- Admissions (call or WhatsApp): +256 701 576 101. Office: +256 752 796 456. Email: {MAIL}\n- Choirs: Stream of Life (2006; HiPipo Artist of the Year 2024) and Shepherd's Flock (1997)\n\n## Questions\n\n" + "".join(f"### {txt(q)}\n{txt(a)}\n\n" for q, a in QA) + "## Pages\n\n" + "".join(f"- [{n}]({BASE}/{k}.html): {P[k][1]}\n" for k, n in NAV))
print("built", len(NAV), "pages")
