#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger saneranu.se till ./dist"""
import os, json, html, shutil
from content import TJANSTER, ORTER

SITE = "https://saneranu.se"
BRAND = "SaneraNu"
KONTAKT = "info@avlusa.se"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
e = html.escape
T = {t["slug"]: t for t in TJANSTER}

CSS = """
:root{--ink:#0F1D2B;--ink2:#1B3147;--bg:#F6F4EF;--card:#fff;--line:#E3DED3;--muted:#5B6672;--acc:#E8521F;--acc2:#C9410F;--ok:#1F7A55;--r:14px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--acc2)}img,svg{display:block}
.w{max-width:1120px;margin:0 auto;padding:0 20px}
h1,h2,h3{line-height:1.15;letter-spacing:-.02em;margin:0 0 .5em}
h1{font-size:clamp(2rem,5vw,3.3rem);font-weight:800}h2{font-size:clamp(1.5rem,3vw,2.1rem);font-weight:800}h3{font-size:1.15rem}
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
.kicker i{width:8px;height:8px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 4px rgba(232,82,31,.25)}
.hero p.lead{font-size:1.15rem;color:#C9D4DF;max-width:34em}
.pts{list-style:none;padding:0;margin:22px 0 0;display:grid;gap:10px}.pts li{display:flex;gap:10px;color:#E4EBF1}.pts svg{width:22px;height:22px;flex:none;color:#7FD1A8}
.form{background:var(--card);color:var(--ink);border-radius:20px;padding:26px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.form h2{font-size:1.4rem;margin-bottom:4px}.form .sub{color:var(--muted);font-size:.92rem;margin:0 0 16px}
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
.consent{display:flex;gap:10px;font-size:.84rem;color:var(--muted);margin:16px 0}.consent input{margin-top:4px}
.form .btn{width:100%;justify-content:center;font-size:1.05rem;padding:14px}
.fs{min-height:1.2em;font-size:.9rem;margin-top:10px}.fs.err{color:#B42318}
.note{font-size:.8rem;color:var(--muted);margin-top:10px;text-align:center}
.done{text-align:center;padding:20px 0}.done .ck{width:56px;height:56px;border-radius:50%;background:#E5F4EC;color:var(--ok);display:grid;place-items:center;margin:0 auto 12px}
.done ol{text-align:left;color:var(--muted)}
section.b{padding:72px 0}section.alt{background:#fff;border-block:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:560px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px;text-decoration:none;color:inherit;display:block;transition:transform .15s,box-shadow .15s}
a.card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,29,43,.08)}
.card svg{width:40px;height:40px;color:var(--acc);margin-bottom:12px}.card p{color:var(--muted);margin:0;font-size:.95rem}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:760px){.steps{grid-template-columns:1fr}}
.steps div{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px}
.steps div:before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;margin-bottom:12px}
.steps p{color:var(--muted);margin:0}
.warn{background:#FFF6E0;border:1px solid #F1D48A;border-radius:var(--r);padding:16px 18px;font-size:.95rem}
.prose{max-width:760px}.prose li{margin:.35em 0}
.two{display:grid;grid-template-columns:1.3fr .9fr;gap:40px;align-items:start}@media(max-width:900px){.two{grid-template-columns:1fr}}
.side{position:sticky;top:84px}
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
var st=f.querySelector(".fs"),sending=false;
f.addEventListener("submit",function(ev){ev.preventDefault();if(sending)return;
 var fd=new FormData(f),d={};fd.forEach(function(v,k){d[k]=String(v).trim();});
 var err="";
 if(!d.skadedjur)err="Välj vad det gäller.";
 else if(!/^\d{3}\s?\d{2}$/.test(d.postnummer||""))err="Skriv ett giltigt postnummer (5 siffror).";
 else if(!d.namn)err="Skriv ditt namn.";
 else if(!d.telefon&&!d.epost)err="Skriv telefon eller e-post så att företaget kan nå dig.";
 else if(d.epost&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.epost))err="Kontrollera e-postadressen.";
 else if(!d.samtycke)err="Du behöver godkänna att vi hanterar förfrågan.";
 if(err){st.className="fs err";st.textContent=err;return;}
 var c=f.querySelector('input[name="skadedjur"]:checked');
 d.bransch="Sanering – "+(c?c.getAttribute("data-label"):"Övrigt");
 d.postnummer=d.postnummer.replace(/\s/g,"");d.ort=d.postnummer;
 d.domain=location.hostname||"saneranu.se";d.sida=location.pathname;
 try{d.kalla=sessionStorage.getItem("snk")||kalla();}catch(x){d.kalla=kalla();}
 delete d.samtycke;sending=true;var b=f.querySelector("button");b.disabled=true;b.textContent="Skickar…";st.className="fs";st.textContent="";
 fetch(WEBHOOK,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(d)})
 .then(function(r){if(!r.ok)throw 0;
  f.innerHTML='<div class="done" tabindex="-1"><div class="ck"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h2>Tack, förfrågan är skickad</h2><ol><li>Vi går igenom din förfrågan.</li><li>Vi undersöker om ett saneringsföretag som arbetar i ditt område kan ta emot den.</li><li>Om ett företag tar emot förfrågan kontaktar det dig. Du väljer själv om du vill gå vidare.</li></ol><p class="note">En förfrågan är inte en bokning. Vid akuta skador, kontakta också ditt försäkringsbolag och din hyresvärd eller förening.</p></div>';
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
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css?v=1">{ldj}</head><body>
<header class="top"><div class="w"><a class="logo" href="/" aria-label="SaneraNu – startsidan">{LOGO}<span>Sanera<b>Nu</b></span></a>
<nav class="nav" aria-label="Huvudmeny"><a href="/#tjanster">Tjänster</a><a href="/#sa-fungerar-det">Så fungerar det</a><a href="/om/">Om</a><a class="btn s" href="#forfragan">Skicka förfrågan</a></nav></div></header><main id="main">'''

def foot():
    tj = "".join(f'<li><a href="/{t["slug"]}/">{e(t["namn"])}</a></li>' for t in TJANSTER)
    orter = "".join(f'<li><a href="/{o["slug"]}/">Sanering {e(o["ort"])}</a></li>' for o in ORTER)
    return f'''</main><div class="mcta"><a class="btn" href="#forfragan">Skicka förfrågan</a></div>
<footer><div class="w"><div class="cols"><div><a class="logo" href="/">{LOGO}<span>Sanera<b>Nu</b></span></a>
<p>SaneraNu förmedlar förfrågningar om sanering till saneringsföretag. Vi utför inga saneringar själva och en förfrågan är inte en bokning.</p>
<ul><li><a href="/om/">Om SaneraNu</a></li><li><a href="/for-foretag/">För saneringsföretag</a></li><li><a href="/integritet/">Integritetspolicy</a></li></ul></div>
<div><h3>Tjänster</h3><ul>{tj}</ul></div><div><h3>Orter</h3><ul>{orter}</ul></div></div>
<p style="margin-top:28px">© 2026 SaneraNu</p></div></footer><script src="/site.js?v=1" defer></script></body></html>'''

def form(vald=None, ort=None):
    chips = "".join(
        f'<label><input type="radio" name="skadedjur" value="{t["slug"]}" data-label="{e(t["namn"])}"{" checked" if t["slug"]==vald else ""}><span>{e(t.get("chip", t["namn"]))}</span></label>'
        for t in TJANSTER) + '<label><input type="radio" name="skadedjur" value="ovrigt" data-label="Övrigt"><span>Annat</span></label>'
    rubrik = f"Beskriv problemet – {e(ort)}" if ort else "Beskriv problemet"
    return f'''<form class="form" id="lead" novalidate><span id="forfragan" style="position:relative;top:-90px"></span>
<h2>{rubrik}</h2><p class="sub">Det tar ungefär två minuter. Kostnadsfritt och utan förpliktelser.</p>
<label class="l" id="l-typ">Vad gäller det?</label><div class="chips" role="radiogroup" aria-labelledby="l-typ">{chips}</div>
<div class="row2"><div><label class="l" for="f-akut">Hur bråttom?</label><select id="f-akut" name="akut"><option value="akut">Akut – idag/imorgon</option><option value="vecka">Inom en vecka</option><option value="ingen">Ingen brådska</option></select></div>
<div><label class="l" for="f-fast">Typ av bostad</label><select id="f-fast" name="fastighet"><option>Lägenhet – hyresrätt</option><option>Lägenhet – bostadsrätt</option><option>Villa eller radhus</option><option>Fritidshus</option><option>Lokal eller företag</option><option>Annat</option></select></div></div>
<label class="l" for="f-pnr">Postnummer</label><input type="text" id="f-pnr" name="postnummer" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="t.ex. 118 20">
<label class="l" for="f-msg">Beskriv kort vad som hänt</label><textarea id="f-msg" name="meddelande" maxlength="2000" placeholder="t.ex. läckage under diskmaskinen, golvet har svällt"></textarea>
<label class="l" for="f-namn">Namn</label><input type="text" id="f-namn" name="namn" autocomplete="name">
<div class="row2"><div><label class="l" for="f-tel">Telefon</label><input type="tel" id="f-tel" name="telefon" autocomplete="tel"></div><div><label class="l" for="f-ep">E-post</label><input type="email" id="f-ep" name="epost" autocomplete="email"></div></div>
<div class="hp" aria-hidden="true"><label for="f-web">Webbplats</label><input type="text" id="f-web" name="webbplats" tabindex="-1" autocomplete="off"></div>
<label class="consent"><input type="checkbox" name="samtycke" value="ja"><span>Jag godkänner att SaneraNu behandlar min förfrågan och, om ett lämpligt företag finns, förmedlar den till företaget. <a href="/integritet/" target="_blank" rel="noopener">Så hanterar vi dina uppgifter</a></span></label>
<button class="btn" type="submit">Skicka förfrågan</button><div class="fs" role="status" aria-live="polite"></div>
<p class="note">En förfrågan är inte en bokning. Pris och tid bestämmer du direkt med företaget.</p></form>'''

STEPS = '''<section class="b" id="sa-fungerar-det"><div class="w"><h2>Så fungerar det</h2><div class="steps">
<div><h3>Beskriv problemet</h3><p>Fyll i formuläret på ett par minuter. Ju tydligare beskrivning, desto lättare att hitta rätt företag.</p></div>
<div><h3>Vi går igenom förfrågan</h3><p>Vi undersöker om ett saneringsföretag som arbetar med just ditt problem i ditt område kan ta emot den.</p></div>
<div><h3>Företaget kontaktar dig</h3><p>Om ett företag tar emot förfrågan hör det av sig. Du bestämmer själv om du vill gå vidare.</p></div></div></div></section>'''

FORSAKRING = '<div class="warn"><strong>Kontakta försäkringsbolaget först vid större skador.</strong> Vid vattenskada, brand och skadedjur har många hemförsäkringar jour och avtal med saneringsföretag. Bor du i hyresrätt eller bostadsrätt ska du också meddela hyresvärden eller föreningen.</div>'

def page(path, html_):
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html_)

def org_ld():
    return {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE, "logo": SITE + "/favicon.svg"}

def start():
    kort = "".join(f'<a class="card" href="/{t["slug"]}/">{ikon(t)}<h3>{e(t["namn"])}</h3><p>{e(t["kort"])}</p></a>' for t in TJANSTER)
    orter = " · ".join(f'<a href="/{o["slug"]}/">{e(o["ort"])}</a>' for o in ORTER)
    pts = "".join(f'<li>{CHECK}<span>{x}</span></li>' for x in ["Vattenskada, mögel, skadedjur, lukt, brand och saneringsstädning", "Kostnadsfritt att skicka en förfrågan", "Du väljer själv om du vill gå vidare"])
    return head("SaneraNu – snabb hjälp med sanering | Skicka en förfrågan", "Vattenskada, mögel, skadedjur, lukt eller brand? Beskriv problemet på två minuter så försöker vi koppla dig till ett saneringsföretag i ditt område.", "/", [org_ld(), {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE}]) + f'''
<section class="hero"><div class="w"><div><span class="kicker"><i></i>Sanering när det inte kan vänta</span>
<h1>Något har hänt hemma? Få hjälp med saneringen.</h1>
<p class="lead">Beskriv problemet på två minuter. Vi försöker koppla dig till ett saneringsföretag som arbetar med just din typ av skada i ditt område.</p><ul class="pts">{pts}</ul></div>
{form()}</div></section>
<section class="b" id="tjanster"><div class="w"><h2>Vad behöver saneras?</h2><p style="color:var(--muted);max-width:40em">Läs vad du kan göra direkt medan du väntar, och vad ett saneringsföretag kan hjälpa till med.</p><div class="grid">{kort}</div></div></section>
<section class="b alt"><div class="w prose">{FORSAKRING}</div></section>
{STEPS}
<section class="b alt"><div class="w"><h2>Sanering på din ort</h2><p>{orter}</p><p style="color:var(--muted)">Du kan skicka en förfrågan från hela Sverige.</p></div></section>''' + foot()

def tjanst(t):
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "SaneraNu", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": t["namn"], "item": f'{SITE}/{t["slug"]}/'}]}
    tecken = "".join(f"<li>{e(x)}</li>" for x in t["tecken"])
    nu = "".join(f"<li>{e(x)}</li>" for x in t["nu"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    andra = "".join(f'<a class="card" href="/{x["slug"]}/">{ikon(x)}<h3>{e(x["namn"])}</h3><p>{e(x["kort"])}</p></a>' for x in TJANSTER if x["slug"] != t["slug"])[:]
    orter = " · ".join(f'<a href="/{o["slug"]}/">{e(o["ort"])}</a>' for o in ORTER)
    return head(t["titel"] + " | SaneraNu", t["desc"], f'/{t["slug"]}/', [faq_ld, crumb]) + f'''
<section class="hero"><div class="w"><div><div class="crumb"><a href="/">SaneraNu</a> / {e(t["namn"])}</div><span class="kicker"><i></i>{e(t["kort"])}</span>
<h1>{e(t["h1"])}</h1><p class="lead">{e(t["ingress"])}</p></div>{form(t["slug"])}</div></section>
<section class="b"><div class="w prose">
<h2>Tecken på {e(t["namn"].lower())}</h2><ul>{tecken}</ul>
<h2>Det här kan du göra direkt</h2><ol>{nu}</ol>
<h2>Vad ett saneringsföretag gör</h2><p>{e(t["firma"])}</p>
{FORSAKRING}
<h2 style="margin-top:1.5em">Vanliga frågor</h2>{faq}
<p style="margin-top:1.5em">Sanering på din ort: {orter}</p></div></section>
{STEPS}
<section class="b alt"><div class="w"><h2>Andra typer av sanering</h2><div class="grid">{andra}</div></div></section>''' + foot()

def ortsida(o):
    kort = "".join(f'<a class="card" href="/{t["slug"]}/">{ikon(t)}<h3>{e(t["namn"])} i {e(o["ort"])}</h3><p>{e(t["kort"])}</p></a>' for t in TJANSTER)
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "SaneraNu", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Sanering " + o["ort"], "item": f'{SITE}/{o["slug"]}/'}]}
    return head(f'Sanering i {o["ort"]} – vattenskada, mögel och skadedjur | SaneraNu', f'Behöver du sanering i {o["ort"]}? Skicka en förfrågan om vattenskada, mögel, skadedjur, lukt eller brand i {o["lan"]}.', f'/{o["slug"]}/', [crumb]) + f'''
<section class="hero"><div class="w"><div><div class="crumb"><a href="/">SaneraNu</a> / Sanering {e(o["ort"])}</div><span class="kicker"><i></i>{e(o["lan"])}</span>
<h1>Sanering i {e(o["ort"])}</h1><p class="lead">Vattenskada, mögel, skadedjur eller lukt i {e(o["ort"])}? Beskriv problemet så försöker vi koppla dig till ett saneringsföretag som arbetar i ditt område.</p>
<p style="color:#9FB0C0;font-size:.95rem">Gäller bland annat {e(o["omr"])}.</p></div>{form(None, o["ort"])}</div></section>
<section class="b"><div class="w"><h2>Vad behöver saneras i {e(o["ort"])}?</h2><div class="grid">{kort}</div></div></section>
<section class="b alt"><div class="w prose">{FORSAKRING}</div></section>{STEPS}''' + foot()

def textsida(path, title, desc, body, noindex=False):
    return head(title, desc, path, noindex=noindex) + f'<section class="b"><div class="w prose">{body}</div></section>' + foot()

OM = '''<h1>Om SaneraNu</h1><p>SaneraNu hjälper privatpersoner, föreningar och fastighetsägare att snabbt skicka en förfrågan om sanering. Det gäller bland annat vattenskador, mögel, skadedjur, luktsanering, brand- och sotsanering samt saneringsstädning.</p>
<h2>Vad vi gör – och inte gör</h2><p>Vi tar emot din förfrågan, går igenom den och undersöker om ett saneringsföretag som arbetar med just ditt problem i ditt område kan ta emot den. Vi utför inga saneringar själva och kan inte garantera att ett företag tar uppdraget eller när det kan komma.</p>
<p>Avtal, pris och tidpunkt gör du alltid direkt med företaget. Det är kostnadsfritt för dig att skicka en förfrågan.</p>
<h2>Kontakt</h2><p>SaneraNu drivs av samma team som <a href="https://avlusa.se/">Avlusa.se</a>. Frågor om tjänsten eller dina uppgifter: <a href="mailto:info@avlusa.se">info@avlusa.se</a>.</p>'''

FORETAG = '''<h1>För saneringsföretag</h1><p>Arbetar ni med vattenskador, mögel, skadedjur, luktsanering, brandsanering eller saneringsstädning? SaneraNu tar emot förfrågningar från privatpersoner och fastighetsägare som behöver hjälp, ofta med kort varsel.</p>
<h2>Så fungerar samarbetet</h2><ul><li>Ni anger vilka tjänster och vilket område ni arbetar i.</li><li>Förfrågningar som passar skickas till er via e-post.</li><li>Ni kontaktar kunden direkt och lämnar offert.</li></ul>
<p>Vill ni veta mer? Mejla <a href="mailto:partner@avlusa.se?subject=Samarbete%20med%20SaneraNu">partner@avlusa.se</a> med företagsnamn, ort och vilka tjänster ni erbjuder.</p>'''

INTEGRITET = '''<h1>Integritetspolicy</h1><p>Här beskriver vi hur SaneraNu hanterar personuppgifter när du skickar en förfrågan.</p>
<h2>Personuppgiftsansvarig</h2><p>Personuppgiftsansvarig för SaneraNu är Pascal Håkansson. Kontakt: <a href="mailto:info@avlusa.se">info@avlusa.se</a>.</p>
<h2>Vilka uppgifter vi behandlar</h2><p>Namn, telefonnummer och/eller e-post, postnummer, typ av bostad, hur bråttom det är och din beskrivning av problemet.</p>
<h2>Varför</h2><p>För att hantera din förfrågan, bekräfta att vi tagit emot den och, om ett lämpligt företag finns, förmedla den till det företaget. Den rättsliga grunden är ditt samtycke, som du lämnar när du skickar formuläret.</p>
<h2>Vilka får ta del av uppgifterna</h2><p>Saneringsföretag som kan ta emot förfrågan. Vi använder även tjänsteleverantörer för drift och e-post som behandlar uppgifterna för vår räkning. Vi säljer inte dina uppgifter och använder dem inte för annan marknadsföring.</p>
<h2>Hur länge</h2><p>Förfrågningar sparas i högst 12 månader och raderas sedan.</p>
<h2>Kakor och statistik</h2><p>Webbplatsen använder inga kakor för spårning och inga analysverktyg.</p>
<h2>Dina rättigheter</h2><p>Du kan när som helst återkalla ditt samtycke, begära utdrag, rättelse eller radering genom att mejla oss. Du har även rätt att klaga hos Integritetsskyddsmyndigheten (IMY).</p>'''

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
    for o in ORTER:
        page(f'/{o["slug"]}/', ortsida(o)); urls.append(f'/{o["slug"]}/')
    page("/om/", textsida("/om/", "Om SaneraNu", "Så fungerar SaneraNu och vem som står bakom tjänsten.", OM)); urls.append("/om/")
    page("/for-foretag/", textsida("/for-foretag/", "För saneringsföretag | SaneraNu", "Ta emot förfrågningar om sanering från privatpersoner och fastighetsägare.", FORETAG)); urls.append("/for-foretag/")
    page("/integritet/", textsida("/integritet/", "Integritetspolicy | SaneraNu", "Så hanterar SaneraNu personuppgifter.", INTEGRITET)); urls.append("/integritet/")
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
