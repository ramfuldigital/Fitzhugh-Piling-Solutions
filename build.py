"""Generate the website without a package manager or external build dependencies."""
import json, os, shutil, zlib
from html import escape as esc
from pathlib import Path
from content import areas, services, questions, photos
root=Path(__file__).resolve().parent
os.chdir(root)
out=Path('public')
out.mkdir(exist_ok=True)
shutil.copytree('assets',out/'assets',dirs_exist_ok=True)
site='https://www.fitzhughpilingsolutions.com'
phone='07944 845162'
whatsapp='https://wa.me/44'+phone.replace(' ','')[1:]
email='enquiries@fitzhughpilingsolutions.com'
brand='Fitzhugh & Sons Piling Solutions'
live=os.getenv('LIVE_DOMAIN')=='www.fitzhughpilingsolutions.com'
icons={
'arrow':'M5 12h14m-6-6 6 6-6 6',
'up':'M5 19 19 5M5 5h14v14',
'down':'M12 3v17m-6-6 6 6 6-6',
'chev':'m6 9 6 6 6-6',
'plus':'M5 12h14M12 5v14','close':'M5 5l14 14M19 5 5 19',
'phone':'M7 2H4a2 2 0 0 0-2 2c.7 9.5 8.5 17.3 18 18a2 2 0 0 0 2-2v-3a2 2 0 0 0-1.5-2l-3.8-1a2 2 0 0 0-2 .6L13 16a16 16 0 0 1-5-5l1.4-1.7a2 2 0 0 0 .6-2L9 3.5A2 2 0 0 0 7 2Z',
'pin':'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
'medal':'M19 9a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM7 14l-2 8 7-3 7 3-2-8m-8-5 2 2 4-4',
'people':'M12 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0ZM1 21v-2q0-5 7-5t7 5v2M16 3a4 4 0 0 1 0 8m2 3q5 1 5 5v2',
'paper':'M8 4H4v18h16V4h-4m-8-2h8v5H8zM8 12l3 3 5-5M8 18h8',
'expand':'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5',
'menu':'M2 7h20M2 17h20','target':'M4 12a8 8 0 1 0 16 0 8 8 0 1 0-16 0ZM12 1v5M12 18v5M1 12h5m12 0h5M11 12h2'}
def icon(n):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[n]}"/></svg>'
def tag(s):return f'<div class="tag">{s}</div>'
def quote(text='Get a free quote',kind='',cls=''):
    return f'<a href="/contact/" class="btn {cls}" data-quote="{kind}">{text} {icon("up")}</a>'
def link(path,label):return f'<a class="inline" href="/{path}/">{label} {icon("up")}</a>'
def chat():return f'<a class="chat" href="{whatsapp}" target="_blank" rel="noopener noreferrer">Message us on WhatsApp {icon("up")}</a>'
def tel():return f'<a class="tel" href="tel:+447944845162">{icon("phone")} {phone}</a>'
def img(key,alt='',eager=False):
    responsive='' if key.startswith('site-') else f'srcset="/assets/{key}-sm.webp 640w, /assets/{key}.webp 1254w" sizes="(max-width: 760px) 95vw, 50vw"'
    return f'<img src="/assets/{key}.webp" {responsive} alt="{esc(alt)}" '+('fetchpriority="high"' if eager else 'loading="lazy"')+'>'
logo=f'<a href="/" class="logo"><img src="/assets/fitzhugh.png" width="410" height="239" alt="{esc(brand)} home"></a>'
domlinks={'homeowners':'Homeowners','house-extension-foundations':'House extensions','restricted-access-mini-piling':'Restricted access mini piling','underpinning':'Underpinning','new-build-foundations':'New builds'}
otherlinks={'builders':'Builders','commercial-piling':'Commercial','our-work':'Our work','areas':'Areas covered'}
def links(items):return ''.join(f'<a href="/{k}/">{v}</a>' for k,v in items.items())
header=f'''<a class="skip" href="#main">Skip to content</a><header><div class="wrap bar">{logo}
<nav id="nav" aria-label="Main"><details class="drop"><summary>Homeowners {icon("chev")}</summary><div>{links(domlinks)}</div></details>{links(otherlinks)}<a class="mob" href="/contact/">Contact</a></nav>
<div class="actions">{tel()}{quote('Get a free quote','','black')}<button class="mob menu" aria-controls="nav" aria-expanded="false" aria-label="Menu">{icon("menu")}</button></div></div></header>'''
footer=f'''<section class="finish"><div class="wrap">{tag("Free quote & site survey")}<h2>Let’s talk about your project.</h2><div class="buttons">{quote('Start your enquiry')}{tel()}</div></div></section>
<footer><div class="wrap"><div class="footer-grid"><div>{logo}</div><div><b>Domestic</b>{links(domlinks)}</div><div><b>Explore</b>{links(otherlinks)}<a href="/contact/">Contact</a></div><div><b>Get in touch</b>{tel()}{chat()}<a href="mailto:{email}">{email}</a>Ockbrook, Derby<br>East Midlands</div></div><div class="legal"><span>© Fitzhugh &amp; Sons Piling Solutions Ltd · Registered in England and Wales · 10711716</span><span>Registered office · 121 The Ridings, Ockbrook, Derby DE72 3SG</span></div></div></footer>'''
close=f'<button type="button" class="close" aria-label="Close">{icon("close")}</button>'
dialogs=f'''<dialog id="photo" aria-label="Site photographs">{close}<img alt=""><div><button aria-label="Previous photo">{icon("arrow")}</button><span aria-live="polite"></span><button aria-label="Next photo">{icon("arrow")}</button></div></dialog>
<dialog id="quote" aria-labelledby="qtitle">{close}{tag('Free quote & site survey')}<form id="brief" data-email="{email}" data-whatsapp="{whatsapp}"><div id="steps"></div><div class="qbody"></div><div class="qnav"><button type="button" id="back">Back</button><button class="btn" id="next">Continue {icon("arrow")}</button></div></form></dialog>'''
def version(file):
    return format(zlib.crc32(Path('assets',file).read_bytes()),'x')
# Version the actual filenames so caches that ignore query strings see every release.
def bundle(name):
    file=Path(name)
    dest=f'{file.stem}.{version(name)}{file.suffix}'
    shutil.copyfile(Path('assets',name),out/'assets'/dest)
    return '/assets/'+dest
script=bundle('site.js')
stylesheet=bundle('site.css')
pages=[]
business={'@type':'GeneralContractor','@id':site+'/#business','name':brand,'legalName':brand+' Ltd','url':site+'/','telephone':'+447944845162','email':email,'logo':site+'/assets/fitzhugh.png','image':site+'/assets/site-0.webp','address':{'@type':'PostalAddress','addressLocality':'Ockbrook','addressRegion':'Derbyshire','addressCountry':'GB'},'areaServed':['East Midlands','Derby','Nottingham','Leicester']}
def page(slug,title,desc,body,service=False):
    path='/'+slug+'/' if slug else '/'
    url=site+path
    file=out/slug/'index.html' if slug!='404' else out/'404.html'
    file.parent.mkdir(exist_ok=True,parents=True)
    graph=[business,{'@type':'WebPage','name':title,'url':url,'about':{'@id':business['@id']},'description':desc}]
    if service:graph.append({'@type':'Service','name':title.split(' | ')[0],'url':url,'provider':{'@id':business['@id']},'areaServed':slug.split('-in-')[-1].title() if '-in-' in slug else 'East Midlands','description':desc})
    if slug:graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':u} for i,(n,u) in enumerate([('Home',site+'/'),(title,url)],1)]})
    meta='' if live and slug!='404' else '<meta name="robots" content="noindex,follow">'
    title=esc(title)+' | Fitzhugh &amp; Sons'
    file.write_text(f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{esc(desc)}">{meta}<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{site}/assets/cutaway.webp">
<link rel="icon" href="/assets/fitzhugh.png"><link rel="stylesheet" href="{stylesheet}"><script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph})}</script><script defer src="{script}"></script></head>
<body>{header}<main id="main" data-project="{esc(services[slug][4] if slug in services and slug!='homeowners' else '')}">{body}</main>{footer if slug!='contact' else footer[footer.index('<footer>'):]}{dialogs}</body></html>''')
    if slug!='404':pages.append(url)
def gallery():
    items=''.join(f'<button class="tile" data-title="{t}">{img(k,alt)}<span>{t}{icon("expand")}</span></button>' for k,t,alt in photos)
    return f'<section class="wrap block" id="gallery">{tag("On site with Fitzhugh & Sons")}<h2>Behind the build.</h2><p>Take a closer look at our foundation work in the space behind an existing home.</p><div class="gallery">{items}</div></section>'
def faq():
    qs=''.join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q,a in questions)
    return f'<section class="wrap block split">{heading("Homeowner FAQs","Common questions.")}<div class="faq">{qs}</div></section>'
def heading(a,b):return f'<div>{tag(a)}<h2>{b}</h2></div>'
def coverage():
    rows=''.join(f'<a href="/piling-in-{k}/"><span>{v[0]} <small>&amp; {v[1]}</small></span>{icon("up")}</a>' for k,v in areas.items())
    return f'''<section class="soft"><div class="wrap block split"><div>{tag('Areas covered')}<h2>Based in Derby.<br>Across the East Midlands.</h2><p>Our team works out of Ockbrook, between Derby and Nottingham. For other towns and villages, send us your postcode to check availability.</p></div><div class="locations">{rows}{quote("Ask about my area","Area enquiry","outline")}</div></div></section>'''
def cards():
    c=''.join(f'<a class="card" href="/{slug}/">{img(k)}<div><h3>{title}</h3>{icon("up")}</div><p>{text}</p></a>' for k,slug,title,text in [
    ('extension','house-extension-foundations','House extensions','From a new kitchen to a two-storey addition.'),
    ('access','restricted-access-mini-piling','Restricted access','Mini piling for narrow paths and tight gardens.'),
    ('site-3','underpinning','Underpinning','Extra support for existing foundations.'),
    ('site-1','new-build-foundations','New builds','Piling and groundworks for your new home.')])
    return f'<section class="wrap block" id="services">{tag("Domestic services")}<h2>What are you building?</h2><div class="cards">{c}</div></section>'
trade=f'''<section class="trade">{img('commercial','Illustration of a piling rig at a housing development')}<div>{tag("Builders & developers")}<h2>Need a piling subcontractor?</h2><p>Send us a tender, bring us in to review a tricky site or talk through a full foundation package.</p><div class="buttons">{link('builders','For builders')}{link('commercial-piling','Commercial piling')}</div></div></section>'''
def model():
    pins=''.join(f'<button class="pin p{i}" aria-expanded="false" aria-controls="note" aria-label="{t}" data-info="{a}">{icon("plus")}</button>' for i,(t,a) in enumerate([
    ('House extension','The new walls, roof and floor add weight. Your engineer works out the loads the foundations need to carry.'),
    ('Ground beam','This reinforced concrete beam supports the wall and spreads its weight across the piles below.'),
    ('Foundation piles','Piles transfer the load into deeper ground. Their number, length and position depend on your site and design.')]))
    return f'''<div class="diagram"><div class="model">{img("cutaway","Illustrative cutaway of a brick extension with a ground beam and concrete piles beneath it",True)}{pins}<div id="note" hidden>{close}<b></b><p></p><small>Illustration only · Not to scale</small></div></div><span class="explore">{icon("target")} Explore the foundations</span></div>'''
proof=''.join(f'<div>{icon(k)}<div><b>{a}</b><span>{b}</span></div></div>' for k,a,b in [('medal','30+ years','Industry experience'),('people','Family run','Based in Ockbrook, Derby'),('target','Restricted access','Mini piling specialists'),('paper','Free site survey','And a no-obligation quote')])
hero=f'''<section class="hero"><div class="wrap hero-inner"><div class="intro">{tag('Derby & the East Midlands')}<h1>Piling &amp;<br>foundations<br>for your home<em>.</em></h1>
<p>Our family-run team builds foundations for extensions and new homes, even where access is tight. We also specialise in underpinning.</p>
<div class="buttons">{quote('Get a free quote')}<a class="btn outline" href="#services">Our services {icon("down")}</a></div></div>{model()}</div></section>
<div class="proof"><div class="wrap">{proof}</div></div>'''
page('','Piling Contractors in Derby & the East Midlands','Domestic piling, restricted access mini piling, underpinning and commercial foundations across the East Midlands. Call Fitzhugh & Sons for a free site survey.',hero+cards()+trade+gallery()+coverage()+faq())
def banner(label,title,desc,key,kind='',cta='Get a free quote'):
    pic=img(key,'',True)
    return f'''<section class="soft"><div class="wrap block split banner"><div>{tag(label)}<h1>{title}<em>.</em></h1><p>{desc}</p>{quote(cta,kind)}</div><figure>{pic}</figure></div></section>'''
def guide(title,entries):
    rows=''.join(f'<article><span>0{i}</span><div><h3>{h}</h3><p>{p}</p></div></article>' for i,(h,p) in enumerate(entries,1))
    return f'<section class="wrap block split">{heading("Project guide",title)}<div class="guide">{rows}</div></section>'
for slug,(title,h,desc,key,kind,entries) in services.items():
    domestic=slug in domlinks
    commercial=slug=='commercial-piling'
    cta='Start a tender enquiry' if commercial else 'Get a free quote'
    body=banner('Homeowners' if domestic else 'Trade & commercial',h,desc,key,kind,cta)
    if slug=='restricted-access-mini-piling':
        body+=f'''<section class="wrap block split access-tool"><div>{tag("Access planner")}<h2>How tight is the route?</h2><p>Use any measurements you already have. Add the tightest gap and any awkward turns to your enquiry so we can plan the visit. We’ll check the full route before recommending a rig.</p></div><div class="soft measure"><label>Narrowest clear width in cm <input inputmode="decimal" type="number" min="1" max="9999" step="any" placeholder="If known" id="width"></label><fieldset><legend>What’s along the route?</legend><div><label><input type="checkbox" value="Steps">Steps</label><label><input type="checkbox" value="Tight turn">Tight turn</label><label><input type="checkbox" value="Low headroom">Low overhead space</label><label><input type="checkbox" value="Shared path">Shared path</label></div></fieldset><p id="advice" aria-live="polite">A photo looking back from the garden helps us see the approach.</p>{quote("Include in my quote","Restricted access")}</div></section>'''
    body+=guide('Before we visit.' if domestic else 'Working together.',entries)
    if not domestic:
        body+=f'<blockquote><div class="wrap">“Friendly, professional, reliable family business. Very fair pricing and deliver on time, every time.”<cite>Jerry, Owner at KDIS Construction</cite></div></blockquote>'
        body+=gallery() if commercial else trade
    elif slug=='homeowners':body+=cards()+faq()
    else:body+=gallery()+f'<div class="wrap more">{link("homeowners","All homeowner services")}{link("areas","Find your area")}</div>'
    page(slug,title,desc,body,True)
for slug,(city,county,key,desc,q,tip,local,council,url) in areas.items():
    title=f'Piling Contractors in {city} & {county}'
    body=banner(f'East Midlands / {county}',f'Piling in {city}',desc,key)
    entries=[(q,tip),('Local building control',local+f' <a href="{url}">{council} building control {icon("up")}</a>'),('Planning a commercial project?',f'For work in {city} and the wider county, include your tender deadline and the site logistics plan if you have one. '+link("commercial-piling","Commercial enquiries"))]
    page('piling-in-'+slug,title,desc,body+guide('Local project guide.',entries)+cards()+coverage(),True)
page('areas','Piling Services Across the East Midlands','Find piling contractors near you in Derby, Nottingham and Leicester. Request a survey for domestic foundations, groundworks and commercial piling.', '<div class="wrap smallhead">'+tag('Our service area')+'<h1>Where we work<em>.</em></h1></div>'+coverage()+cards())
page('our-work','Domestic Foundation Work | Project Gallery','See Fitzhugh & Sons working in a restricted garden, preparing the base and installing steel reinforcement for home foundations.',f'<div class="wrap smallhead">{tag("Project photographs")}<h1>Our work<em>.</em></h1></div>'+gallery()+trade)
page('contact','Free Piling Quote & Site Survey','Call, WhatsApp or email Fitzhugh & Sons in Ockbrook, Derby to arrange a free site survey and piling quote.',f'''<section class="wrap block split contact"><div>{tag("Contact Fitzhugh & Sons")}<h1>Talk to the team<em>.</em></h1><p>Call us about your plans or send your drawings and site postcode by WhatsApp or email.</p>{tel()}{chat()}<a href="mailto:{email}">{email}</a></div><div class="soft">{tag("Project enquiry")}<h2>Request a free quote.</h2><p>Prepare a short project brief, then choose WhatsApp or email. You can attach photos and drawings before sending.</p>{quote("Start your enquiry")}<noscript><p>Please use the contact links to request a quote.</p></noscript></div></section>''')
page('404','Page not found','Find your way back to the Fitzhugh homepage.',f'<section class="wrap block"><h1>Page not found.</h1><a class="btn" href="/">Back to home {icon("arrow")}</a></section>')
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in pages)+'</urlset>')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\n'+('Sitemap: '+site+'/sitemap.xml\n' if live else ''))
(out/'_redirects').write_text(''.join(f'/{old}{tail} /{new}/ 301\n' for old,new in [('copy-of-services','homeowners'),('copy-of-services-1','builders'),('services-3','commercial-piling')] for tail in ('','/')))
(out/'_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'self'; form-action 'self'
'''+('' if live else '  X-Robots-Tag: noindex\n')+'''/assets/*
  Cache-Control: public, max-age=3600, must-revalidate
''')
print(f'{len(pages)} pages generated, live indexing = {live}')
