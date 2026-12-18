#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger saneranu.se till ./dist"""
import os, json, html, shutil
from content import TJANSTER, OMR, LOKALT

SITE = "https://saneranu.se"
BRAND = "SaneraNu"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
e = html.escape

CSS = """
:root{--ink:#0F1D2B;--bg:#F6F4EF;--card:#fff;--line:#E3DED3;--muted:#5B6672;--acc:#E8521F;--acc2:#C9410F;--ok:#1F7A55;--r:14px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--acc2)}svg{display:block}
.w{max-width:1120px;margin:0 auto;padding:0 20px}
h1,h2,h3{line-height:1.15;letter-spacing:-.02em;margin:0 0 .5em}
h1{font-size:clamp(2rem,5vw,3.2rem);font-weight:800}h2{font-size:clamp(1.45rem,3vw,2rem);font-weight:800}h3{font-size:1.15rem}
.top{background:var(--ink);color:#fff;position:sticky;top:0;z-index:20}
.top .w{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.logo{display:flex;align-items:center;gap:8px;color:#fff;text-decoration:none;font-weight:800;font-size:1.25rem;letter-spacing:-.02em}
.logo b{background:var(--acc);color:#fff;border-radius:6px;padding:0 7px;margin-left:2px}
.logo svg{width:28px;height:28px}
.nav{display:flex;gap:22px;align-items:center}.nav a{color:#D5DEE7;text-decoration:none;font-size:.95rem}.nav a:hover{color:#fff}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--acc);color:#fff!important;border:0;border-radius:999px;padding:12px 22px;font:inherit;font-weight:700;text-decoration:none;cursor:pointer}
.btn:hover{background:var(--acc2)}.btn.s{padding:9px 16px;font-size:.92rem}
@media(max-width:760px){.nav a:not(.btn){display:none}}
.hero{background:var(--ink);color:#fff;padding:56px 0 72px}
.hero .w{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:start}
@media(max-width:900px){.hero .w{grid-template-columns:1fr}}
.kicker{display:inline-flex;align-items:center;gap:8px;background:rgba(232,82,31,.16);color:#FFB497;border-radius:999px;padding:5px 12px;font-size:.85rem;font-weight:700;margin-bottom:18px}
.kicker i{width:8px;height:8px;border-radius:50%;background:var(--acc)}
.hero p.lead{font-size:1.15rem;color:#C9D4DF;max-width:34em}
.pts{list-style:none;padding:0;margin:22px 0 0;display:grid;gap:10px}.pts li{display:flex;gap:10px;color:#E4EBF1}.pts svg{width:22px;height:22px;flex:none;color:#7FD1A8}
.jour{margin-top:22px;border-left:3px solid #F1D48A;padding:8px 14px;color:#E4EBF1;font-size:.92rem;max-width:34em}
.form{background:var(--card);color:var(--ink);border-radius:20px;padding:26px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.form h2{font-size:1.4rem;margin-bottom:4px}.form .sub{color:var(--muted);font-size:.92rem;margin:0 0 12px}
.form label.l{display:block;font-weight:700;font-size:.9rem;margin:14px 0 6px}
.chips{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}@media(max-width:480px){.chips{grid-template-columns:repeat(2,1fr)}}
.chips label{position:relative}.chips input{position:absolute;opacity:0}
.chips span{display:block;border:1.5px solid var(--line);border-radius:10px;padding:9px 8px;font-size:.86rem;text-align:center;cursor:pointer;line-height:1.25}
.chips input:checked+span{border-color:var(--acc);background:#FFF1EA;font-weight:700}
.chips input:focus-visible+span{outline:2px solid var(--acc);outline-offset:2px}
.form input[type=text],.form input[type=tel],.form input[type=email],.form select,.form textarea{width:100%;font:inherit;font-size:16px;border:1.5px solid var(--line);border-radius:10px;padding:10px 12px;background:#fff;color:var(--ink)}
.form textarea{min-height:92px;resize:vertical}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:480px){.row2{grid-template-columns:1fr}}
.hp{position:absolute;left:-9999px}
.tip{background:#FFF6E0;border:1px solid #F1D48A;border-radius:10px;padding:10px 12px;font-size:.86rem;margin-top:8px}
.check{display:flex;gap:10px;font-size:.84rem;color:var(--muted);margin:12px 0 0}.check input{margin-top:4px;flex:none}
.info{font-size:.82rem;color:var(--muted);background:#F6F4EF;border-radius:10px;padding:10px 12px;margin:14px 0 0}
.form .btn{width:100%;justify-content:center;font-size:1.05rem;padding:14px;margin-top:14px}
.fs{min-height:1.2em;font-size:.9rem;margin-top:10px}.fs.err{color:#B42318}
.note{font-size:.8rem;color:var(--muted);margin-top:10px;text-align:center}
.done{text-align:center;padding:20px 0}.done .ck{width:56px;height:56px;border-radius:50%;background:#E5F4EC;color:var(--ok);display:grid;place-items:center;margin:0 auto 12px}
.done ol{text-align:left;color:var(--muted)}
section.b{padding:64px 0}section.alt{background:#fff;border-block:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}@media(max-width:1000px){.grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:560px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px;text-decoration:none;color:inherit;display:block;transition:transform .15s,box-shadow .15s}
a.card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,29,43,.08)}
.card svg{width:40px;height:40px;color:var(--acc);margin-bottom:12px}.card p{color:var(--muted);margin:0;font-size:.95rem}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:760px){.steps{grid-template-columns:1fr}}
.steps div{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px}
.steps div:before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;margin-bottom:12px}
.steps p{color:var(--muted);margin:0}
.warn{background:#FFF6E0;border:1px solid #F1D48A;border-radius:var(--r);padding:16px 18px;font-size:.95rem}
.prose{max-width:760px}.prose li{margin:.35em 0}.prose h2{margin-top:1.4em}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:10px 0}summary{font-weight:700;cursor:pointer}details p{color:var(--muted);margin:.6em 0 0}
.crumb{font-size:.85rem;color:#9FB0C0;margin-bottom:14px}.crumb a{color:#C9D4DF}
footer{background:var(--ink);color:#AEBBC8;padding:48px 0 28px;font-size:.92rem}
footer .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:28px}@media(max-width:760px){footer .cols{grid-template-columns:1fr}}
footer a{color:#D5DEE7;text-decoration:none}footer ul{list-style:none;padding:0;margin:0;display:grid;gap:6px}footer h3{color:#fff;font-size:1rem}
.mcta{position:fixed;left:12px;right:12px;bottom:12px;z-index:30;display:none}@media(max-width:900px){.mcta.on{display:block}}.mcta .btn{width:100%;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.25)}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
"""

JS = r"""
(function(){"use strict";
var WEBHOOK="https://vapelarm.app.n8n.cloud/webhook/leadsidor";
function kalla(){var r=document.referrer||"",q=location.search;
 if(/gclid|utm_medium=cpc/.test(q))return"annons";if(!r)return"direkt";
 try{var h=new URL(r).hostname;if(h===location.hostname)return"intern";if(/google\./.test(h))return"google-organisk";if(/bing\./.test(h))return"bing-organisk";if(/duckduckgo|yahoo|ecosia|yandex/.test(h))return"annan-sokmotor";return"hanvisning";}catch(x){return"okand";}}
try{if(!sessionStorage.getItem("snk"))sessionStorage.setItem("snk",kalla());}catch(x){}
var f=document.getElementById("lead");if(!f)return;
var st=f.querySelector(".fs"),sending=false,roll=f.querySelector("#f-roll"),tip=f.querySelector("#roll-tip");
if(roll&&tip){roll.addEventListener("change",function(){tip.hidden=roll.value!=="Hyresgäst";});}
f.addEventListener("submit",function(ev){ev.preventDefault();if(sending)return;
 var fd=new FormData(f),d={};fd.forEach(function(v,k){d[k]=String(v).trim();});
 var pnr=(d.postnummer||"").replace(/\s/g,""),err="";
 if(!d.skadedjur)err="Välj vad det gäller.";
 else if(!d.roll)err="Välj din roll.";
 else if(!/^\d{5}$/.test(pnr))err="Skriv ett giltigt postnummer (5 siffror).";
 else if(!/^(1\d|76)/.test(pnr))err="Just nu tar vi bara emot förfrågningar från Stockholms län.";
 else if(!d.meddelande||d.meddelande.length<10)err="Beskriv kort vad det gäller.";
 else if(!d.namn)err="Skriv ditt namn.";
 else if(!d.telefon&&!d.epost)err="Skriv telefon eller e-post så att företaget kan nå dig.";
 else if(d.epost&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.epost))err="Kontrollera e-postadressen.";
 else if(!d.samtycke)err="Du behöver godkänna att vi förmedlar förfrågan.";
 if(err){st.className="fs err";st.textContent=err;return;}
 var c=f.querySelector('input[name="skadedjur"]:checked');
 var p={skadedjur:d.skadedjur,bransch:"Sanering – "+(c?c.getAttribute("data-label"):"Övrigt"),akut:d.tidsram,fastighet:d.fastighet,
  postnummer:pnr,ort:pnr,namn:d.namn,telefon:d.telefon,epost:d.epost,webbplats:d.webbplats||"",
  meddelande:"Roll: "+d.roll+"\nFörsäkringsärende: "+(d.forsakring||"Vet ej")+"\nFår skickas till: "+(d.tva?"upp till två företag":"ett företag")+"\n\n"+d.meddelande,
  domain:location.hostname||"saneranu.se",sida:location.pathname};
 try{p.kalla=sessionStorage.getItem("snk")||kalla();}catch(x){p.kalla=kalla();}
 sending=true;var b=f.querySelector("button");b.disabled=true;b.textContent="Skickar…";st.className="fs";st.textContent="";
 fetch(WEBHOOK,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(p)})
 .then(function(r){if(!r.ok)throw 0;
  f.innerHTML='<div class="done" tabindex="-1"><div class="ck"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h2>Tack, förfrågan är skickad</h2><ol><li>Vi går igenom förfrågan.</li><li>Vi försöker hitta ett saneringsföretag som arbetar med just detta i ditt område.</li><li>Om ett företag tar emot förfrågan kontaktar det dig och lämnar offert. Hittar vi inget passande företag hör vi av oss.</li></ol><p class="note">En förfrågan är inte en bokning. Pris och tid bestämmer du direkt med företaget.</p></div>';
  f.querySelector(".done").focus();})
 .catch(function(){sending=false;b.disabled=false;b.textContent="Skicka förfrågan";st.className="fs err";st.textContent="Något gick fel. Försök igen om en stund.";});
});
var m=document.querySelector(".mcta");
if(m&&"IntersectionObserver" in window){new IntersectionObserver(function(es){m.classList.toggle("on",!es[0].isIntersecting&&window.scrollY>300);}).observe(f);
 window.addEventListener("scroll",function(){if(window.scrollY<300)m.classList.remove("on");},{passive:true});}
})();
"""

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="8" fill="#E8521F"/><path d="M10 17l4 4 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FAV = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect x="2" y="2" width="28" height="28" rx="8" fill="#E8521F"/><path d="M10 17l4 4 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><path d="M8 12.3l2.7 2.7L16 9.6"/></svg>'
JOUR = '<p class="jour"><strong>Pågående läcka, brand eller fara?</strong> SaneraNu är ingen jour. Ring 112 vid fara, och kontakta försäkringsbolagets skadejour eller fastighetens jour vid akuta skador.</p>'

def ikon(t):
    return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{t["ikon"]}"/></svg>'

def head(title, desc, path, ld=None, noindex=False):
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    rob = '<meta name="robots" content="noindex">' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{SITE}{path}">{rob}
<meta name="theme-color" content="#0F1D2B"><meta property="og:type" content="website"><meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css?v=2">{ldj}</head><body>
<header class="top"><div class="w"><a class="logo" href="/" aria-label="SaneraNu – startsidan">{LOGO}<span>Sanera<b>Nu</b></span></a>
<nav class="nav" aria-label="Huvudmeny"><a href="/#tjanster">Tjänster</a><a href="/#sa-fungerar-det">Så fungerar det</a><a href="/for-foretag/">För företag</a><a class="btn s" href="#forfragan">Skicka förfrågan</a></nav></div></header><main id="main">'''

def foot():
    tj = "".join(f'<li><a href="/{t["slug"]}/">{e(t["namn"])}</a></li>' for t in TJANSTER)
    lok = '<li><a href="/sanering/stockholm/">Sanering i Stockholm</a></li>' + "".join(f'<li><a href="/{s}/stockholm/">{e(n)} i Stockholm</a></li>' for s, n in LOKAL_NAMN)
    return f'''</main><div class="mcta"><a class="btn" href="#forfragan">Skicka förfrågan</a></div>
<footer><div class="w"><div class="cols"><div><a class="logo" href="/">{LOGO}<span>Sanera<b>Nu</b></span></a>
<p>SaneraNu förmedlar förfrågningar om sanering till saneringsföretag i Stockholms län. Vi utför inga saneringar själva, och en förfrågan är inte en bokning.</p>
<ul><li><a href="/om/">Om förmedlingen</a></li><li><a href="/for-foretag/">För saneringsföretag</a></li><li><a href="/kontakt/">Kontakt</a></li><li><a href="/villkor/">Villkor</a></li><li><a href="/integritet/">Integritetspolicy</a></li></ul></div>
<div><h3>Tjänster</h3><ul>{tj}</ul></div><div><h3>Stockholms län</h3><ul>{lok}</ul></div></div>
<p style="margin-top:28px">© 2026 SaneraNu</p></div></footer><script src="/site.js?v=2" defer></script></body></html>'''

LOKAL_NAMN = [(t["slug"], t["namn"]) for t in TJANSTER if t["slug"] in LOKALT]

def form(vald=None):
    chips = "".join(
        f'<label><input type="radio" name="skadedjur" value="{t["slug"]}" data-label="{e(t["namn"])}"{" checked" if t["slug"]==vald else ""}><span>{e(t["chip"])}</span></label>'
        for t in TJANSTER) + '<label><input type="radio" name="skadedjur" value="ovrigt" data-label="Annan sanering"><span>Annat</span></label>'
    return f'''<form class="form" id="lead" novalidate><span id="forfragan" style="position:relative;top:-90px"></span>
<h2>Beskriv ärendet</h2><p class="sub">Gratis och utan förpliktelser. Vi tar just nu emot förfrågningar från Stockholms län.</p>
<label class="l" id="l-typ">Vad gäller det?</label><div class="chips" role="radiogroup" aria-labelledby="l-typ">{chips}</div>
<div class="row2"><div><label class="l" for="f-fast">Typ av fastighet</label><select id="f-fast" name="fastighet"><option>Lägenhet</option><option>Villa eller radhus</option><option>Fritidshus</option><option>Flerbostadshus (hela huset)</option><option>Lokal</option><option>Annat</option></select></div>
<div><label class="l" for="f-roll">Din roll</label><select id="f-roll" name="roll"><option value="">Välj…</option><option>Äger huset</option><option>Bostadsrättsinnehavare</option><option>Hyresgäst</option><option>Styrelse i BRF</option><option>Fastighetsägare eller förvaltare</option><option>Dödsbo</option><option>Annat</option></select></div></div>
<p class="tip" id="roll-tip" hidden>Som hyresgäst är det oftast hyresvärden som ansvarar för och beställer sanering. Kontakta hyresvärden först – du kan ändå skicka en förfrågan om du vill få råd.</p>
<div class="row2"><div><label class="l" for="f-tid">När behövs det?</label><select id="f-tid" name="tidsram"><option>Inom två veckor</option><option>Inom en månad</option><option>Planerar längre fram</option></select></div>
<div><label class="l" for="f-fors">Försäkringsärende?</label><select id="f-fors" name="forsakring"><option>Nej</option><option>Ja</option><option>Vet ej</option></select></div></div>
<label class="l" for="f-pnr">Postnummer där arbetet ska göras</label><input type="text" id="f-pnr" name="postnummer" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="t.ex. 118 20">
<label class="l" for="f-msg">Beskriv omfattningen</label><textarea id="f-msg" name="meddelande" maxlength="2000" placeholder="Var finns problemet, ungefär hur stor yta och vad har du sett? Skriv inga hälsouppgifter."></textarea>
<label class="l" for="f-namn">Namn</label><input type="text" id="f-namn" name="namn" autocomplete="name">
<div class="row2"><div><label class="l" for="f-tel">Telefon</label><input type="tel" id="f-tel" name="telefon" autocomplete="tel"></div><div><label class="l" for="f-ep">E-post</label><input type="email" id="f-ep" name="epost" autocomplete="email"></div></div>
<div class="hp" aria-hidden="true"><label for="f-web">Webbplats</label><input type="text" id="f-web" name="webbplats" tabindex="-1" autocomplete="off"></div>
<p class="info"><strong>Vem får dina uppgifter?</strong> Vi skickar förfrågan till ett saneringsföretag som arbetar med just detta i ditt område. Företaget kontaktar dig och lämnar offert. Det är företaget som utför och ansvarar för arbetet.</p>
<label class="check"><input type="checkbox" name="tva" value="ja"><span>Om det första företaget inte kan ta uppdraget får förfrågan skickas till ett andra företag (högst två totalt).</span></label>
<label class="check"><input type="checkbox" name="samtycke" value="ja"><span>Jag godkänner att SaneraNu behandlar mina uppgifter och förmedlar förfrågan enligt <a href="/integritet/" target="_blank" rel="noopener">integritetspolicyn</a> och <a href="/villkor/" target="_blank" rel="noopener">villkoren</a>.</span></label>
<button class="btn" type="submit">Skicka förfrågan</button><div class="fs" role="status" aria-live="polite"></div>
<p class="note">En förfrågan är inte en bokning. Pris och tid bestämmer du direkt med företaget.</p></form>'''

STEPS = '''<section class="b" id="sa-fungerar-det"><div class="w"><h2>Så fungerar förmedlingen</h2><div class="steps">
<div><h3>Du beskriver ärendet</h3><p>Vad det gäller, var, din roll och hur omfattande det är. Det tar ett par minuter.</p></div>
<div><h3>Vi matchar med ett företag</h3><p>Vi skickar förfrågan till ett saneringsföretag som arbetar med just detta i ditt område – inte till en lång lista.</p></div>
<div><h3>Företaget kontaktar dig</h3><p>Du får en offert och bestämmer själv om du vill gå vidare. Hittar vi inget passande företag meddelar vi dig.</p></div></div></div></section>'''

def page(path, html_):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html_)

def flytt(path, till):
    page(path, f'<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={till}"><link rel="canonical" href="{till if till.startswith("http") else SITE + till}"><title>Sidan har flyttat</title><p><a href="{till}">Sidan har flyttat</a></p></html>')

def crumbs(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate((("SaneraNu", "/"),) + items)]}

def kort(t, suffix=""):
    return f'<a class="card" href="/{t["slug"]}/{suffix}">{ikon(t)}<h3>{e(t["namn"])}</h3><p>{e(t["kort"])}</p></a>'

def start():
    korten = "".join(kort(t) for t in TJANSTER)
    pts = "".join(f'<li>{CHECK}<span>{x}</span></li>' for x in ["Mögel och fukt, asbest och lukt", "Ett utvalt företag – inte en lång lista", "Gratis för dig, utan förpliktelser"])
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE, "logo": SITE + "/favicon.svg"}, {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE}]
    return head("SaneraNu – mögel, asbest och lukt i Stockholm | Skicka en förfrågan", "Mögel, asbest eller lukt som sitter kvar? Beskriv ärendet så försöker vi matcha det med ett saneringsföretag i Stockholms län. Gratis och utan förpliktelser.", "/", ld) + f'''
<section class="hero"><div class="w"><div><span class="kicker"><i></i>Förmedling i Stockholms län</span>
<h1>Mögel, asbest eller lukt? Hitta rätt saneringsföretag.</h1>
<p class="lead">Beskriv ärendet så försöker vi matcha det med ett saneringsföretag i Stockholms län som arbetar med just det. Företaget kontaktar dig och lämnar offert.</p><ul class="pts">{pts}</ul>{JOUR}</div>
{form()}</div></section>
<section class="b" id="tjanster"><div class="w"><h2>Vad gäller det?</h2><p style="color:var(--muted);max-width:42em">Läs vad som brukar ingå, vad du bör tänka på innan och vad som påverkar priset.</p><div class="grid">{korten}</div></div></section>
{STEPS}
<section class="b alt"><div class="w prose"><h2>Därför finns SaneraNu</h2><p>Det kan vara svårt att veta vilket företag som gör vad – särskilt när det gäller asbest, där det krävs tillstånd, eller fukt, där orsaken behöver hittas innan man sanerar. Vi frågar efter det som företagen behöver veta för att kunna bedöma uppdraget och skickar förfrågan vidare till ett företag i taget.</p><p>Vi är en förmedlingstjänst och utför inga saneringar själva. <a href="/om/">Läs mer om förmedlingen</a> eller se <a href="/sanering/stockholm/">sanering i Stockholms län</a>.</p></div></section>''' + foot()

def tjanst(t):
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    sek = "".join(f"<h2>{e(h)}</h2>{b}" for h, b in t["sektioner"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    lok = f'<p>Gäller det Stockholms län? Läs mer om <a href="/{t["slug"]}/stockholm/">{e(t["namn"].lower())} i Stockholm</a>.</p>' if t["slug"] in LOKALT else '<p>Vi tar emot förfrågningar från hela <a href="/sanering/stockholm/">Stockholms län</a>.</p>'
    andra = "".join(kort(x) for x in TJANSTER if x["slug"] != t["slug"])
    return head(t["titel"] + " | SaneraNu", t["desc"], f'/{t["slug"]}/', [faq_ld, crumbs((t["namn"], f'/{t["slug"]}/'))]) + f'''
<section class="hero"><div class="w"><div><div class="crumb"><a href="/">SaneraNu</a> / {e(t["namn"])}</div><span class="kicker"><i></i>{e(t["kort"])}</span>
<h1>{e(t["h1"])}</h1><p class="lead">{e(t["ingress"])}</p>{JOUR}</div>{form(t["slug"])}</div></section>
<section class="b"><div class="w prose">{sek}{lok}
<h2>Vanliga frågor</h2>{faq}</div></section>
{STEPS}
<section class="b alt"><div class="w"><h2>Andra tjänster</h2><div class="grid">{andra}</div></div></section>''' + foot()

def lokal(t):
    return head(f'{t["namn"]} i Stockholm – skicka en förfrågan | SaneraNu', f'{t["namn"]} i Stockholms län? Beskriv ärendet så försöker vi matcha det med ett saneringsföretag i ditt område. Gratis och utan förpliktelser.', f'/{t["slug"]}/stockholm/', [crumbs((t["namn"], f'/{t["slug"]}/'), ("Stockholm", f'/{t["slug"]}/stockholm/'))]) + f'''
<section class="hero"><div class="w"><div><div class="crumb"><a href="/">SaneraNu</a> / <a href="/{t["slug"]}/">{e(t["namn"])}</a> / Stockholm</div><span class="kicker"><i></i>Stockholms län</span>
<h1>{e(t["namn"])} i Stockholm</h1><p class="lead">Beskriv ärendet så försöker vi matcha det med ett saneringsföretag som arbetar med {e(t["namn"].lower())} i ditt område.</p>{JOUR}</div>{form(t["slug"])}</div></section>
<section class="b"><div class="w prose"><h2>{e(t["namn"])} i Stockholms län</h2>{LOKALT[t["slug"]]}
<h2>Område</h2><p>Vi tar emot förfrågningar från {e(OMR)}.</p>
<h2>Läs mer</h2><p>Vad som brukar ingå, vad du bör tänka på innan och vad som påverkar priset: <a href="/{t["slug"]}/">{e(t["namn"])}</a>.</p></div></section>{STEPS}''' + foot()

def stockholm():
    korten = "".join(kort(t, "stockholm/" if t["slug"] in LOKALT else "") for t in TJANSTER)
    return head("Sanering i Stockholm – mögel, asbest och lukt | SaneraNu", "Behöver du sanering i Stockholms län? Skicka en förfrågan om mögel, asbest, lukt eller fuktutredning så försöker vi matcha den med ett lokalt företag.", "/sanering/stockholm/", [crumbs(("Sanering i Stockholm", "/sanering/stockholm/"))]) + f'''
<section class="hero"><div class="w"><div><div class="crumb"><a href="/">SaneraNu</a> / Sanering i Stockholm</div><span class="kicker"><i></i>Stockholms län</span>
<h1>Sanering i Stockholm</h1><p class="lead">Mögel, asbest, lukt eller fukt i Stockholms län? Beskriv ärendet så försöker vi matcha det med ett saneringsföretag i ditt område.</p>{JOUR}</div>{form()}</div></section>
<section class="b"><div class="w"><h2>Vad gäller det?</h2><div class="grid">{korten}</div></div></section>
<section class="b alt"><div class="w prose"><h2>Område</h2><p>Vi tar emot förfrågningar från {e(OMR)}.</p><p>Vi kan inte lova att ett företag kan ta varje uppdrag. Om vi inte hittar ett passande företag meddelar vi dig.</p></div></section>{STEPS}''' + foot()

def textsida(path, title, desc, body, noindex=False):
    return head(title, desc, path, noindex=noindex) + f'<section class="b"><div class="w prose">{body}</div></section>' + foot()

OM = '''<h1>Om förmedlingen</h1><p>SaneraNu hjälper privatpersoner, bostadsrättsföreningar och fastighetsägare i Stockholms län att hitta ett saneringsföretag för mögel och fukt, asbest och lukt.</p>
<h2>Så arbetar vi</h2><ul><li>Du beskriver ärendet i formuläret.</li><li>Vi går igenom förfrågan och skickar den till ett saneringsföretag som arbetar med just detta i ditt område.</li><li>Om du har valt det, och det första företaget inte kan ta uppdraget, kan förfrågan gå till ett andra företag. Aldrig fler än två.</li><li>Om vi inte hittar ett passande företag meddelar vi dig.</li></ul>
<h2>Vad vi inte gör</h2><p>Vi utför inga saneringar, lämnar inga offerter och är ingen jour. Avtal, pris och tidpunkt gör du direkt med företaget, och det är företaget som ansvarar för arbetet. Vi kan inte garantera att ett företag tar uppdraget eller när det kan komma.</p>
<h2>Hur vi tjänar pengar</h2><p>Tjänsten är gratis för dig. Saneringsföretagen betalar för de förfrågningar de tar emot.</p>
<h2>Skadedjur?</h2><p>Gäller det skadedjur som vägglöss, kackerlackor eller råttor? Använd vår systertjänst <a href="https://avlusa.se/">Avlusa.se</a>.</p>'''

FORETAG = '''<h1>För saneringsföretag</h1><p>SaneraNu förmedlar förfrågningar om mögel och fukt, asbest och lukt från privatpersoner, bostadsrättsföreningar och fastighetsägare i Stockholms län.</p>
<h2>Så fungerar samarbetet</h2><ul><li>Ni anger vilka tjänster och vilka postnummer ni tar uppdrag i.</li><li>Förfrågningar som passar skickas till er – i första hand exklusivt till ett företag.</li><li>Ni kontaktar kunden direkt och lämnar offert.</li><li>Ni betalar bara för förfrågningar som levererats enligt avtal. Dubbletter, felaktiga kontaktuppgifter och förfrågningar utanför ert område eller er tjänst krediteras.</li></ul>
<h2>Pilot</h2><p>Vi startar med ett fåtal företag. De första förfrågningarna är kostnadsfria så att ni kan bedöma kvaliteten innan ni bestämmer er. Ingen bindningstid.</p>
<h2>Vad vi behöver från er</h2><p>Organisationsnummer och F-skatt, ansvarsförsäkring, tjänster och område, kontaktperson och faktureringsuppgifter. För asbestsanering behöver vi veta att ni har tillstånd för asbestrivning.</p>
<h2>Ansök om att bli partner</h2><p><a class="btn" href="mailto:partner@avlusa.se?subject=Partneransökan%20SaneraNu&body=Företag%3A%20%0AOrganisationsnummer%3A%20%0ATjänster%20(mögel%2Ffukt%2C%20asbest%2C%20lukt)%3A%20%0AOmråde%20%2F%20postnummer%3A%20%0AKontaktperson%3A%20%0ATelefon%3A%20%0A">Mejla en partneransökan</a></p><p>Eller skriv till <a href="mailto:partner@avlusa.se">partner@avlusa.se</a>.</p>'''

KONTAKT = '''<h1>Kontakt</h1><p>Vill du skicka en förfrågan om sanering? Använd <a href="/#forfragan">formuläret</a> – då får vi de uppgifter som behövs för att hitta rätt företag.</p>
<h2>Frågor om tjänsten eller dina uppgifter</h2><p>Mejla <a href="mailto:info@avlusa.se?subject=SaneraNu">info@avlusa.se</a>. SaneraNu drivs av samma team som Avlusa.se.</p>
<h2>Saneringsföretag</h2><p>Mejla <a href="mailto:partner@avlusa.se?subject=SaneraNu">partner@avlusa.se</a> eller läs mer på <a href="/for-foretag/">För företag</a>.</p>
<h2>Akut skada eller fara?</h2><p>SaneraNu är ingen jour. Ring 112 vid fara. Vid akuta skador, kontakta ditt försäkringsbolags skadejour eller fastighetens jour.</p>'''

VILLKOR = '''<h1>Villkor</h1><p>Dessa villkor gäller när du skickar en förfrågan via saneranu.se.</p>
<h2>Tjänsten</h2><p>SaneraNu är en kostnadsfri förmedlingstjänst. Vi tar emot din förfrågan och försöker matcha den med ett saneringsföretag. Vi utför inga saneringar och lämnar inga offerter.</p>
<h2>Ingen garanti</h2><p>Vi kan inte garantera att ett företag tar emot förfrågan, när det kontaktar dig eller vilket pris det erbjuder. Om vi inte hittar ett passande företag meddelar vi dig.</p>
<h2>Avtal och ansvar</h2><p>Ett eventuellt avtal ingås direkt mellan dig och saneringsföretaget. Företaget ansvarar för offert, utförande, garantier och eventuella tillstånd. SaneraNu är inte part i avtalet och ansvarar inte för företagets arbete.</p>
<h2>Antal företag</h2><p>Förfrågan skickas i första hand till ett företag. Endast om du har valt det i formuläret kan den skickas till ytterligare ett företag, högst två totalt.</p>
<h2>Dina uppgifter</h2><p>Uppgifterna är dina och lämnas av dig frivilligt. Lämna inga hälsouppgifter eller andra känsliga uppgifter i fritextfältet. Hur vi behandlar personuppgifter framgår av <a href="/integritet/">integritetspolicyn</a>.</p>
<h2>Ändringar</h2><p>Vi kan uppdatera villkoren. Den version som gällde när du skickade förfrågan gäller för den förfrågan.</p>'''

INTEGRITET = '''<h1>Integritetspolicy</h1><p>Här beskriver vi hur SaneraNu hanterar personuppgifter när du skickar en förfrågan.</p>
<h2>Personuppgiftsansvarig</h2><p>Personuppgiftsansvarig för SaneraNu är Pascal Håkansson. Kontakt: <a href="mailto:info@avlusa.se">info@avlusa.se</a>.</p>
<h2>Vilka uppgifter vi behandlar</h2><p>Namn, telefonnummer och/eller e-post, postnummer, typ av fastighet, din roll, tidsram, om det är ett försäkringsärende och din beskrivning av ärendet.</p>
<h2>Varför och med vilket stöd</h2><p>För att hantera din förfrågan, matcha den med ett saneringsföretag och kontakta dig om det behövs. Den rättsliga grunden är ditt samtycke, som du lämnar när du skickar formuläret. Du kan när som helst återkalla det.</p>
<h2>Mottagare</h2><p>Ett saneringsföretag som kan ta uppdraget, och om du har valt det ytterligare ett. Företaget blir själv ansvarigt för de uppgifter det tar emot. Vi använder även leverantörer för drift och e-post som behandlar uppgifterna för vår räkning. Vi säljer inte dina uppgifter och använder dem inte för annan marknadsföring.</p>
<h2>Hur länge</h2><p>Förfrågningar sparas i högst 12 månader och raderas sedan.</p>
<h2>Kakor och statistik</h2><p>Webbplatsen använder inga kakor för spårning och inga analysverktyg.</p>
<h2>Dina rättigheter</h2><p>Du har rätt att begära tillgång, rättelse eller radering, att invända och att återkalla ditt samtycke. Mejla oss. Du kan också klaga hos Integritetsskyddsmyndigheten (IMY).</p>'''

def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for name, body in (("site.css", CSS.strip()), ("site.js", JS.strip()), ("favicon.svg", FAV)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(body)
    page("/", start())
    urls = ["/"]
    for t in TJANSTER:
        page(f'/{t["slug"]}/', tjanst(t)); urls.append(f'/{t["slug"]}/')
        if t["slug"] in LOKALT:
            page(f'/{t["slug"]}/stockholm/', lokal(t)); urls.append(f'/{t["slug"]}/stockholm/')
    page("/sanering/stockholm/", stockholm()); urls.append("/sanering/stockholm/")
    for p, ti, de, bo in (("/om/", "Om förmedlingen | SaneraNu", "Så fungerar SaneraNu och vad vi gör och inte gör.", OM),
                          ("/for-foretag/", "För saneringsföretag | SaneraNu", "Ta emot förfrågningar om mögel, asbest och lukt i Stockholms län.", FORETAG),
                          ("/kontakt/", "Kontakt | SaneraNu", "Kontakta SaneraNu.", KONTAKT),
                          ("/villkor/", "Villkor | SaneraNu", "Villkor för att skicka en förfrågan via SaneraNu.", VILLKOR),
                          ("/integritet/", "Integritetspolicy | SaneraNu", "Så hanterar SaneraNu personuppgifter.", INTEGRITET)):
        page(p, textsida(p, ti, de, bo)); urls.append(p)
    # Gamla adresser från första versionen
    flytt("/skadedjur/", "https://avlusa.se/")
    for gammal in ("/vattenskada/", "/brandsanering/", "/saneringsstadning/", "/sanering-goteborg/", "/sanering-malmo/", "/sanering-uppsala/", "/sanering-vasteras/"):
        flytt(gammal, "/")
    flytt("/sanering-stockholm/", "/sanering/stockholm/")
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(textsida("/404.html", "Sidan finns inte | SaneraNu", "Sidan finns inte.", '<h1>Sidan finns inte</h1><p><a href="/">Till startsidan</a></p>', noindex=True))
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, "CNAME"), "w") as fh:
        fh.write("saneranu.se\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("klart:", len(urls), "sidor")

if __name__ == "__main__":
    main()
