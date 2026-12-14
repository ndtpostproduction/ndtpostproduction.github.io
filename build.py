FB="https://www.facebook.com/NDTpostproduction";YT="https://www.youtube.com/anhngocinc"
NAV=[("index","Home"),("services","Services"),("work","Work"),("pricing","Pricing"),("about","About")]
def page(key,title,desc,body):
    links="".join(f'<a data-p="{k}" href="{k}.html">{n}</a>' for k,n in NAV)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=7"></head><body data-page="{key}">
<header class="site"><div class="wrap bar"><a class="logo" href="index.html">NDT<span> PostProduction</span></a><button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{links}<a class="btn" href="contact.html">Get a quote</a></nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><b style="color:#fff">NDT PostProduction</b><p style="margin-top:8px;max-width:340px">Video editing and colour grading for real estate.<br>A project of <a style="display:inline;text-decoration:underline" href="https://anhngocinc.com">anhngocinc.com</a>.</p></div>
<div><a href="services.html">Services</a><a href="work.html">Work</a><a href="pricing.html">Pricing</a><a href="contact.html">Contact</a></div>
<div><a href="{FB}">Facebook</a><a href="{YT}">YouTube</a></div>
<div class="fine">&copy; 2026 NDT PostProduction. All footage is kept confidential.</div></div></footer>
<script src="js/works.js"></script><script src="js/main.js"></script></body></html>'''
import os
_imgs=sorted(os.listdir("logos-web"))
_row="".join(f'<img loading="lazy" alt="Client logo" src="logos-web/{f}">' for f in _imgs)
clients=f'<section class="clients"><div class="wrap"><h2>Trusted by top agents</h2></div><div class="marquee"><div class="track">{_row}{_row}</div></div></section>'
cta='<section class="cta dark"><div class="wrap"><h2>Have footage ready?</h2><a class="btn" href="contact.html">Get a quote</a></div></section>'
svc=[("Real estate walkthroughs","Cutting, pacing, speed ramps and transitions, so the video moves through the home the way a visitor would."),
("Colour correction and grading","Flat log footage brought to true-to-life colour: exposure, white balance and a consistent look across every shot."),
("Motion graphics and titles","Address overlays, lower thirds and call-outs that follow your brand."),
("Drone stabilisation","Smoother aerials, levelled horizons and speed ramps."),
("Social media cuts","Vertical 9:16 edits for Reels, TikTok and YouTube Shorts."),
("Delivery in 24–48 hours","Rush delivery is available for urgent listings.")]
rows=lambda l:'<div class="rows">'+"".join(f'<div class="row"><h3>{a}</h3><p>{b}</p></div>' for a,b in l)+'</div>'
P={}
P["index"]=("NDT PostProduction | Real Estate Video Editing and Colour Grading","Editing, colour grading and motion graphics for real estate video. Standard delivery in 24–48 hours.",
f'''<section class="dark hero"><div class="wrap hero-grid"><div><h1>Real estate video, edited and graded with care.</h1>
<p class="lead">Editing, colour grading and motion graphics for property films. We deliver most projects within 24–48 hours.</p>
<div class="actions"><a class="btn" href="contact.html">Get a quote</a><a class="btn ghost" href="work.html">See more work</a></div></div>
<div class="hero-video" data-works="1"></div></div></section>
<section><div class="wrap"><h2>We finish more than 500 projects a year for brokers, agencies and videographers.</h2>
<p class="sub">That volume is why our process is simple and our deadlines hold.</p>{rows(svc[:3])}<div class="actions"><a class="btn ghost" style="color:var(--ink)!important" href="services.html">All services</a></div></div></section>
{clients}<section class="dark"><div class="wrap"><h2>Recent work</h2><div class="works" data-works="3"></div></div></section>{cta}''')
P["services"]=("Services | NDT PostProduction","Real estate video editing, colour grading, motion graphics, drone stabilisation and social cuts.",
f'''<section><div class="wrap"><h1>Services</h1><p class="lead">Everything between raw footage and a finished listing video.</p>{rows(svc)}</div></section>
<section class="dark"><div class="wrap"><h2>How a project works</h2><div class="steps">
<div><h3>Send your footage</h3><p>Share a Dropbox, Drive or WeTransfer link with a short brief.</p></div>
<div><h3>We edit and grade</h3><p>Cut, colour, titles and music, built around the property.</p></div>
<div><h3>You review</h3><p>Send notes. Revision rounds depend on the package.</p></div>
<div><h3>Delivery</h3><p>Final files in the formats you need, usually within 24–48 hours.</p></div></div></div></section>{cta}''')
P["work"]=("Work | NDT PostProduction","A selection of real estate videos edited and graded by NDT PostProduction.",
f'''<section class="dark"><div class="wrap"><h1>Work</h1><p class="lead">A selection of recent real estate edits.</p><div class="works" data-works=""></div>
<div class="actions"><a class="btn ghost" href="{YT}">More on YouTube</a></div></div></section>{cta}''')
P["pricing"]=("Pricing | NDT PostProduction","Real estate video editing from $50. Cinematic packages from $199. Custom and agency pricing.",
f'''<section><div class="wrap"><h1>Pricing</h1><p class="lead">Projects start at $50. Larger and more complex jobs go up to $500 or more, quoted from your footage and brief.</p>
<div class="prices"><div class="plan"><h3>Essentials</h3><div class="price">from $50</div><ul><li>Short clips and social cuts</li><li>Basic colour correction</li><li>Music sync</li><li>1 revision round</li></ul></div>
<div class="plan"><h3>Cinematic</h3><div class="price">from $199</div><ul><li>Cinematic colour grading</li><li>Motion graphics and titles</li><li>Drone stabilisation</li><li>2 revision rounds</li></ul></div>
<div class="plan"><h3>Custom and agency</h3><div class="price">up to $500+ <small>per project</small></div><ul><li>Larger or complex projects</li><li>Monthly and bulk pricing</li><li>Priority 24-hour delivery</li><li>Dedicated editor</li></ul></div></div>
<p class="sub">Send us the footage and we will confirm the price before we start.</p></div></section>{cta}''')
P["about"]=("About | NDT PostProduction","A specialist video editing team for real estate, working with brokers, agencies and videographers.",
f'''<section><div class="wrap split"><div><h1>About</h1><p class="lead">NDT PostProduction edits and grades video for the real estate industry. We handle more than 500 projects a year, with deadlines that hold.</p></div>
<div><div class="rows" style="margin-top:0"><div class="row" style="grid-template-columns:1fr"><h3>Storytelling</h3><p>Music, pacing and colour set the tone of a home.</p></div>
<div class="row" style="grid-template-columns:1fr"><h3>Reliability</h3><p>We deliver when we say we will.</p></div>
<div class="row" style="grid-template-columns:1fr"><h3>Detail</h3><p>Lens flares, white balance and horizons are checked shot by shot.</p></div></div></div></div></section>
<section class="dark"><div class="wrap"><p class="eyebrow">Technology</p><h2>Proprietary tools, precision equipment</h2>
<div class="split" style="margin-top:56px"><div><h3>Proprietary software</h3><p class="sub">Our workflow runs on in-house software built exclusively for NDT PostProduction by <a style="text-decoration:underline" href="https://anhngocinc.com/n-software.html">anhngocinc.com</a>. Every tool comes from a repeated task in real post-production work: light, fast and practical for daily use.</p><div class="rows" style="margin-top:28px"><div class="row" style="grid-template-columns:1fr"><h3>VisioNscope</h3><p>Real-time GPU video scope overlay. A transparent overlay showing Waveform, RGB Parade, Vectorscope and Histogram directly on screen, running on the GPU with no data leaving the machine.</p></div><div class="row" style="grid-template-columns:1fr"><h3>NDT Keylover</h3><p>Transparent keyboard overlay for training and shortcut tutorials. Click-through, never steals focus, and records no keystrokes. Windows and macOS.</p></div><div class="row" style="grid-template-columns:1fr"><h3>QuickProj</h3><p>Premiere Pro project automation. Right-click in Windows Explorer to build a ready Premiere Pro project: it scans thousands of media files in under a second, keeps your folder tree as nested bins and creates a standard sequence.</p></div><div class="row" style="grid-template-columns:1fr"><h3>Wave N Player</h3><p>Instant audio sample browser with near-zero latency, full waveform display, drag and drop into your DAW or Premiere Pro, and a separate audio output device.</p></div><div class="row" style="grid-template-columns:1fr"><h3>AirBlade N Player</h3><p>Desktop video player and clipper. Zoom to the cursor, stream from a URL, natural-sort folder navigation and lossless clip cutting.</p></div></div></div>
<div><h3>Precision hardware</h3><div class="rows" style="margin-top:20px"><div class="row" style="grid-template-columns:1fr"><h3>Colour-accurate displays</h3><p>EIZO and NEC reference monitors, calibrated for true-to-life colour and consistent grading.</p></div><div class="row" style="grid-template-columns:1fr"><h3>High-speed network</h3><p>Fast connections for quick transfer of large footage files.</p></div><div class="row" style="grid-template-columns:1fr"><h3>Security and storage</h3><p>Secure, redundant data storage keeps your footage protected and confidential.</p></div></div></div></div></div></section>{cta}''')
P["contact"]=("Get a quote | NDT PostProduction","Tell us about your project and we will reply within 24 hours.",
f'''<section><div class="wrap split"><div><h1>Get a quote</h1><p class="lead">Tell us about your project and we will reply within 24 hours.</p>
<form action="https://api.web3forms.com/submit" method="POST"><!-- TODO: replace YOUR_ACCESS_KEY from web3forms.com -->
<input type="hidden" name="access_key" value="YOUR_ACCESS_KEY"><input type="hidden" name="subject" value="New quote request, NDT PostProduction">
<label>Name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Package<select name="package"><option>Essentials (from $50)</option><option>Cinematic (from $199)</option><option>Custom or agency</option></select></label>
<label>Footage link (Dropbox, Drive or WeTransfer)<input type="url" name="footage"></label><label>Project details<textarea name="details" rows="5"></textarea></label>
<div><button class="btn" type="submit">Send request</button></div></form></div>
<div><h3>Elsewhere</h3><div class="rows"><div class="row" style="grid-template-columns:1fr"><a href="{FB}">Facebook</a></div><div class="row" style="grid-template-columns:1fr"><a href="{YT}">YouTube</a></div></div></div></div></section>''')
for k,(t,d,b) in P.items(): open(f"{k}.html","w",encoding="utf-8",newline="\n").write(page(k,t,d,b)+"\n")

