#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger saneranu.se till ./dist"""
import os, json, html, shutil
from content import TJANSTER, OMR, LOKALT
from national import NEW_SERVICES, NEW_DETAILS, NEW_CONTEXT, RELATED, PRIMARY, GROUPS, COUNTIES, REGIONS, ASSETS
import base64
from local_seo import DATA as LOCAL_DATA, ALL as LOCAL_ALL
from knowledge import GUIDES, BY_GUIDE, CATEGORIES, guide, FHM as FHM_SOURCE, RAD2, OVK2, PCB as PCB_SOURCE, KOV as KOV_SOURCE
import partner
TJANSTER = TJANSTER + NEW_SERVICES
BY_SLUG = {t["slug"]:t for t in TJANSTER}

# Demand-led editorial content: Keyword Planner Sweden, December 2026.
# New guides retain the existing service codes and lead intake.
KRYPG = ("Boverket – fuktrisker med krypgrund","https://www.boverket.se/sv/byggande/forebygg-fel-brister-skador/risker-byggande/risker-fuktskador/fuktrisker-for-grund/krypgrund/")
DEMAND_GUIDES = [
 guide("avfuktning-krypgrund","Avfuktning av krypgrund – utredning, installation och kostnad","Fukt och inomhusmiljö","fuktutredning",
 "Fukt i krypgrunden? Läs vad en fuktutredning och en offert på avfuktning bör innehålla. Skicka en förfrågan om hjälp med krypgrunden.",
 "Börja med att få fuktkällan och befintliga skador bedömda. Be en specialist jämföra åtgärdsalternativ och ta reda på om installation och uppföljning kan ingå.",
 [("Varför kan krypgrunden bli fuktig?","En uteluftsventilerad krypgrund kan få förhöjd fukt när varm uteluft kyls av i det svalare utrymmet. Fukt från marken eller vatten utifrån kan också behöva undersökas. Be utredaren skilja mellan möjliga fuktkällor."),
 ("När räcker inte en avfuktare?","Om material redan är påverkat eller vatten kommer in behöver en fackperson bedöma om andra åtgärder också behövs. Ett köp av en avfuktare är inte samma sak som en färdig utredning eller sanering."),
 ("Vad kostar avfuktning av krypgrund?","Be om separata poster för inspektion, eventuell behandling av material, utrustning, installation, elarbete, uppföljning och återkommande drift. Grundens storlek och åtkomst påverkar kalkylen. Jämför samma omfattning i olika offerter."),
 ("Så beskriver du ditt uppdrag","Ange att det gäller krypgrund och om du vill ha en fuktutredning, en bedömning av befintlig avfuktare eller förslag på installation. SaneraNu försöker hitta rätt företag; vi kan inte lova att installation erbjuds i ditt område.")],
 ["Grundens ungefärliga storlek och åtkomst","Lukt, synliga förändringar eller tidigare fuktrapport","Eventuell befintlig avfuktare","Om du vill ha utredning eller offert på åtgärd"],[KRYPG,KOV_SOURCE],["fuktutredning-eller-sanering","kostnad-mogelsanering"]),
 guide("svartmogel-sanering","Svartmögel – när behövs professionell sanering?","Fukt och inomhusmiljö","mogelsanering",
 "Svarta fläckar i badrum, på vind eller trä? Så skiljer du en ytlig missfärgning från ett problem som behöver undersökas och jämför en saneringsoffert.",
 "Utseendet räcker inte för att avgöra vad en missfärgning är eller vilken åtgärd som behövs. Beskriv fuktförhållanden, plats och omfattning för företaget.",
 [("På vilka ytor har det uppstått?","Ange om du sett fläckarna på fog, vägg, trä, tak eller bakom inredning. En specialist kan behöva bedöma både materialet och den bakomliggande orsaken."),
 ("När bör jag begära en bedömning?","Återkommande missfärgningar, problem efter en läcka eller förändringar på svårtillgängliga byggnadsdelar är skäl att efterfråga en utredning. Undvik att bearbeta material innan du vet vad som orsakat problemet."),
 ("Frågor för en offert på svartmögelsanering","Be utföraren förklara vad som ska undersökas, vilka material som berörs, om sanering eller materialbyte föreslås och hur resultatet kan följas upp. Begär ett pris för den definierade arbetsomfattningen."),
 ("Vad behöver företaget veta?","Beskriv var problemet finns, om det återkommer och om en fuktskada tidigare konstaterats. Du kan ange om det gäller snabb hjälp eller en planerad bedömning. Lämna inte medicinska uppgifter i formuläret.")],
 ["Utrymme och material","Hur länge fläckarna funnits","Om problemet återkommit","Tidigare fuktutredning eller reparation"],[FHM_SOURCE,KOV_SOURCE],["tecken-pa-mogel","kostnad-mogelsanering","avfuktning-krypgrund"]),
 guide("kostnad-radonsanering","Vad kostar radonsanering? Så jämför du offerter","Pris och offert","radonsanering",
 "Jämför radonsaneringens kostnad utifrån mätning, radonkälla, åtgärd, installation och efterkontroll. Skicka en kostnadsfri förfrågan.",
 "Priset kan inte bedömas enbart utifrån ett radonvärde. Be om ett förslag som förklarar källan, åtgärdens omfattning och hur resultatet ska följas upp.",
 [("Vad ska föregå en offert?","Samla mätprotokoll, byggnadstyp och tidigare åtgärder. Låt specialisten bedöma om ytterligare mätning eller undersökning behövs innan priset fastställs."),
 ("Jämför föreslagna åtgärder","En åtgärd mot markradon behöver inte vara lämplig om källan i stället är ett byggmaterial. Be om motivering för vilken metod som föreslås och vilka ingrepp den kräver."),
 ("Kostnader utöver själva installationen","Fråga om projektering, installation, eventuella bygg- och elarbeten, service och löpande drift. Be att tillägg och vad som inte ingår anges skriftligt."),
 ("Vad ska dokumenteras efteråt?","Fråga hur utföraren följer upp resultatet, om ny mätning ingår och vad som händer om åtgärden inte uppnår det resultat som avtalats.")],
 ["Mätprotokoll och mätperiod","Villa, BRF eller annan fastighet","Eventuell tidigare radonåtgärd","Önskad tidplan"],[RAD2,KOV_SOURCE],["hog-radonhalt","jamfor-saneringsofferter"]),
 guide("ventilationsrengoring-villa","Ventilationsrengöring i villa – tjänst och pris","Fukt och inomhusmiljö","ventilationssanering",
 "Behöver ventilationskanalerna rengöras? Läs skillnaden mellan rengöring, service och sanering och vad en offert bör omfatta.",
 "Beskriv om du önskar vanligt underhåll, felsökning av lukt och luftflöden eller sanering efter en skada. Företaget behöver bedöma vilket uppdrag som är relevant.",
 [("Vilket ventilationssystem gäller det?","Ange om du vet vilken typ av system huset har och om det finns servicehandlingar. Det underlättar bedömningen av vilka kanaler och komponenter som kan behöva kontrolleras."),
 ("Rengöring är inte alltid sanering","Vid normalt underhåll efterfrågas rengöring och service. Vid förorening efter exempelvis brand eller fuktskada kan en annan kompetens och arbetsomfattning behövas. Lukt kan också ha andra orsaker än smuts i kanalerna."),
 ("Vad kostar ventilationsrengöring?","Be om en specificerad offert för de kanaler, don och komponenter som ingår, eventuell kontroll av luftflöden samt tillägg för svår åtkomst. Fråga om återställning, injustering eller rapport ingår."),
 ("Skicka rätt förfrågan","Välj ventilation och skriv om det gäller rengöring i villa, service eller skadesanering. SaneraNu försöker matcha förfrågan till en lämplig utförare; vanlig rengöring och service erbjuds bara om en relevant partner finns.")],
 ["Systemtyp om den är känd","Antal rum och fastighetstyp","Underhåll, luktproblem eller skada","Tidigare serviceprotokoll"],[OVK2,KOV_SOURCE],["ventilation-ovk","lukt-i-bostaden"])
]
for g in DEMAND_GUIDES:
    g["published"]="2026-12-21"
    GUIDES.append(g)
    BY_GUIDE[g["slug"]]=g
CITIES = [("stockholm","Stockholm","Stockholms län")] + REGIONS
CITY_NAMES = {slug:name for slug,name,_ in CITIES}
CITY_REGIONS = {slug:region for slug,_,region in CITIES}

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

/* Warm, editorial visual system; all pages keep the existing content and URLs. */
:root{--ink:#172D37;--bg:#F7F6F1;--card:#fff;--line:#DEDCD3;--muted:#51616A;--acc:#C94C28;--acc2:#A83B1C;--ok:#34705C;--r:16px}
html{scroll-behavior:smooth;scroll-padding-top:90px}
body{font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:16px;line-height:1.6}
.w{max-width:1210px;padding-inline:28px}
h1,h2{letter-spacing:-.045em}h1{font-size:clamp(2.4rem,4.4vw,4.3rem);line-height:1.04;font-weight:760}h2{font-size:clamp(1.7rem,2.7vw,2.5rem);line-height:1.15}
.top{background:#FDFCF8;color:var(--ink);border-bottom:1px solid var(--line);box-shadow:none}
.top .w{height:74px}.logo{color:var(--ink);font-size:1.55rem;font-weight:820;letter-spacing:-.065em;gap:7px}.logo b{margin:0;padding:0;background:none;color:var(--acc);border-radius:0}.logo svg{width:29px;height:29px}.nav a{color:var(--ink);font-weight:550}.nav a:hover{color:var(--acc2)}
.btn{border-radius:10px;padding:13px 22px;background:var(--acc);font-weight:700}.btn.s{padding:10px 17px}
.hero{background:var(--bg);color:var(--ink);padding:56px 0 42px}.hero .w{grid-template-columns:1.12fr .88fr;gap:44px;align-items:start}
.kicker{background:none;color:var(--ok);font-size:.82rem;text-transform:uppercase;letter-spacing:.07em;padding:0;margin-bottom:16px}.kicker i{background:var(--ok)}
.hero p.lead{font-size:1.08rem;color:var(--muted);max-width:34em;margin:19px 0}
.pts{gap:7px;margin:17px 0 0}.pts li{color:var(--ink);font-size:.94rem}.pts svg{color:var(--ok);width:20px;height:20px}
.jour{color:var(--muted);border-left:2px solid #D2AE51;font-size:.84rem;margin-top:18px;padding:4px 11px}
.hero-photo{display:block;width:100%;height:230px;object-fit:cover;object-position:58% 50%;border-radius:14px;margin-top:23px;background:#E6E4DB}
.form{border:1px solid var(--line);box-shadow:0 12px 36px rgba(23,45,55,.07);border-radius:20px;padding:28px;min-width:0}
.form h2{font-size:1.65rem;letter-spacing:-.035em;margin-bottom:9px}
.form .sub{font-size:.9rem;margin-bottom:20px}.form label.l{font-size:.88rem;margin:14px 0 7px}
.form input[type=text],.form input[type=tel],.form input[type=email],.form select,.form textarea{border:1px solid #CFCFC5;border-radius:8px;background:#FDFCF9}
.form input:focus,.form textarea:focus,.form select:focus{border-color:var(--acc);outline:2px solid #C94C282B;outline-offset:1px}
.chips{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.chips span{min-height:77px;display:flex;align-items:center;gap:11px;padding:11px;text-align:left;border-radius:10px;font-size:.94rem;background:#F9F8F3;font-weight:650}
.chips span svg{width:30px;height:30px;flex:none;color:var(--acc)}
.chips input:checked+span{background:#FFF0E8;border-color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc)}
.form .btn{border-radius:9px;font-size:1rem;margin-top:16px}
.form [hidden]{display:none!important}.form-step{margin:0}.progress{display:flex;align-items:center;gap:6px;margin:7px 0 18px}.progress span{height:4px;background:#E6E4DC;flex:1;border-radius:3px}.progress span.active{background:var(--acc)}
.step-label{font-size:.79rem;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);font-weight:650;margin-bottom:6px}
.form-heading{font-size:1.18rem;letter-spacing:-.025em;line-height:1.25;margin:0 0 10px}.form-actions{display:flex;align-items:center;gap:10px}.form-actions .back{border:0;background:none;color:var(--muted);font:inherit;font-weight:650;cursor:pointer;padding:12px 4px;white-space:nowrap}.form-actions .btn{flex:1}
.form .note{font-size:.8rem;margin:9px 0 0}.fs:empty{display:none}.fs{padding:8px 0;min-height:auto}.form-status{margin:12px 0 0}
.trust-band{background:#E8EDE6;padding:23px 0;border-block:1px solid #DADFD6}.trust-band .w{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.trust-band strong{display:block;font-size:.97rem}.trust-band small{display:block;color:var(--muted);font-size:.86rem}
section.b{padding:65px 0}section.alt{background:#fff}.section-head{display:flex;align-items:end;justify-content:space-between;gap:24px;margin-bottom:25px}.section-head h2{margin-bottom:0}.section-head p{max-width:390px;color:var(--muted);margin:0;font-size:.96rem}
.grid{gap:15px}.card{padding:24px 20px;border-radius:12px;box-shadow:none}.card h3{margin-top:12px;letter-spacing:-.02em;font-size:1.12rem}.card svg{width:38px;height:38px;margin-bottom:14px;color:var(--acc)}
.card-link{display:block;margin-top:16px;color:var(--acc2);font-size:.83rem;font-weight:700}.steps{gap:28px}.steps div{padding:0 25px 0 0;border:none;border-right:1px solid var(--line);border-radius:0;background:transparent}.steps div:last-child{border:0}.steps div:before{background:#E5EBE4;color:var(--ok);font-size:.9rem;width:39px;height:39px}.steps h3{font-size:1.14rem;margin-bottom:7px}
.why{background:#E9EEE7}.why .w{display:grid;grid-template-columns:.9fr 1.1fr;gap:52px;align-items:start}.why h2{max-width:15ch}.why .copy p:first-child{margin-top:0}
.crumb,.crumb a{color:var(--muted)}footer{background:var(--ink);color:#D4DEE0}footer .logo{color:white}footer .logo b{color:#FF9775}footer .logo svg{color:#FF9775}footer a{color:#DCE7E7}
.prose a:not(.btn){text-underline-offset:3px}.mcta .btn{border-radius:9px}
@media(max-width:900px){.hero .w{grid-template-columns:1fr;gap:24px}.hero{padding:30px 0 34px}.hero-photo{height:205px}.hero h1{max-width:18ch}.why .w{grid-template-columns:1fr;gap:14px}}
@media(max-width:760px){.top .w{height:62px}.w{padding-inline:19px}.top .logo{font-size:1.35rem}.hero h1{font-size:2.55rem}.hero p.lead{font-size:1rem}.form{padding:20px}.hero-photo{display:none}.home-hero .pts{display:none}.trust-band .w{grid-template-columns:1fr;gap:12px}.section-head{display:block}.section-head p{margin-top:8px}.steps div{border-right:0;border-bottom:1px solid var(--line);padding:0 0 20px}.steps div:last-child{padding-bottom:0}section.b{padding:43px 0}.why .w{gap:12px}.mcta{bottom:calc(10px + env(safe-area-inset-bottom))}}
@media(max-width:480px){.chips span{min-height:65px;padding:9px;gap:7px;font-size:.87rem}.chips span svg{width:25px;height:25px}.form-actions{gap:7px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}


/* Stage 1: a more editorial homepage, with a coherent photo-led service grid. */
.home-hero{padding:53px 0 42px;background:#F7F6F1}
.home-hero .w{grid-template-columns:minmax(0,1fr) minmax(0,.88fr);grid-template-areas:"intro form" "media form";gap:24px 54px;align-items:start;grid-template-rows:auto 1fr}
.hero-intro{grid-area:intro;min-width:0}.hero-form-wrap{grid-area:form;min-width:0}.hero-media{grid-area:media;margin:0;min-width:0;position:relative}
.home-hero h1{max-width:15ch;font-size:clamp(2.6rem,4.6vw,4.25rem);line-height:1.04;margin-bottom:0}
.home-hero .lead{max-width:37em;margin:19px 0 0}
.home-hero .hero-photo{height:clamp(220px,23vw,300px);margin:0;border-radius:17px;object-position:58% 50%}
.hero-media figcaption{font-size:.77rem;color:var(--muted);margin:8px 0 0}
.home-hero .form{padding:29px;box-shadow:0 12px 35px rgba(23,45,55,.07)}
.hero-form-wrap .jour{margin-top:19px;max-width:none;padding-left:13px}
.home-hero .form .sub{margin-bottom:20px}
.hero-note{background:#E7EDE5;border-block:1px solid #D9DED4;padding:22px 0}
.hero-note .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:25px}
.hero-note .proof{display:flex;gap:12px;align-items:flex-start}
.hero-note .proof svg{color:var(--ok);flex:none;width:24px;height:24px;margin-top:3px}
.hero-note strong{display:block;font-size:.95rem;line-height:1.3}
.hero-note small{display:block;font-size:.85rem;line-height:1.4;color:var(--muted);margin-top:4px}
.home-services{background:#FDFCF8}.home-services .section-head{margin-bottom:26px}
.home-services .grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:19px}
.photo-card{padding:0;overflow:hidden;border:1px solid var(--line);border-radius:14px;background:#FFF;display:flex;flex-direction:column}
.photo-card .photo{width:100%;height:166px;display:block;object-fit:cover;background:#E6E4DC}
.photo-card .card-body{padding:20px 19px 18px;display:flex;flex-direction:column;flex:1}
.photo-card h3{margin:0 0 8px;font-size:1.13rem;line-height:1.25}
.photo-card p{font-size:.91rem;line-height:1.5;margin:0 0 19px}
.photo-card .card-link{display:flex;justify-content:space-between;align-items:center;margin-top:auto;border-top:1px solid var(--line);padding-top:13px}
.photo-card .card-link span{font-size:1.1rem;line-height:1}
.home-process{background:#F7F6F1}
.home-process .steps{margin-top:28px;gap:26px}
.home-process .steps div{padding:0 26px 0 0}
.home-process .steps div:before{border:1px solid #D4DBD0}
.home-process .steps h3{margin-bottom:8px}
.why .w{align-items:center}.why h2{font-size:clamp(2rem,4vw,3.2rem);line-height:1.05;max-width:14ch}
.why .copy a:not(.btn){color:var(--acc2)}
.final-cta{background:var(--ink);color:#fff;padding:44px 0}
.final-cta .w{display:flex;justify-content:space-between;align-items:center;gap:32px}
.final-cta h2{font-size:clamp(1.7rem,3vw,2.4rem);margin-bottom:8px;color:#fff}
.final-cta p{color:#D0DCDE;margin:0;max-width:39em}.final-cta .btn{flex:none}
@media(max-width:1050px){.home-hero .w{gap:20px 30px}.home-services .grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.home-hero{padding:30px 0 35px}.home-hero .w{grid-template-columns:minmax(0,1fr);grid-template-areas:"intro" "form" "media";grid-template-rows:auto;gap:22px}.home-hero h1{max-width:18ch}.home-hero .hero-photo{display:block;height:230px}.hero-media figcaption{margin-top:6px}.home-hero .form{padding:25px}.hero-note .w{gap:17px}}
@media(max-width:600px){.home-hero h1{font-size:2.55rem;max-width:16ch}.home-hero .lead{font-size:1rem;margin-top:14px}.home-hero .kicker{margin-bottom:12px}.home-hero .form{padding:19px}.home-hero .hero-photo{height:195px}.hero-note .w{grid-template-columns:1fr;gap:15px}.home-services .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:11px}.photo-card .photo{height:116px}.photo-card .card-body{padding:13px 12px}.photo-card h3{font-size:.99rem}.photo-card p{font-size:.83rem;margin-bottom:13px}.photo-card .card-link{font-size:.79rem;padding-top:10px}.home-process .steps div{padding:0 0 19px}.final-cta .w{display:block}.final-cta .btn{margin-top:22px;width:100%;justify-content:center}}
@media(max-width:360px){.home-services .grid{grid-template-columns:1fr}}


/* Lead form, stage 2: clear progression and contextual qualification. */
.form .step-label{display:flex;justify-content:space-between;align-items:center;gap:8px;letter-spacing:0;text-transform:none;font-weight:650;font-size:.82rem}
.form .step-label strong{color:var(--ink);font-weight:750}
.form .form-heading{font-size:1.28rem;margin:0 0 6px}
.form .field-help{color:var(--muted);font-size:.84rem;margin:3px 0 10px;line-height:1.5}
.form .l .optional{font-weight:400;color:var(--muted)}
.form .selection-summary{background:#EDF1EB;border:1px solid #D9E1D6;border-radius:10px;padding:12px 14px;margin:12px 0;color:var(--ink);font-size:.87rem;line-height:1.5}
.form .selection-summary strong{display:block;color:var(--ok);font-size:.79rem;margin-bottom:3px}
.form .summary-edit{border:0;background:transparent;color:var(--acc2);text-decoration:underline;font:inherit;font-weight:650;padding:0;cursor:pointer;margin-top:5px}
.form .form-actions{align-items:stretch;margin-top:15px}
.form .form-actions .btn{margin:0;min-height:48px}
.form .form-actions .back{border:1px solid var(--line);border-radius:8px;padding:10px 12px;min-height:48px}
.form .fs.err{padding:9px 11px;background:#FDF1EE;border:1px solid #EAC9C0;border-radius:8px;margin:12px 0 0;font-size:.9rem}
.form [aria-invalid=true]{border-color:#B42318!important}
.form .check{padding:7px 0;align-items:flex-start;line-height:1.45}
.form .check input{width:19px;height:19px;accent-color:var(--ok);margin:1px 0 0}
.form .check.required-check{border-top:1px solid var(--line);padding-top:12px;color:var(--ink)}
.form .done{text-align:left;padding:10px 0}
.form .done .ck{margin:0 0 14px}
.form .done h2{line-height:1.2}
.form .done ol{padding-left:1.3em;margin:16px 0}
.form .done li{margin:8px 0}
.form .done .note{text-align:left}
.form .done a{color:var(--acc2);font-weight:650}
@media(max-width:600px){.form .form-heading{font-size:1.2rem}.form .form-actions .btn{min-width:0;padding:12px 8px}.form .form-actions .back{padding:10px}.form .chips span{min-height:64px}.form .field-help{font-size:.82rem}}

/* One persistent urgency control, shared by every form step. */
.form .timing-group{border:0;padding:0;margin:0 0 16px;min-width:0}
.form .timing-group legend{font-weight:750;font-size:.88rem;margin-bottom:7px;padding:0}
.form .timing-options{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}
.form .timing-options label{display:flex;align-items:center;gap:8px;min-height:44px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:#F9F8F3;font-size:.84rem;font-weight:650;line-height:1.3;cursor:pointer}
.form .timing-options input{flex:none;width:18px;height:18px;margin:0;accent-color:var(--ok)}
.form .timing-options .is-urgent{background:#FFF4EE;color:var(--acc2);border-color:#E5C5B9}
.form .timing-options .is-urgent input{accent-color:var(--acc)}
.form .timing-options label:has(input:checked){border-color:var(--ok);background:#EAF1E9;box-shadow:inset 0 0 0 1px var(--ok)}
.form .timing-options .is-urgent:has(input:checked){border-color:var(--acc);background:#FFEEE6;box-shadow:inset 0 0 0 1px var(--acc)}
.form .timing-options label:focus-within{outline:2px solid var(--acc);outline-offset:2px}
.form .timing-group .field-help{margin:5px 0 0}
@media(max-width:600px){.form .timing-options label{font-size:.8rem;padding:8px;gap:6px;min-height:46px}.form .timing-group{margin-bottom:13px}}

/* Trust section and practical FAQ, unique to SaneraNu. */
.partner-trust{background:#E7EDE5;border-block:1px solid #D9DED4}
.partner-trust .w{display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,1.18fr);gap:64px;align-items:start}
.partner-trust h2{max-width:16ch;font-size:clamp(2rem,4vw,3.15rem);line-height:1.07}
.partner-trust .intro p{color:var(--muted);max-width:32em}
.partner-trust .intro a{color:var(--acc2);font-weight:700;text-decoration:none}
.partner-trust .intro a:hover{text-decoration:underline}
.partner-criteria{display:grid;gap:0;margin:0;padding:0;list-style:none;background:#FCFCF8;border:1px solid #D5DDD3;border-radius:16px;overflow:hidden}
.partner-criteria li{display:flex;align-items:flex-start;gap:14px;padding:20px 23px;border-bottom:1px solid #DEE4DB}
.partner-criteria li:last-child{border-bottom:0}
.partner-criteria svg{color:var(--ok);flex:none;width:24px;height:24px;margin-top:3px}
.partner-criteria h3{margin:0 0 4px;font-size:1.08rem;letter-spacing:-.02em}
.partner-criteria p{margin:0;color:var(--muted);font-size:.92rem;line-height:1.5}
.home-faq{background:#FDFCF8}
.home-faq .w{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:65px;align-items:start}
.home-faq .faq-intro h2{max-width:14ch;line-height:1.1}
.home-faq .faq-intro p{color:var(--muted);max-width:27em}
.home-faq .faq-intro a{color:var(--acc2);font-weight:700}
.home-faq details{border-radius:0;border:0;border-bottom:1px solid var(--line);background:transparent;padding:16px 0;margin:0}
.home-faq details:first-child{border-top:1px solid var(--line)}
.home-faq summary{display:flex;align-items:center;justify-content:space-between;gap:15px;font-weight:720;list-style:none;color:var(--ink);font-size:1rem}
.home-faq summary::-webkit-details-marker{display:none}
.home-faq summary:after{content:"+";font-size:1.5rem;color:var(--ok);line-height:1;flex:none}
.home-faq details[open] summary:after{content:"−"}
.home-faq details p{margin:10px 24px 0 0;max-width:55em;color:var(--muted)}
.home-process .process-link{margin:26px 0 0;color:var(--acc2);font-weight:700}
.home-process .process-link a{color:inherit;text-underline-offset:3px}
@media(max-width:820px){.partner-trust .w,.home-faq .w{grid-template-columns:minmax(0,1fr);gap:23px}.partner-trust h2,.home-faq .faq-intro h2{max-width:none}.partner-criteria li{padding:16px}.home-faq details p{margin-right:0}}


/* Stage 4: a stronger editorial identity and direct paths to help. */
:root{--ink:#17352f;--bg:#f4f3ed;--muted:#52635d;--line:#dce1d8;--acc:#bc4426;--acc2:#963318;--ok:#28664f;--r:15px}
body{background:var(--bg)}.w{max-width:1280px;padding-inline:36px}
.top{background:#fff;box-shadow:0 2px 12px #16392b0a}.top .w{height:78px}.logo{font-size:1.75rem;color:#17352f}.nav{gap:25px}.nav a{font-size:.92rem;font-weight:650}.nav .acute-nav{color:var(--acc2);display:inline-flex!important;align-items:center;gap:7px;white-space:nowrap}.acute-nav:before{content:"";width:8px;height:8px;border-radius:50%;background:var(--acc);flex:none}.nav .btn{border-radius:8px}.btn{border-radius:8px}.btn:hover{background:var(--acc2)}
.home-hero{position:relative;background:#17372f;color:#fff;padding:0;overflow:hidden}.home-hero .w{position:relative;grid-template-columns:minmax(0,1.14fr) minmax(0,.86fr);grid-template-areas:"intro form" "media form";grid-template-rows:auto 1fr;gap:0 46px;align-items:start;padding-block:44px 42px}.home-hero .hero-intro{padding:9px 0 25px;z-index:1}.home-hero .kicker{color:#c8e0cb;text-transform:none;font-size:.96rem;letter-spacing:0;font-weight:600;margin-bottom:19px}.home-hero .kicker i{background:#b4d7b6}.home-hero h1{font-size:clamp(2.8rem,4.8vw,4.05rem);font-weight:770;letter-spacing:-.055em;line-height:1.02;max-width:none;color:#fff}.home-hero h1 em{font-style:normal;color:#c2dbba}.home-hero p.lead{font-size:1.07rem;line-height:1.55;color:#e0e8df;max-width:35em;margin:19px 0}.hero-actions{display:flex;align-items:center;flex-wrap:wrap;gap:18px;margin-top:22px}.hero-actions .acute-action{display:inline-flex;gap:10px;align-items:center;color:#fff;background:var(--acc);border-radius:8px;text-decoration:none;padding:12px 18px;font-weight:750}.hero-actions .acute-action:hover{background:#a5361e}.hero-actions .acute-action svg{width:20px;height:20px;flex:none}.hero-actions .quiet-link{font-weight:650;color:#fff;text-underline-offset:4px}.home-hero .hero-media{overflow:hidden;border-radius:14px;height:100%;min-height:235px;max-height:420px;align-self:stretch;background:#27483b}.home-hero .hero-photo{height:100%;min-height:235px;max-height:420px;object-fit:cover;object-position:68% 58%;border-radius:0}.hero-media figcaption{position:absolute;bottom:0;left:0;right:0;color:#fff;background:linear-gradient(transparent,#112b21bf);padding:30px 14px 9px;margin:0;font-size:.72rem}.home-hero .hero-form-wrap{align-self:start;z-index:2}.home-hero .form{padding:27px 28px;border:none;border-radius:15px;box-shadow:0 20px 46px #0b241e3d}.home-hero .form h2{font-size:1.8rem;letter-spacing:-.045em}.home-hero .form .sub{margin-bottom:13px;font-size:.85rem}.home-hero .form .progress{margin-bottom:13px}.home-hero .form .timing-group{margin-bottom:12px}.home-hero .form .timing-options label{min-height:43px}.home-hero .form .chips{gap:8px;grid-template-columns:repeat(2,minmax(0,1fr))}.home-hero .form .chips span{min-height:55px;padding:8px 10px;background:white;border-radius:7px}.home-hero .form .chips span svg{width:26px;height:26px}.home-hero .form .chips input:checked+span{background:#fcece5}.home-hero .form .chips label:last-child{grid-column:span 2}.home-hero .form .note{font-size:.76rem}.home-hero .jour{font-size:.81rem;color:#e2eee2;border-left-color:#cd9f74;margin-top:15px;padding-left:13px;line-height:1.45}.home-hero .jour strong{color:white}
.hero-note{background:#fff;padding:24px 0;border:0;border-bottom:1px solid var(--line)}.hero-note .w{gap:24px}.hero-note .proof{align-items:center}.hero-note .proof svg{width:29px;height:29px;padding:3px;background:#e6efe2;border-radius:50%;margin:0}.hero-note strong{font-size:.98rem}.hero-note small{font-size:.84rem}
section.b{padding:74px 0}.home-services{background:#f4f3ed}.section-head{margin-bottom:29px}.section-head h2,.home-process h2,.home-faq h2{font-size:clamp(2rem,4vw,3rem);font-weight:760;letter-spacing:-.05em}.section-head p{max-width:420px}.home-services .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.home-services .photo-card{display:grid;grid-template-columns:41% 59%;border:1px solid #dfe1d9;min-height:205px;border-radius:12px;box-shadow:0 5px 16px #16382b06}.home-services .photo-card .photo{height:100%;min-height:205px;object-fit:cover}.home-services .card-body{padding:23px 20px 18px}.home-services .photo-card h3{font-size:1.37rem;letter-spacing:-.035em}.home-services .photo-card p{font-size:.93rem;line-height:1.5}.home-services .card-link{font-size:.85rem;padding-top:10px;color:var(--acc2)}.service-extra{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:22px;color:var(--muted);font-size:.92rem}.service-extra a{color:var(--acc2);font-weight:700;text-decoration:none}
.urgent-band{background:#f9eae1;border-block:1px solid #ebd5c6;padding:29px 0}.urgent-band .w{display:grid;grid-template-columns:1fr auto;align-items:center;gap:28px}.urgent-copy{display:flex;align-items:center;gap:19px}.urgent-symbol{display:grid;place-items:center;flex:none;width:52px;height:52px;border-radius:12px;background:#f0d7c8;color:var(--acc2)}.urgent-symbol svg{width:28px;height:28px}.urgent-copy h2{font-size:1.55rem;letter-spacing:-.03em;margin:0 0 5px}.urgent-copy p{margin:0;color:#65534a;font-size:.94rem}.urgent-band .btn{white-space:nowrap}
.home-process{background:#fff}.home-process .steps{gap:17px;margin-top:28px}.home-process .steps div{background:#f4f6f0;border:1px solid #e1e6db;border-radius:12px;padding:25px;position:relative}.home-process .steps div:before{background:#254b3b;color:white;border:0;border-radius:9px;font-size:1rem;margin-bottom:23px}.home-process .steps div:last-child{border:1px solid #e1e6db}.home-process .steps h3{font-size:1.25rem}.home-process .steps p{font-size:.94rem}.home-process .process-link a{display:inline-flex;text-decoration:none}.home-process .process-link a:hover{text-decoration:underline}
.partner-trust{background:#204236;color:#fff;border:0}.partner-trust .intro h2{max-width:13ch;color:white}.partner-trust .intro p{color:#d8e6d9}.partner-trust .intro a{color:#d8e9c9}.partner-criteria{background:#2b4d40;border:1px solid #527061;color:white;border-radius:12px}.partner-criteria li{border-color:#527061;padding:20px 23px}.partner-criteria svg{color:#c8e4ba}.partner-criteria p{color:#d5e3d4}.partner-criteria h3{color:white}
.knowledge{background:#f4f3ed}.knowledge .knowledge-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.guide-link{display:flex;flex-direction:column;justify-content:space-between;gap:14px;min-height:135px;text-decoration:none;padding:19px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}.guide-link:hover{border-color:var(--ok);color:var(--ok)}.guide-link strong{font-size:1.07rem;line-height:1.3}.guide-link span{font-size:.84rem;color:var(--acc2);font-weight:700}.home-faq{background:#fff;border-block:1px solid var(--line)}.home-faq .faq-intro h2{max-width:16ch}.home-faq summary:after{color:var(--acc2)}
.partner-recruit{background:#e2eadc;padding:35px 0}.partner-recruit .w{display:flex;justify-content:space-between;align-items:center;gap:35px}.partner-recruit h2{font-size:1.7rem;margin:0 0 6px}.partner-recruit p{margin:0;color:var(--muted);max-width:53em}.partner-recruit .btn{background:var(--ink);flex:none}.partner-recruit .btn:hover{background:#2c5745}.final-cta{background:#17372f;padding:47px 0}.final-cta h2{font-size:clamp(2rem,3.8vw,3rem)}.final-cta p{color:#d4e5d6}footer{background:#112e26;padding-top:36px;border-top:1px solid #466356}footer .cols{grid-template-columns:1.3fr 1fr 1fr;gap:32px}.mcta .btn{background:var(--acc)}
@media(max-width:1050px){.w{padding-inline:26px}.nav{gap:16px}.home-hero .w{gap:0 28px}.home-hero .form{padding:22px}.home-hero h1{font-size:clamp(2.7rem,5.3vw,3.8rem)}.home-services .card-body{padding:18px 15px}.home-services .photo-card h3{font-size:1.15rem}}
@media(max-width:900px){.nav a:not(.btn):not(.acute-nav){display:none}.home-hero .w{grid-template-columns:minmax(0,1fr);grid-template-areas:"intro" "form" "media";grid-template-rows:auto auto auto;gap:20px;padding-block:27px 28px}.home-hero .hero-intro{padding:0}.home-hero h1{max-width:16ch}.home-hero .hero-media{height:260px;min-height:0}.home-hero .hero-photo{min-height:0}.home-hero .form{max-width:none}.home-hero .jour{margin-bottom:0}.home-services .photo-card{grid-template-columns:38% 62%;min-height:180px}.home-services .photo-card .photo{min-height:180px}.home-services .photo-card p{font-size:.87rem}.knowledge .knowledge-row{grid-template-columns:repeat(2,minmax(0,1fr))}.partner-trust .w,.home-faq .w{gap:22px}.home-process .steps div{padding:21px}.hero-note .w{gap:16px}.hero-note .proof{align-items:flex-start}}
@media(max-width:600px){.w{padding-inline:18px}.top .w{height:63px;gap:8px}.top .logo{font-size:1.4rem;gap:4px}.top .logo svg{width:24px;height:24px}.nav{gap:10px}.nav .btn{font-size:.76rem;padding:9px 10px}.nav .acute-nav{font-size:.78rem;gap:5px}.acute-nav:before{width:6px;height:6px}.home-hero .w{gap:17px;padding-block:23px}.home-hero .kicker{margin-bottom:13px;font-size:.83rem}.home-hero h1{font-size:clamp(2.25rem,8.5vw,3rem);line-height:1.02;max-width:none}.home-hero p.lead{font-size:.95rem;margin:13px 0}.hero-actions{margin-top:16px;gap:15px}.hero-actions .acute-action{font-size:.9rem;padding:10px 12px}.hero-actions .quiet-link{font-size:.87rem}.home-hero .form{padding:19px 16px}.home-hero .form h2{font-size:1.55rem}.home-hero .form .chips span{font-size:.85rem;min-height:53px;padding:7px 8px}.home-hero .form .chips span svg{height:23px;width:23px}.home-hero .form .timing-options label{min-height:43px;padding:7px 8px}.home-hero .hero-media{height:195px}.hero-note{padding:19px 0}.hero-note .w{gap:14px}.hero-note .proof svg{width:24px;height:24px}.hero-note small{margin-top:3px}.hero-note strong{font-size:.91rem}section.b{padding:44px 0}.home-services .grid{grid-template-columns:1fr;gap:12px}.home-services .photo-card{grid-template-columns:37% 63%;min-height:145px}.home-services .photo-card .photo{min-height:145px}.home-services .card-body{padding:14px 13px}.home-services .photo-card h3{font-size:1.11rem}.home-services .photo-card p{font-size:.83rem;margin-bottom:10px}.home-services .card-link{font-size:.78rem}.service-extra{align-items:flex-start;flex-direction:column;gap:5px}.urgent-band{padding:23px 0}.urgent-band .w{grid-template-columns:1fr;gap:15px}.urgent-copy{align-items:flex-start;gap:13px}.urgent-symbol{width:41px;height:41px}.urgent-symbol svg{width:22px;height:22px}.urgent-copy h2{font-size:1.35rem}.urgent-copy p{font-size:.88rem}.urgent-band .btn{justify-content:center}.home-process .steps div{padding:19px;display:grid;grid-template-columns:39px 1fr;gap:0 13px}.home-process .steps div:before{grid-row:span 2;margin-bottom:0;width:36px;height:36px}.home-process .steps h3{font-size:1.09rem}.home-process .steps p{font-size:.88rem}.partner-criteria li{padding:16px}.knowledge .knowledge-row{gap:10px}.guide-link{padding:14px;min-height:117px}.guide-link strong{font-size:.97rem}.guide-link span{font-size:.79rem}.partner-recruit .w{display:block}.partner-recruit .btn{margin-top:17px}.final-cta{padding:34px 0}footer .cols{grid-template-columns:1fr;gap:20px}}
@media(max-width:345px){.nav .btn{display:none}.home-hero .form .chips span{font-size:.8rem}.home-hero .form .chips span svg{width:20px;height:20px}}


/* Warm Scandinavian daylight palette — no dark green surfaces. */
:root{--ink:#243443;--bg:#f6f4f0;--muted:#52616c;--line:#dedfdb;--acc:#bd4729;--acc2:#963318;--ok:#426477}
.top{background:#fff;box-shadow:0 2px 12px #2434430a}.logo{color:var(--ink)}.top .nav a{color:var(--ink)}.top .nav .acute-nav{color:var(--acc2)}.top .nav .btn{color:#fff!important}
.home-hero{background:#f0ede7;color:var(--ink);border-bottom:1px solid #e4dfd6}
.home-hero .kicker{color:#536370}.home-hero .kicker i{background:var(--acc)}
.home-hero h1{color:#253644}.home-hero h1 em{color:#466078}
.home-hero p.lead{color:#52616c}.hero-actions .quiet-link{color:#263b4b}
.home-hero .hero-media{background:#ddd8ce}.home-hero .hero-media figcaption{background:linear-gradient(transparent,#24303eb8)}
.home-hero .form{border:1px solid #e0ddd7;box-shadow:0 15px 40px #27394914}.home-hero .jour{color:#55616a;border-color:#bc8c71}.home-hero .jour strong{color:#293b4a}
.hero-note{background:#fff}.hero-note .proof svg{color:#4b6a7c;background:#e8eef1}
.home-services,.knowledge{background:#f6f4f0}
.home-process .steps div{background:#eef1f2;border-color:#dbe2e6}.home-process .steps div:last-child{border-color:#dbe2e6}.home-process .steps div:before{background:#38576d;color:white}
.partner-trust{background:#e8eef1;color:var(--ink);border-block:1px solid #dce4e8}.partner-trust .intro h2{color:var(--ink)}.partner-trust .intro p{color:#52616c}.partner-trust .intro a{color:#354f63}.partner-criteria{background:#fff;border-color:#d4dfe6;color:var(--ink);box-shadow:0 8px 26px #263e4d07}.partner-criteria li{border-color:#e0e6ea}.partner-criteria h3{color:var(--ink)}.partner-criteria svg{color:#426477}.partner-criteria p{color:var(--muted)}
.partner-recruit{background:#ebe7de}.partner-recruit .btn{background:#354f63}.partner-recruit .btn:hover{background:#263c4b}
.final-cta{background:#e6edf1;color:var(--ink)}.final-cta h2{color:var(--ink)}.final-cta p{color:#52616c}
footer{background:#263746;color:#dce4e9;border-color:#425563}footer .logo{color:#fff}footer .logo b{color:#ff9775}footer a{color:#dee7ed}
.form .timing-options label:has(input:checked){border-color:#496b81;background:#eaf1f5;box-shadow:inset 0 0 0 1px #496b81}
.form .timing-options .is-urgent:has(input:checked){border-color:var(--acc);background:#ffeee6;box-shadow:inset 0 0 0 1px var(--acc)}
.form .selection-summary{background:#edf1f3;border-color:#d7e1e6}.form .done .ck{background:#e8eef1}


/* Stage 5: focused, photo-led service and regional landing pages. */
.service-hero{background:#f0ede7;padding:34px 0 30px;border-bottom:1px solid #e4dfd6}.service-hero .w{grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);grid-template-areas:"copy form" "photo form";grid-template-rows:auto 1fr;gap:18px 48px;align-items:start}.service-copy{grid-area:copy;min-width:0}.service-hero .crumb{margin:0 0 18px;font-size:.81rem}.service-hero .crumb a{text-underline-offset:3px}.service-hero .kicker{color:#536370;text-transform:none;font-size:.88rem;letter-spacing:0;margin:0 0 10px}.service-hero .kicker i{background:var(--acc)}.service-hero h1{font-size:clamp(2.5rem,4.2vw,3.8rem);line-height:1.04;letter-spacing:-.05em;max-width:16ch;margin:0}.service-hero h1 em{font-style:normal;color:#466078}.service-hero p.lead{font-size:1.04rem;line-height:1.6;margin:16px 0;max-width:39em}.service-hero .hero-actions{margin-top:19px}.service-hero .hero-actions .quiet-link{font-size:.92rem}.service-hero .hero-form-wrap{grid-area:form;min-width:0}.service-hero .form{padding:27px 28px;border:1px solid #e0ddd7;border-radius:15px;box-shadow:0 15px 40px #27394914}.service-hero .form h2{font-size:1.8rem;letter-spacing:-.045em}.service-hero .form .sub{margin-bottom:13px;font-size:.85rem}.service-hero .form .progress{margin-bottom:13px}.service-hero .form .timing-group{margin-bottom:12px}.service-hero .form .chips{gap:8px}.service-hero .form .chips span{min-height:55px;padding:8px 10px;background:white;border-radius:7px}.service-hero .form .chips span svg{width:26px;height:26px}.service-hero .form .chips input:checked+span{background:#fcece5}.service-hero .form .chips label:last-child{grid-column:span 2}.service-hero .form .note{font-size:.76rem}.service-hero .jour{font-size:.81rem;margin:14px 0 0;border-color:#bc8c71;color:#55616a;line-height:1.45;max-width:none}.service-hero .jour strong{color:var(--ink)}.service-photo{grid-area:photo;position:relative;overflow:hidden;border-radius:13px;margin:0;align-self:stretch;min-height:224px;height:100%;max-height:380px;background:#dcd8ce}.service-photo img{width:100%;height:100%;min-height:224px;max-height:380px;object-fit:cover;display:block}.service-photo figcaption{position:absolute;bottom:0;left:0;right:0;margin:0;padding:24px 12px 9px;background:linear-gradient(transparent,#24303eb8);color:#fff;font-size:.73rem}
.service-nav{border-bottom:1px solid var(--line);background:#fff}.service-nav .w{display:flex;gap:25px;align-items:center;padding-block:15px;flex-wrap:wrap}.service-nav a{color:var(--ink);font-weight:680;font-size:.9rem;text-decoration:none}.service-nav a:hover{text-decoration:underline;color:var(--acc2)}.service-nav .nav-cta{margin-left:auto;color:var(--acc2)}
.service-content{background:#fff}.service-content .w{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,.8fr);gap:65px;align-items:start}.service-content h2,.service-price h2,.service-faq h2,.region-services h2{font-size:clamp(1.95rem,3.4vw,2.7rem);line-height:1.1;letter-spacing:-.045em}.service-article .article-block{padding:0 0 26px;margin:0 0 24px;border-bottom:1px solid var(--line)}.service-article .article-block:last-child{padding-bottom:0;margin:0;border-bottom:0}.service-article h2{margin-bottom:14px}.service-article p,.service-article li{color:var(--muted);max-width:69ch}.service-article ul{padding-left:1.3em}.service-article li{margin:8px 0}.service-article a{text-underline-offset:3px}.service-article .safety-panel{padding:22px;border-radius:10px;border:1px solid #ecd3c5;background:#fbefe7;margin-bottom:25px}.service-article .safety-panel h2{font-size:1.4rem;margin-bottom:8px;color:#8f361e}.service-article .safety-panel p{margin:0;color:#594b45}.service-side{position:sticky;top:106px;display:grid;gap:17px}.service-side .side-card{border:1px solid #dae1e4;background:#f1f5f6;border-radius:12px;padding:23px}.service-side .side-card h3{font-size:1.35rem;letter-spacing:-.03em}.service-side p{font-size:.92rem;color:var(--muted);margin:8px 0 16px}.service-side .btn{width:100%;justify-content:center}.service-side ul{list-style:none;padding:0;display:grid;gap:13px;margin:15px 0 22px}.service-side ul li{display:flex;align-items:flex-start;gap:9px;font-size:.92rem;color:var(--ink)}.service-side ul svg{width:20px;height:20px;flex:none;color:var(--ok);margin-top:2px}.service-side .area-card{padding:19px;border:1px solid var(--line);border-radius:11px;background:#fff}.service-side .area-card p{margin:5px 0 10px}.service-side .area-card a{font-size:.9rem;font-weight:700;color:var(--acc2);text-decoration:none}
.service-price{background:#edf1f3;border-block:1px solid #dfe5e7}.service-price .price-layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:start}.service-price .price-layout p{color:var(--muted);max-width:42em}.price-factors{display:grid;gap:11px;margin:22px 0 0}.price-factors .factor{display:grid;grid-template-columns:minmax(105px,.75fr) minmax(0,1.25fr);gap:15px;border-top:1px solid #d6dfe4;padding-top:12px}.factor strong{font-size:.98rem}.factor span{font-size:.92rem;color:var(--muted)}.quote-card{background:white;border:1px solid #d7dfe3;border-radius:13px;padding:27px}.quote-card h3{font-size:1.4rem;letter-spacing:-.03em;margin:0 0 12px}.quote-card ul{margin:0 0 17px;padding-left:1.25em;color:var(--muted)}.quote-card li{margin:8px 0}.quote-card p{font-size:.88rem;margin:8px 0 16px}.quote-card .btn{display:flex;justify-content:center;width:100%}.source-links{font-size:.83rem;color:var(--muted);margin-top:21px}.source-links a{color:#38576d;text-underline-offset:2px}
.service-faq{background:#fff}.service-faq .w{display:grid;grid-template-columns:minmax(0,.75fr) minmax(0,1.25fr);gap:55px}.service-faq h2{margin-bottom:12px}.service-faq .faq-intro p{color:var(--muted)}.service-faq details{border:0;border-radius:0;background:transparent;border-bottom:1px solid var(--line);margin:0;padding:17px 0}.service-faq details:first-child{border-top:1px solid var(--line)}.service-faq summary{display:flex;justify-content:space-between;align-items:center;gap:13px;list-style:none}.service-faq summary::-webkit-details-marker{display:none}.service-faq summary:after{content:"+";font-size:1.4rem;line-height:1;color:var(--acc2)}.service-faq details[open] summary:after{content:"−"}.service-faq details p{font-size:.95rem;margin:9px 18px 0 0}.service-related{background:#f6f4f0}.service-related .grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.service-related .photo-card .photo{height:170px}.service-related .photo-card h3{font-size:1.21rem}.region-services{background:#f6f4f0}.region-services .grid{grid-template-columns:repeat(4,minmax(0,1fr))}.region-services .photo-card .photo{height:160px}.region-area .area-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:36px;align-items:start}.region-area .areas{padding:23px;border:1px solid var(--line);background:#fff;border-radius:12px}.region-area h3{margin:0 0 11px}.region-area p{color:var(--muted)}
@media(max-width:1020px){.service-hero .w{gap:18px 30px}.service-hero .form{padding:22px}.service-content .w{gap:32px}.service-price .price-layout{gap:25px}.region-services .grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.service-hero .w{grid-template-columns:minmax(0,1fr);grid-template-areas:"copy" "form" "photo";grid-template-rows:auto auto auto;gap:20px}.service-hero .hero-form-wrap{max-width:none}.service-photo{height:235px;max-height:235px;min-height:0}.service-photo img{height:100%;min-height:0;max-height:none}.service-content .w,.service-price .price-layout,.service-faq .w,.region-area .area-grid{grid-template-columns:minmax(0,1fr);gap:25px}.service-side{position:static;grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}.service-nav .w{gap:14px}.service-nav .nav-cta{margin-left:0}.service-related .grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.service-hero{padding:23px 0}.service-hero h1{font-size:clamp(2.2rem,8.5vw,3rem);max-width:none}.service-hero p.lead{font-size:.95rem;margin:12px 0}.service-hero .crumb{font-size:.75rem;margin-bottom:12px}.service-hero .form{padding:19px 16px}.service-hero .form h2{font-size:1.55rem}.service-hero .form .chips span{min-height:53px;font-size:.85rem;padding:7px 8px}.service-hero .form .chips span svg{width:23px;height:23px}.service-photo{height:190px;max-height:190px}.service-nav .w{gap:10px 18px;padding-block:12px}.service-nav a{font-size:.83rem}.service-side{grid-template-columns:1fr}.service-side .side-card,.quote-card{padding:20px}.service-article .article-block{padding-bottom:19px;margin-bottom:19px}.service-price .price-factors .factor{grid-template-columns:minmax(0,1fr);gap:3px}.service-faq details p{margin-right:0}.service-related .grid,.region-services .grid{grid-template-columns:1fr;gap:12px}.service-related .photo-card,.region-services .photo-card{display:grid;grid-template-columns:37% 63%}.service-related .photo-card .photo,.region-services .photo-card .photo{height:100%;min-height:140px}.service-related .photo-card .card-body,.region-services .photo-card .card-body{padding:13px}.service-related .photo-card h3,.region-services .photo-card h3{font-size:1.05rem}.service-related .photo-card p,.region-services .photo-card p{font-size:.82rem}}


/* National catalogue: compact expandable service options and grouped browsing. */
.top .nav{gap:19px}.form .chips.primary-chips,.form .chips.secondary-chips{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}.home-hero .form .chips label:last-child,.service-hero .form .chips label:last-child{grid-column:auto}.form .chips span{min-width:0;overflow-wrap:anywhere}.form .chips span svg{flex:none}.form .more-services{border:1px solid #dce1df;background:#f8f8f5;margin:9px 0 0;padding:0;border-radius:8px;overflow:hidden}.form .more-services summary{display:flex;align-items:center;justify-content:space-between;padding:11px 12px;color:#354f63;font-size:.92rem;line-height:1.35;list-style:none;gap:8px}.form .more-services summary::-webkit-details-marker{display:none}.form .more-services summary:after{content:"+";font-size:1.35rem;line-height:1;flex:none;color:var(--acc2)}.form .more-services[open] summary:after{content:"−"}.form .more-services .secondary-chips{padding:0 10px 10px}.form .more-services[open] .secondary-chips{max-height:300px;overflow:auto;overscroll-behavior:contain}.form .more-services .secondary-chips span{min-height:51px;font-size:.83rem;padding:8px;gap:7px}.form .more-services .secondary-chips span svg{width:24px;height:24px}.form .more-services .secondary-chips label:last-child{grid-column:span 2}.form .picked-extra{font-size:.77rem;color:var(--muted);font-weight:500;display:block;margin-top:3px}.form .more-services .picked-extra:empty{display:none}.form .primary-chips span{font-size:.87rem;gap:8px}.service-group{margin:0 0 32px}.service-group:last-child{margin-bottom:0}.service-group h3.group-title{font-size:1.3rem;letter-spacing:-.03em;margin:0 0 13px}.home-services .service-group .grid,.region-services .service-group .grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:15px}.home-services .service-group .photo-card,.region-services .service-group .photo-card{display:flex;min-height:0;flex-direction:column}.home-services .service-group .photo-card .photo,.region-services .service-group .photo-card .photo{height:150px;min-height:0;object-fit:cover}.home-services .service-group .card-body,.region-services .service-group .card-body{padding:15px;flex:1}.home-services .service-group .photo-card h3,.region-services .service-group .photo-card h3{font-size:1.12rem;line-height:1.25;overflow-wrap:anywhere}.home-services .service-group .photo-card p,.region-services .service-group .photo-card p{font-size:.85rem;line-height:1.45;margin-bottom:14px}.service-group .photo-card .card-link{font-size:.8rem;margin-top:auto}.national-area{background:#e8eef1;border-block:1px solid #dce4e8}.national-area .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:35px;align-items:start}.national-area p{color:var(--muted);max-width:45em}.area-links{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.area-links a{display:block;background:white;border:1px solid #d7dfe3;border-radius:8px;color:var(--ink);font-weight:650;font-size:.9rem;text-decoration:none;padding:11px 12px}.area-links a:hover{border-color:var(--acc);color:var(--acc2)}.county-list{columns:3;list-style:none;padding:0;column-gap:20px;margin:12px 0 0}.county-list li{font-size:.94rem;color:var(--muted);margin:7px 0;break-inside:avoid}.country-faq{background:#fff}.foot-services{columns:2;column-gap:16px;display:block!important}.foot-services li{break-inside:avoid;margin-bottom:6px}.foot-services a{font-size:.87rem}.service-article .safety-panel{overflow-wrap:anywhere}
@media(max-width:1050px){.top .nav{gap:12px}.home-services .service-group .grid,.region-services .service-group .grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:900px){.national-area .w{grid-template-columns:1fr;gap:22px}.home-services .service-group .grid,.region-services .service-group .grid{grid-template-columns:repeat(2,minmax(0,1fr))}.home-services .service-group .photo-card .photo,.region-services .service-group .photo-card .photo{height:145px}}
@media(max-width:600px){.home-services .service-group .grid,.region-services .service-group .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.home-services .service-group .card-body,.region-services .service-group .card-body{padding:12px 10px}.home-services .service-group .photo-card .photo,.region-services .service-group .photo-card .photo{height:108px}.home-services .service-group .photo-card h3,.region-services .service-group .photo-card h3{font-size:.97rem}.home-services .service-group .photo-card p,.region-services .service-group .photo-card p{font-size:.79rem}.service-group h3.group-title{font-size:1.15rem}.form .primary-chips span{font-size:.81rem;gap:5px}.form .primary-chips span svg{width:22px;height:22px}.form .more-services .secondary-chips span{font-size:.77rem;gap:5px}.form .more-services .secondary-chips span svg{width:19px;height:19px}.area-links{grid-template-columns:repeat(2,minmax(0,1fr))}.county-list{columns:2}.foot-services{columns:2}.top .nav{gap:10px}}

"""

CSS += '\n/* Optional statistics consent; compact and does not obstruct the form. */\n.sn-consent[hidden]{display:none!important}.sn-consent{position:fixed;z-index:1100;bottom:18px;left:18px;width:min(470px,calc(100% - 36px));padding:18px;background:#fff;color:#253746;border:1px solid #d6dfe4;border-radius:12px;box-shadow:0 12px 40px #25374629}.sn-consent h2{font-size:1.13rem;margin:0 0 7px}.sn-consent p{font-size:.87rem;line-height:1.45;margin:0 0 12px}.sn-consent a{color:inherit;text-decoration:underline}.sn-consent-actions{display:flex;gap:8px;flex-wrap:wrap}.sn-consent-actions button{flex:1;min-width:130px;border:1px solid #37546a;border-radius:7px;background:#fff;color:#253746;font:inherit;font-weight:650;padding:10px;cursor:pointer}.sn-consent-actions button:hover,.sn-consent-actions button:focus-visible{background:#edf1f3}.sn-cookie-settings{background:none;border:0;color:inherit;text-decoration:underline;font:inherit;cursor:pointer;padding:0;text-align:left}.sn-consent-actions button:focus-visible,.sn-cookie-settings:focus-visible{outline:2px solid #C94C28;outline-offset:3px}@media(max-width:600px){.sn-consent{bottom:76px;left:10px;width:calc(100% - 20px);padding:13px}.sn-consent p{font-size:.8rem}}\n'
CSS += '\n.sn-consent-actions button{flex:1 1 43%;min-width:0}.sn-consent-actions [data-sn-ads]{flex:1 1 100%}.sn-consent-actions button{font-size:.92rem}\n'

ANALYTICS_JS = '\n(function(){"use strict";\n var ID="G-9JCTLZPDXS",KEY="sn_statistics_v2",MAX_AGE=180*864e5,loaded=false,allowed=false,ads=false,selected=null,layer=window.snAnalyticsLayer||(window.snAnalyticsLayer=[]);\n var panel=document.getElementById("sn-consent");if(!panel)return;\n var deny=panel.querySelector("[data-sn-deny]"),accept=panel.querySelector("[data-sn-accept]"),adAccept=panel.querySelector("[data-sn-ads]"),settings=document.querySelectorAll("[data-sn-settings]");\n function read(){try{var v=JSON.parse(localStorage.getItem(KEY)||"null");if(v&&Date.now()-v.time<MAX_AGE&&["stats","ads","no"].includes(v.choice))return v.choice;var old=JSON.parse(localStorage.getItem("sn_statistics_v1")||"null");if(old&&old.choice==="no"&&Date.now()-old.time<MAX_AGE)return "no";return null;}catch(e){return null;}}\n function remember(choice){try{localStorage.setItem(KEY,JSON.stringify({choice:choice,time:Date.now()}));localStorage.removeItem("sn_statistics_v1");}catch(e){}}\n function tag(){layer.push(arguments);}\n function cleanLocation(){\n  var u=new URL("https://saneranu.se"+location.pathname);\n  if(!ads)return u.href;\n  var q=new URLSearchParams(location.search||"");\n  ["gclid","gbraid","wbraid"].forEach(function(k){var v=q.get(k)||"";if(/^[A-Za-z0-9_-]{1,256}$/.test(v))u.searchParams.set(k,v);});\n  var source=(q.get("utm_source")||"").toLowerCase(),medium=(q.get("utm_medium")||"").toLowerCase(),campaign=(q.get("utm_campaign")||"").toLowerCase();\n  if(/^(google|bing|microsoft|facebook|instagram|newsletter)$/.test(source))u.searchParams.set("utm_source",source);\n  if(/^(cpc|ppc|paid_search|paid-search|paid_social|email|referral)$/.test(medium))u.searchParams.set("utm_medium",medium);\n  if(/^saneranu(?:[-_](?:sok|search|stockholm|skane|goteborg|uppsala|mogel|asbest|fukt|vatten|radon)){0,3}$/.test(campaign))u.searchParams.set("utm_campaign",campaign);\n  return u.href;\n }\n function cleanReferrer(){try{return document.referrer?new URL(document.referrer).origin:"";}catch(e){return "";}}\n function start(choice){\n  selected=choice;allowed=true;ads=choice==="ads";window["ga-disable-"+ID]=false;if(loaded)return;loaded=true;\n  tag("consent","default",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});\n  tag("set","ads_data_redaction",!ads);\n  tag("consent","update",{analytics_storage:"granted",ad_storage:ads?"granted":"denied",ad_user_data:ads?"granted":"denied",ad_personalization:"denied"});\n  tag("js",new Date());\n  tag("config",ID,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,allow_enhanced_conversions:false,page_location:cleanLocation(),page_referrer:cleanReferrer(),page_title:document.title,cookie_expires:15552000,cookie_update:false});\n  tag("event","page_view",{send_to:ID,page_location:cleanLocation(),page_referrer:cleanReferrer(),page_title:document.title});\n  var script=document.createElement("script");script.async=true;script.src="https://www.googletagmanager.com/gtag/js?id="+ID+"&l=snAnalyticsLayer";document.head.appendChild(script);\n }\n function clearCookies(all){document.cookie.split(";").forEach(function(c){var name=c.split("=")[0].trim();if(/^_gcl(?:_|$)/.test(name)||all&&/^_ga(?:_|$)/.test(name)){["","; domain="+location.hostname,"; domain=.saneranu.se"].forEach(function(domain){document.cookie=name+"=; path=/; max-age=0"+domain;});}});}\n window.snStatisticsAllowed=function(){return allowed;};\n window.snAnalyticsEvent=function(name,step){\n  if(!allowed||!loaded)return;\n  if(!/^(saneranu_form_start|saneranu_form_step_completed|saneranu_lead_success|saneranu_lead_error)$/.test(name))return;\n  var params={send_to:ID,page_location:cleanLocation(),page_referrer:cleanReferrer()};if(Number.isInteger(step)&&step>=1&&step<=4)params.form_step=step;\n  tag("event",name==="saneranu_lead_success"?"generate_lead":name,params);\n };\n function choose(choice){remember(choice);panel.hidden=true;\n  if(loaded&&choice!==selected){\n   allowed=false;ads=false;window["ga-disable-"+ID]=true;\n   if(choice!=="ads"){clearCookies(choice==="no");}\n   if(choice==="no"){try{sessionStorage.removeItem("snk");}catch(e){}}\n   location.reload();return;\n  }\n  if(choice!=="no"){if(choice==="stats")clearCookies(false);start(choice);return;}\n  selected="no";allowed=false;ads=false;window["ga-disable-"+ID]=true;try{sessionStorage.removeItem("snk");}catch(e){}clearCookies(true);\n }\n accept.addEventListener("click",function(){choose("stats");});\n adAccept.addEventListener("click",function(){choose("ads");});\n deny.addEventListener("click",function(){choose("no");});\n settings.forEach(function(el){el.addEventListener("click",function(){panel.hidden=false;deny.focus();});});\n var choice=read();if(choice==="stats"||choice==="ads"){if(choice==="stats")clearCookies(false);start(choice);}else if(choice==="no"){selected="no";window["ga-disable-"+ID]=true;clearCookies(true);}else panel.hidden=false;\n})();\n'

JS = r"""
(function(){"use strict";
var WEBHOOK="https://vapelarm.app.n8n.cloud/webhook/leadsidor";
function kalla(){var r=document.referrer||"",q=new URLSearchParams(location.search||""),medium=(q.get("utm_medium")||"").toLowerCase();
 if(q.has("gclid")||q.has("gbraid")||q.has("wbraid")||q.has("msclkid")||/^(cpc|ppc|paid|paid[-_ ]?search|paid[-_ ]?social|display|retargeting)$/.test(medium))return"annons";
 if(/^(email|newsletter|referral|partner|social|organic[-_ ]?social)$/.test(medium))return"hanvisning";
 if(!r)return"direkt";
 try{var h=new URL(r).hostname.toLowerCase();if(h===location.hostname||h==="www.saneranu.se"||h==="saneranu.se")return"intern";if(/(^|\.)google\.(se|com|co\.uk|no|dk|fi)$/.test(h))return"google-organisk";if(/(^|\.)bing\.com$/.test(h))return"bing-organisk";if(/(^|\.)(duckduckgo\.com|yahoo\.com|ecosia\.org|yandex\.com|yandex\.ru)$/.test(h))return"annan-sokmotor";return"hanvisning";}catch(x){return"okand";}}
try{if(window.snStatisticsAllowed&&window.snStatisticsAllowed()&&!sessionStorage.getItem("snk"))sessionStorage.setItem("snk",kalla());}catch(x){}
var f=document.getElementById("lead");if(!f)return;
// Local event contract; optional analytics forwards only approved event names and step numbers.
// Events contain no contact information, postcodes, descriptions or query strings.
var measuredSteps={};
function measurement(event,step){
 try{var item={event:event};if(typeof step==="number")item.form_step=step;
  var layer=window.dataLayer||(window.dataLayer=[]);if(typeof layer.push==="function")layer.push(item);if(typeof window.snAnalyticsEvent==="function")window.snAnalyticsEvent(event,step);
 }catch(ignore){}
}
var st=f.querySelector(".fs"),sending=false,roll=f.querySelector("#f-roll"),tip=f.querySelector("#roll-tip");
if(roll&&tip){roll.addEventListener("change",function(){tip.hidden=roll.value!=="Hyresgäst";});}
var steps=Array.from(f.querySelectorAll(".form-step")),current=0,back=f.querySelector(".back"),next=f.querySelector(".next"),submit=f.querySelector(".submit"),wh=f.querySelector(".wizard-head");
var names=["Ditt behov","Fastigheten","Omfattning","Kontaktuppgifter"];
var urgentContact=f.querySelector("#urgent-contact");
function renderUrgency(){var d=values();var extra=f.querySelector(".picked-extra");if(extra){var chosen=f.querySelector(".secondary-chips input[name=skadedjur]:checked");extra.textContent=chosen?"Valt: "+chosen.getAttribute("data-label"):"";}if(urgentContact)urgentContact.hidden=d.tidsram!=="Akut";if(current===3&&summary){var picked=f.querySelector('input[name="skadedjur"]:checked');summary.textContent=[picked?picked.getAttribute("data-label"):"Sanering",d.fastighet,d.postnummer,d.tidsram].filter(Boolean).join(" · ");}}
var context={
 mogelsanering:{label:"Var finns möglet eller fukten?",choices:["Vind eller tak","Krypgrund eller källare","Badrum eller våtrum","Väggar, tak eller golv","Flera utrymmen","Annat / vet ej"],hint:"Beskriv var problemet finns, hur länge det pågått och ungefär hur stor yta det gäller."},
 asbestsanering:{label:"Vilket material gäller det?",choices:["Eternit, fasad eller tak","Golvmatta, lim eller fix","Rör eller isolering","Annat byggmaterial","Vet ej – misstänkt asbest"],hint:"Beskriv materialet, ungefärlig omfattning och om det gäller en planerad renovering eller redan upptäckt asbest."},
 luktsanering:{label:"Vilken typ av lukt?",choices:["Rök eller nikotin","Djur eller urin","Unken lukt","Brandlukt","Annan / okänd lukt"],hint:"Beskriv var det luktar, hur länge och om lukten kommer från ett särskilt rum eller material."},
 fuktutredning:{label:"Var märks fuktproblemet?",choices:["Källare eller krypgrund","Vind eller tak","Badrum","Väggar eller golv","Flera utrymmen","Annat / vet ej"],hint:"Beskriv synliga fuktfläckar, lukt eller annan observation och hur länge du märkt problemet."},
 ovrigt:{label:"Vilken typ av ärende?",choices:["Bostad","Lokal eller fastighet","Annat / vet ej"],hint:"Beskriv vad du behöver hjälp med, var problemet finns och ungefärlig omfattning."}
};
var detail=f.querySelector("#f-detail"),detailLabel=f.querySelector("#detail-label"),msg=f.querySelector("#f-msg"),hint=f.querySelector("#detail-hint"),summary=f.querySelector("#summary-data"),edit=f.querySelector(".summary-edit"),activeType="";
function values(){var d={};new FormData(f).forEach(function(v,k){d[k]=String(v).trim();});return d;}
function refreshContext(d){
 var type=d.skadedjur||"ovrigt",cfg=context[type]||context.ovrigt;
 if(detail&&type!==activeType){detail.replaceChildren();var placeholder=document.createElement("option");placeholder.value="";placeholder.textContent="Välj om du vet…";detail.appendChild(placeholder);
 cfg.choices.forEach(function(v){var op=document.createElement("option");op.value=v;op.textContent=v;detail.appendChild(op);});activeType=type;}
 if(detailLabel)detailLabel.textContent=cfg.label+" (valfritt)";
 if(hint)hint.textContent=cfg.hint+" Skriv inga hälsouppgifter.";
 if(msg)msg.placeholder="Beskriv ärendet med egna ord…";
}
function checkStep(i,d){var pnr=(d.postnummer||"").replace(/\s/g,""),tel=(d.telefon||"").replace(/[\s().-]/g,"");
 if(i===0){if(!d.tidsram)return["Välj när du behöver hjälp.","input[name=tidsram]"];if(!d.skadedjur)return["Välj vad det gäller.","input[name=skadedjur]"];}
 if(i===1){if(!/^[1-9]\d{4}$/.test(pnr))return["Skriv ett svenskt postnummer med 5 siffror.","#f-pnr"];if(!d.fastighet)return["Välj typ av fastighet.","#f-fast"];if(!d.roll)return["Välj din roll.","#f-roll"];}
 if(i===2){if(!d.meddelande||d.meddelande.length<10)return["Beskriv kort vad det gäller (minst 10 tecken).","#f-msg"];}
 if(i===3){if(!d.namn)return["Skriv ditt namn.","#f-namn"];if(!d.telefon&&!d.epost)return["Skriv telefon eller e-post så att företaget kan nå dig.","#f-tel"];if(d.telefon&&!/^\+?\d{7,15}$/.test(tel))return["Kontrollera telefonnumret (7–15 siffror).","#f-tel"];if(d.epost&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.epost))return["Kontrollera e-postadressen.","#f-ep"];if(!d.samtycke)return["Du behöver godkänna att vi förmedlar förfrågan.","input[name=samtycke]"];}return null;
}
function clearError(){st.className="fs";st.textContent="";f.querySelectorAll("[aria-invalid=true]").forEach(function(el){el.removeAttribute("aria-invalid");});}
function error(issue){st.className="fs err";st.textContent=issue[0];var el=f.querySelector(issue[1]);if(el){el.setAttribute("aria-invalid","true");el.focus({preventScroll:true});}}
function showStep(i,focus){current=i;wh.hidden=false;steps.forEach(function(el,j){el.hidden=j!==i;});wh.querySelector(".step-label").textContent="Steg "+(i+1)+" av "+steps.length+" · "+names[i];wh.querySelectorAll(".progress span").forEach(function(el,j){el.classList.toggle("active",j<=i);});back.hidden=i===0;next.hidden=i===steps.length-1;submit.hidden=i!==steps.length-1;submit.disabled=sending;next.textContent=["Fortsätt →","Fortsätt →","Till kontaktuppgifter →",""][i];clearError();
 renderUrgency();var d=values();if(i===2)refreshContext(d);
 if(focus){var h=steps[i].querySelector(".form-heading")||steps[i].querySelector("label.l");if(h){h.setAttribute("tabindex","-1");h.focus({preventScroll:true});}if(f.getBoundingClientRect().top<80||f.getBoundingClientRect().top>window.innerHeight-180)f.scrollIntoView({block:"start"});}}
if(steps.length===4&&next&&back&&submit){showStep(0,false);next.addEventListener("click",function(){var err=checkStep(current,values());if(err){error(err);return;}if(!measuredSteps[current]){measuredSteps[current]=true;if(current===0)measurement("saneranu_form_start");measurement("saneranu_form_step_completed",current+1);}showStep(current+1,true);});back.addEventListener("click",function(){showStep(current-1,true);});if(edit)edit.addEventListener("click",function(){showStep(0,true);});}
f.addEventListener("input",function(){if(st.textContent)clearError();});
f.addEventListener("change",function(){renderUrgency();});
f.addEventListener("submit",function(ev){ev.preventDefault();if(sending)return;
 if(current<3){next.click();return;}var d=values();
 for(var i=0;i<4;i++){var stepErr=checkStep(i,d);if(stepErr){showStep(i,true);error(stepErr);return;}}
 if(d.webbplats){error(["Förfrågan kunde inte skickas. Ladda om sidan och försök igen.","#f-namn"]);return;}
 var pnr=(d.postnummer||"").replace(/\s/g,"");
 var c=f.querySelector('input[name="skadedjur"]:checked');
 var p={skadedjur:d.skadedjur,bransch:"Sanering – "+(c?c.getAttribute("data-label"):"Övrigt"),akut:d.tidsram,fastighet:d.fastighet,
  postnummer:pnr,ort:pnr,namn:d.namn,telefon:d.telefon,epost:d.epost,webbplats:d.webbplats||"",
  meddelande:(d.tidsram==="Akut"?"AKUT ÄRENDE – önskar kontakt med företag med jour.\n":"")+"Roll: "+d.roll+"\nFörsäkringsärende: "+(d.forsakring||"Vet ej")+"\nFår skickas till: "+(d.tva?"upp till två företag":"ett företag")+"\n"+(d.problemplats?"Typ av problem: "+d.problemplats+"\n":"")+"\n"+d.meddelande,
  domain:location.hostname||"saneranu.se",sida:location.pathname};
 try{p.kalla=(window.snStatisticsAllowed&&window.snStatisticsAllowed()&&sessionStorage.getItem("snk"))||kalla();}catch(x){p.kalla=kalla();}
 sending=true;var b=f.querySelector("button[type=submit]");b.disabled=true;if(back)back.disabled=true;if(edit)edit.disabled=true;f.querySelectorAll("input[name=tidsram]").forEach(function(el){el.disabled=true;});b.textContent="Skickar…";st.className="fs";st.textContent="";
 fetch(WEBHOOK,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(p)})
 .then(function(r){if(!r.ok)throw 0;measurement("saneranu_lead_success");
  f.innerHTML='<span id="forfragan" style="position:relative;top:-90px"></span><div class="done" tabindex="-1"><div class="ck"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><h2>Din förfrågan är mottagen</h2><p>'+(d.tidsram==="Akut"?"Ditt ärende är markerat som akut. Vi försöker hitta ett företag med jour. Vi kan inte garantera en viss svarstid.":"Du behöver inte göra något mer just nu.")+'</p><h3>Vad händer härnäst?</h3><ol><li>Vi går igenom förfrågan.</li><li>Vi försöker hitta ett saneringsföretag som arbetar med just detta i ditt område.</li><li>Om ett företag tar emot förfrågan kontaktar det dig och lämnar offert. Hittar vi inget passande företag hör vi av oss.</li></ol><p class="note">En förfrågan är inte en bokning. Pris och tid bestämmer du direkt med företaget.</p><p><a href="/kontakt/">Frågor om din förfrågan? Kontakta oss</a></p></div>';
  f.querySelector(".done").focus();})
 .catch(function(){measurement("saneranu_lead_error");sending=false;b.disabled=false;if(back)back.disabled=false;if(edit)edit.disabled=false;f.querySelectorAll("input[name=tidsram]").forEach(function(el){el.disabled=false;});b.textContent="Skicka förfrågan";st.className="fs err";st.textContent="Något gick fel. Försök igen om en stund.";});
});
// Acute shortcut: select the existing radio without clearing any other fields.
function selectAcute(){var a=f.querySelector('#f-tid-akut');if(!a||a.disabled)return;a.checked=true;renderUrgency();clearError();f.scrollIntoView({block:"start"});a.focus({preventScroll:true});}
if(document.querySelectorAll){document.querySelectorAll('[data-acute]').forEach(function(link){link.addEventListener('click',function(ev){if(!f.querySelector('#f-tid-akut'))return;ev.preventDefault();selectAcute();});});if(new URLSearchParams(location.search).get('akut')==='1')selectAcute();}
var m=document.querySelector(".mcta");
if(m&&"IntersectionObserver" in window){m.querySelector("a").setAttribute("href","#forfragan");new IntersectionObserver(function(es){m.classList.toggle("on",!es[0].isIntersecting&&window.scrollY>300);}).observe(f);
 window.addEventListener("scroll",function(){if(window.scrollY<300)m.classList.remove("on");},{passive:true});}
})();
"""

JS = JS.replace(" ovrigt:{", " " + json.dumps(NEW_CONTEXT, ensure_ascii=False)[1:-1] + ",\n ovrigt:{", 1)

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 15 16 4l12 11v12H4Z" fill="none" stroke="#C94C28" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><path d="m11 18 4 4 7-8" fill="none" stroke="#C94C28" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FAV = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M4 15 16 4l12 11v12H4Z" fill="none" stroke="#C94C28" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><path d="m11 18 4 4 7-8" fill="none" stroke="#C94C28" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><path d="M8 12.3l2.7 2.7L16 9.6"/></svg>'
JOUR = '<p class="jour"><strong>Behöver du akut saneringshjälp?</strong> Välj ”Akut – snarast” så försöker vi hitta ett saneringsföretag med jour i ditt område. Vid omedelbar fara, ring 112. Vid pågående skada kan du även kontakta försäkringsbolagets eller fastighetens skadejour.</p>'

def ikon(t):
    return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{t["ikon"]}"/></svg>'

def head(title, desc, path, ld=None, noindex=False):
    image_slug = path.strip("/").split("/")[0]
    og_image = SITE + "/" + (image_slug if image_slug in {t["slug"] for t in TJANSTER} else "sanering") + ".webp"
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    rob = '<meta name="robots" content="noindex">' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{SITE}{path}">{rob}
<meta name="theme-color" content="#F7F6F1"><meta property="og:type" content="website"><meta property="og:locale" content="sv_SE">
<meta property="og:image" content="{og_image}"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css?v=17">{ldj}</head><body>
<header class="top"><div class="w"><a class="logo" href="/" aria-label="SaneraNu – startsidan">{LOGO}<span>sanera<b>nu.</b></span></a>
<nav class="nav" aria-label="Huvudmeny"><a href="/#tjanster">Tjänster</a><a href="/#sa-fungerar-det">Så fungerar det</a><a href="/kunskapsbank/">Pris &amp; kunskap</a><a href="/sanering/">Områden</a><a href="/for-foretag/">För företag</a><a class="acute-nav" data-acute href="/?akut=1#forfragan">Akut hjälp</a><a class="btn s" href="{"/#forfragan" if path in ("/om/","/for-foretag/","/kontakt/","/villkor/","/integritet/","/404.html") else "#forfragan"}">Skicka förfrågan</a></nav></div></header><main id="main">'''

def foot():
    tj = "".join(f'<li><a href="/{t["slug"]}/">{e(t["namn"])}</a></li>' for t in TJANSTER)
    lok = '<li><a href="/sanering/">Hela Sverige</a></li><li><a href="/sanering/stockholm/">Stockholm</a></li>' + "".join(f'<li><a href="/sanering/{slug}/">{e(name)}</a></li>' for slug,name,_ in REGIONS)
    return f'''</main><div class="mcta"><a class="btn" href="/#forfragan">Skicka förfrågan</a></div>
<footer><div class="w"><div class="cols"><div><a class="logo" href="/">{LOGO}<span>sanera<b>nu.</b></span></a>
<p>SaneraNu tar emot saneringsförfrågningar från hela Sverige och försöker hitta rätt företag i ditt område. Vi utför inga saneringar själva, och en förfrågan är inte en bokning.</p>
<ul><li><a href="/om/">Om förmedlingen</a></li><li><a href="/#partnerkrav">Våra partnerkrav</a></li><li><a href="/#fragor">Vanliga frågor</a></li><li><a href="/kunskapsbank/">Kunskapsbank</a></li><li><a href="/for-foretag/">För saneringsföretag</a></li><li><a href="/kontakt/">Kontakt</a></li><li><a href="/villkor/">Villkor</a></li><li><a href="/integritet/">Integritetspolicy</a></li><li><button type="button" class="sn-cookie-settings" data-sn-settings>Statistikinställningar</button></li></ul></div>
<div><h3>Tjänster</h3><ul class="foot-services">{tj}</ul></div><div><h3>Områden</h3><ul>{lok}</ul></div></div>
<p style="margin-top:28px">© 2026 SaneraNu</p></div></footer><section id="sn-consent" class="sn-consent" hidden aria-labelledby="sn-consent-title"><h2 id="sn-consent-title">Välj din statistik</h2><p>Vi kan mäta besök och formulär med Google Analytics. Om du även tillåter annonsmätning kan Google koppla ett annonsklick till en förfrågan. Inga personanpassade annonser. Alla funktioner fungerar även om du avstår. <a href="/integritet/">Läs mer</a>.</p><div class="sn-consent-actions"><button type="button" data-sn-deny>Nej tack</button><button type="button" data-sn-accept>Tillåt statistik</button><button type="button" data-sn-ads>Tillåt statistik och annonsmätning</button></div></section><script src="/analytics.js?v=2" defer></script><script src="/site.js?v=10" defer></script></body></html>'''

# Local content is written for concrete request situations, without claiming verified local demand.
LOKALT = {
 "mogelsanering": "<p>Vill du ha hjälp med mögel i ett Stockholmshem eller en större fastighet? Beskriv om du ser missfärgningar, märker en avvikande lukt eller redan har en utredning. Företaget kan då avgöra om det behöver börja med ett undersökningsbesök.</p>",
 "asbestsanering": "<p>Om en renovering eller rivning i Stockholms län måste planeras om på grund av misstänkt asbest är det viktigt att rätt företag får bedöma materialet. Ange vad som ska göras, när byggarbetet är tänkt att börja och om en analys redan finns. Bearbeta inte misstänkt asbest själv.</p>",
 "luktsanering": "<p>Behöver du få en kvarvarande lukt utredd inför en inflyttning, utflyttning eller överlåtelse av en bostad i Stockholms län? Beskriv om du vet något om luktkällan, vilka rum som påverkas och om vanlig rengöring redan provats.</p>",
 "fuktutredning": "<p>Vill du boka en fuktutredning i Stockholms län? Utgångspunkten är fastighetens problem – till exempel misstänkt läckage i en lägenhet, fukt i en villakällare eller en återkommande lukt i flera delar av ett flerbostadshus.</p><p>För en bostadsrättsförening eller fastighetsförvaltare är det relevant att beskriva vilka lägenheter eller gemensamma utrymmen som omfattas samt vem som kan ge utredaren tillträde.</p>"
}
LOKAL_NAMN = [(t["slug"], t["namn"]) for t in TJANSTER if t["slug"] in LOKALT]

def form(vald=None):
    def chip(t):
        return f'<label><input type="radio" name="skadedjur" value="{t["slug"]}" data-label="{e(t["namn"])}"{" checked" if t["slug"]==vald else ""}><span>{ikon(t)}{e(t["chip"])}</span></label>'
    primary = "".join(chip(BY_SLUG[slug]) for slug in PRIMARY)
    secondary = "".join(chip(t) for t in TJANSTER if t["slug"] not in PRIMARY)
    secondary += '<label><input type="radio" name="skadedjur" value="ovrigt" data-label="Annan sanering"><span><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><circle cx="24" cy="24" r="15"/><path d="M18 24h12M24 18v12"/></svg>Annat / vet ej</span></label>'
    chosen_extra=vald and vald not in PRIMARY
    chips = f'<div role="radiogroup" aria-labelledby="l-typ"><div class="chips primary-chips">{primary}</div><details class="more-services"{" open" if chosen_extra else ""}><summary><span>Visa fler tjänster<span class="picked-extra">{("Valt: "+e(BY_SLUG[vald]["namn"])) if chosen_extra and vald in BY_SLUG else ""}</span></span></summary><div class="chips secondary-chips">{secondary}</div></details></div>'
    return f'''<form class="form" id="lead" novalidate><span id="forfragan" style="position:relative;top:-90px"></span>
<h2>Hitta rätt hjälp</h2><p class="sub">Kostnadsfri förfrågan · Akut eller planerad sanering</p><noscript><p class="tip">Aktivera JavaScript för att göra en förfrågan eller <a href="/kontakt/">kontakta oss</a>.</p></noscript><div class="wizard-head" hidden><div class="step-label" aria-live="polite"></div><div class="progress" aria-hidden="true"><span></span><span></span><span></span><span></span></div></div><fieldset class="timing-group"><legend>När behöver du hjälp?</legend><div class="timing-options">
<label class="is-urgent"><input type="radio" name="tidsram" value="Akut" id="f-tid-akut" aria-describedby="timing-help"><span>Akut – snarast</span></label>
<label><input type="radio" name="tidsram" value="Inom två veckor"><span>Inom 2 veckor</span></label>
<label><input type="radio" name="tidsram" value="Inom en månad"><span>Inom 1 månad</span></label>
<label><input type="radio" name="tidsram" value="Planerar längre fram"><span>Längre fram</span></label>
</div><p class="field-help" id="timing-help">Vid akuta ärenden försöker vi hitta ett företag med jour.</p></fieldset><div class="form-step" data-step="0">
<label class="l" id="l-typ">Vad gäller det?</label>{chips}</div>
<div class="form-step" data-step="1" hidden><h3 class="form-heading">Var behöver du hjälp?</h3><p class="field-help">Ange ett svenskt postnummer. Vi tar emot förfrågningar från hela landet och försöker matcha med ett företag i området.</p>
<label class="l" for="f-pnr">Postnummer där arbetet ska göras</label><input type="text" id="f-pnr" name="postnummer" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="t.ex. 411 03">
<div class="row2"><div><label class="l" for="f-fast">Typ av fastighet</label><select id="f-fast" name="fastighet"><option value="">Välj…</option><option>Lägenhet</option><option>Villa eller radhus</option><option>Fritidshus</option><option>Flerbostadshus (hela huset)</option><option>Lokal</option><option>Industrifastighet</option><option>Mark eller utomhusyta</option><option>Annat</option></select></div>
<div><label class="l" for="f-roll">Din roll</label><select id="f-roll" name="roll"><option value="">Välj…</option><option>Äger huset</option><option>Bostadsrättsinnehavare</option><option>Hyresgäst</option><option>Styrelse i BRF</option><option>Fastighetsägare eller förvaltare</option><option>Dödsbo</option><option>Annat</option></select></div></div>
<p class="tip" id="roll-tip" hidden>Som hyresgäst är det oftast hyresvärden som ansvarar för och beställer sanering. Kontakta hyresvärden först – du kan ändå skicka en förfrågan om du vill få råd.</p>
</div><div class="form-step" data-step="2" hidden><h3 class="form-heading">Berätta om problemet</h3>
<label class="l" for="f-detail" id="detail-label">Typ av problem (valfritt)</label><select id="f-detail" name="problemplats"><option value="">Välj om du vet…</option></select>
<label class="l" for="f-msg">Beskriv ärendet</label><p class="field-help" id="detail-hint">Beskriv problemet och ungefärlig omfattning. Skriv inga hälsouppgifter.</p><textarea id="f-msg" name="meddelande" maxlength="2000" aria-describedby="detail-hint" placeholder="Beskriv ärendet med egna ord…"></textarea>
<label class="l" for="f-fors">Försäkringsärende? <span class="optional">(valfritt)</span></label><select id="f-fors" name="forsakring"><option>Vet ej</option><option>Nej</option><option>Ja</option></select>
</div><div class="form-step" data-step="3" hidden><h3 class="form-heading">Hur når vi dig?</h3><p class="field-help">Ange minst ett sätt för företaget att kontakta dig.</p><p class="tip" id="urgent-contact" hidden>För ett akut ärende rekommenderar vi telefonnummer så att företaget kan nå dig så snabbt som möjligt.</p><div class="selection-summary"><strong>Ditt ärende</strong><span id="summary-data"></span><br><button class="summary-edit" type="button">Ändra uppgifter</button></div><label class="l" for="f-namn">Namn</label><input type="text" id="f-namn" name="namn" autocomplete="name" maxlength="120">
<div class="row2"><div><label class="l" for="f-tel">Telefon</label><input type="tel" id="f-tel" name="telefon" autocomplete="tel" inputmode="tel" maxlength="30" placeholder="070 123 45 67"></div><div><label class="l" for="f-ep">E-post</label><input type="email" id="f-ep" name="epost" autocomplete="email" inputmode="email" maxlength="254" placeholder="namn@exempel.se"></div></div>
<div class="hp" aria-hidden="true"><label for="f-web">Webbplats</label><input type="text" id="f-web" name="webbplats" tabindex="-1" autocomplete="off"></div>
<p class="info"><strong>Vem får dina uppgifter?</strong> Vi skickar förfrågan till ett saneringsföretag som arbetar med just detta i ditt område. Företaget kontaktar dig och lämnar offert. Det är företaget som utför och ansvarar för arbetet.</p>
<label class="check"><input type="checkbox" name="tva" value="ja"><span>Om det första företaget inte kan ta uppdraget får förfrågan skickas till ett andra företag (högst två totalt).</span></label>
<label class="check required-check"><input type="checkbox" name="samtycke" value="ja"><span>Jag godkänner att SaneraNu behandlar mina uppgifter och förmedlar förfrågan enligt <a href="/integritet/" target="_blank" rel="noopener">integritetspolicyn</a> och <a href="/villkor/" target="_blank" rel="noopener">villkoren</a>.</span></label>
</div><div class="form-actions"><button class="back" type="button" hidden>Tillbaka</button><button class="btn next" type="button" hidden>Fortsätt →</button><button class="btn submit" type="submit" disabled hidden>Skicka förfrågan</button></div><div class="fs" role="status" aria-live="polite"></div>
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

def kort(t, suffix="", photo=False):
    if photo:
        return f'<a class="card photo-card" href="/{t["slug"]}/{suffix}"><img class="photo" src="/{t["slug"]}.webp" alt="" width="600" height="400" loading="lazy" decoding="async"><div class="card-body"><h3>{e(t["namn"])}</h3><p>{e(t["kort"])}</p><span class="card-link">Läs mer &amp; få hjälp <span aria-hidden="true">→</span></span></div></a>'
    return f'<a class="card" href="/{t["slug"]}/{suffix}">{ikon(t)}<h3>{e(t["namn"])}</h3><p>{e(t["kort"])}</p><span class="card-link">Läs mer →</span></a>'

HOME_FAQ = [
    ("Kostar det något att använda SaneraNu?", "Nej. Själva förfrågan är kostnadsfri och du har ingen skyldighet att beställa sanering. Om du går vidare avtalar du priset direkt med saneringsföretaget."),
    ("Hur många företag får mina uppgifter?", "Vi försöker hitta ett passande företag i första hand. Om det inte kan ta uppdraget kan vi förmedla till ytterligare ett företag, men bara om du har valt det i formuläret."),
    ("Kan jag få hjälp med ett akut ärende?", "Ja. Välj Akut – snarast i formuläret. Vi försöker då hitta ett företag med jour. Tillgänglighet och svarstid beror på företagets kapacitet; en förfrågan är inte en bokad jourinsats."),
    ("Vad händer om jag inte vet vilken sanering jag behöver?", "Välj Fuktutredning om du misstänker fukt men behöver hitta orsaken, eller Annat om du är osäker. Beskriv vad du har upptäckt. Företaget bedömer sedan vilket arbete som kan behövas."),
    ("Vilka områden täcker SaneraNu?", "Vi tar emot förfrågningar från hela Sverige. Ange fastighetens postnummer så försöker vi hitta ett företag i området. Tillgängligheten beror på vilka företag som är anslutna och kan ta uppdraget."),
    ("Vem utför själva saneringen?", "Det är saneringsföretaget som bedömer, lämnar offert och utför ett eventuellt uppdrag. SaneraNu förmedlar kontakten och utför inte saneringar själv.")
]

def service_catalogue(local=False, city=None):
    city = city or ("stockholm" if local else None)
    result=[]
    for label,slugs in GROUPS:
        cards=''.join(kort(BY_SLUG[x], city+'/' if (x,city) in LOCAL_ALL else '', photo=True) for x in slugs)
        result.append(f'<div class="service-group"><h3 class="group-title">{e(label)}</h3><div class="grid">{cards}</div></div>')
    return ''.join(result)

def city_links():
    return '<div class="area-links"><a href="/sanering/stockholm/">Stockholm →</a>'+''.join(f'<a href="/sanering/{slug}/">{e(name)} →</a>' for slug,name,_ in REGIONS)+'</div>'

def area_section():
    return f'''<section class="b national-area" id="omraden"><div class="w"><div><h2>Saneringshjälp i hela Sverige.</h2><p>Vi tar emot förfrågningar från norr till söder. Ange fastighetens postnummer – vi försöker hitta rätt företag för uppdraget. Lokal tillgänglighet och jourtider kan variera.</p><a class="btn" href="/sanering/">Se alla områden →</a></div><div>{city_links()}</div></div></section>'''

def nationwide():
    path='/sanering/'; counties=''.join(f'<li>{e(c)}</li>' for c in COUNTIES)
    title='Sanering i hela Sverige – akut och planerad saneringshjälp | SaneraNu'; desc='Skicka en kostnadsfri förfrågan om sanering från alla Sveriges län. Vi försöker hitta ett företag som kan ta ditt ärende.'
    return head(title,desc,path,[crumbs(('Sanering i Sverige',path))])+region_hero('hela Sverige', 'Ange ditt postnummer så försöker vi hitta en utförare som arbetar med din typ av ärende, oavsett var i Sverige du finns.')+service_proof()+service_nav([('#tjanster','Samtliga tjänster'),('#omrade','Alla län'),('#sa-fungerar-det','Så fungerar det')])+f'''<section class="b region-services" id="tjanster"><div class="w"><div class="section-head"><h2>14 saneringstjänster</h2><p>Välj rätt tjänst eller beskriv ärendet med egna ord.</p></div>{service_catalogue()}</div></section><section class="b national-area" id="omrade"><div class="w"><div><h2>Från norr till söder.</h2><p>Vi tar emot förfrågningar från alla svenska län. Det innebär inte att vi kan garantera en tillgänglig partner i alla kommuner. Vi arbetar med att ansluta företag och matchar utifrån postnummer, tjänst och jour.</p><ul class="county-list">{counties}</ul></div><div><h3>Lokala områdessidor</h3>{city_links()}</div></div></section>'''+service_process()+service_end()+foot()

def region_hero(place, lead):
    return f'''<section class="hero service-hero"><div class="w"><div class="service-copy"><div class="crumb"><a href="/">Start</a> / <a href="/sanering/">Områden</a> / {e(place)}</div><span class="kicker"><i></i>Akuta och planerade ärenden</span><h1>Sanering <em>i {e(place)}.</em></h1><p class="lead">{e(lead)}</p><div class="hero-actions"><a class="acute-action" data-acute href="/?akut=1#forfragan">{BOLT} Akut hjälp</a><a class="quiet-link" href="#tjanster">Se tjänsterna →</a></div></div><div class="hero-form-wrap">{form()}{JOUR}</div><figure class="service-photo"><img src="/sanering.webp" alt="Illustrativ bild av fuktkontroll" width="1050" height="700" fetchpriority="high"><figcaption>Illustrationsbild: fuktkontroll i en bostad.</figcaption></figure></div></section>'''

def regional_page(slug,name,region):
    path=f'/sanering/{slug}/'; title=f'Sanering i {name} – akut eller planerad hjälp | SaneraNu'; desc=f'Kostnadsfri förfrågan om sanering i {name} med omnejd. Ange ditt postnummer så försöker vi hitta en utförare som kan ta uppdraget.'
    return head(title,desc,path,[crumbs(('Sanering i Sverige','/sanering/'),(name,path))])+region_hero(name, f'Behöver du hjälp med en skada, fuktproblem eller annan sanering i {name} med omnejd? Ange fastighetens postnummer så försöker vi hitta ett företag som arbetar i området.')+service_proof()+service_nav([('#tjanster',f'Tjänster i {name}'),('#omrade','Området'),('#sa-fungerar-det','Så fungerar det')])+f'''<section class="b region-services" id="tjanster"><div class="w"><div class="section-head"><h2>Saneringstjänster i {e(name)}</h2><p>Välj vilken typ av hjälp du behöver. Tillgängligheten beror på anslutna företag i området.</p></div>{service_catalogue(city=slug)}</div></section><section class="b region-area" id="omrade"><div class="w area-grid"><div><h2>För fastigheter i {e(name)} med omnejd</h2><p>Vi tar emot ärenden från {e(region)} och från övriga delar av Sverige. Ange postnumret för platsen där arbetet ska göras, inte din folkbokföringsadress om de skiljer sig åt.</p><p>Om det gäller jour markeras det i formuläret. Vi försöker hitta ett företag som kan ta uppdraget. Vi kan inte garantera svarstid eller att det finns en tillgänglig partner.</p><a class="btn" href="#forfragan">Skicka förfrågan →</a></div><div class="areas"><h3>Andra områden</h3>{city_links()}<p><a href="/sanering/">Se alla områden i Sverige</a></p></div></div></section>'''+city_service_links(slug)+service_process()+service_end()+foot()


def start():
    korten = service_catalogue()
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE, "logo": SITE + "/favicon.svg"}, {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE}]
    proofs = "".join(f'<div class="proof">{CHECK}<div><strong>{h}</strong><small>{d}</small></div></div>' for h,d in [
        ("Kostnadsfri förfrågan","Inga förpliktelser för dig."),
        ("Ett företag i första hand","Vi försöker hitta rätt specialist, inte en lång lista."),
        ("Du bestämmer","Offert och tid avtalas direkt med utföraren.")])
    process = STEPS.replace('class="b"', 'class="b home-process"', 1).replace('</div></div></section>', '</div><p class="process-link"><a href="#forfragan">Börja med en kostnadsfri förfrågan →</a></p></div></section>', 1)
    criteria = "".join(f'<li>{CHECK}<div><h3>{e(h)}</h3><p>{e(d)}</p></div></li>' for h,d in [
        ("Företagsuppgifter och försäkring", "Vid anslutning begär vi organisationsnummer, F-skatt och uppgifter om ansvarsförsäkring."),
        ("Kompetens för rätt uppdrag", "Vi frågar vilka saneringstjänster företaget erbjuder och begär uppgifter om nödvändiga tillstånd för asbestarbeten."),
        ("Lokalt område och jour", "Företaget anger vilka postnummer det arbetar i och om det har jour, samt tillgängliga jourtider.")])
    faq_markup = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in HOME_FAQ)
    bolt = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m13 2-9 12h7l-1 8 10-12h-7l1-8Z"/></svg>'
    guides = "".join(f'<a class="guide-link" href="/{t["slug"]}/#pris"><strong>{e(t["namn"])} – vad påverkar priset?</strong><span>Läs prisguiden <span aria-hidden="true">→</span></span></a>' for t in [BY_SLUG[x] for x in PRIMARY])
    return head("SaneraNu – saneringshjälp i hela Sverige | Skicka förfrågan", "Behöver du sanering efter vatten- eller brandskada, mögel, asbest eller annan skada? Kostnadsfri förfrågan i hela Sverige. Akut eller planerad hjälp.", "/", ld) + f''' 
<section class="hero home-hero"><div class="w"><div class="hero-intro"><span class="kicker"><i></i>Saneringshjälp i hela Sverige</span>
<h1>Sanering när<br><em>skadan är framme.</em></h1>
<p class="lead">Vattenskada, brand, mögel, asbest eller andra saneringsbehov? Vi tar emot förfrågningar i hela Sverige och försöker hitta rätt företag – akut eller planerat.</p>
<div class="hero-actions"><a class="acute-action" data-acute href="/?akut=1#forfragan">{bolt} Jag behöver akut hjälp</a><a class="quiet-link" href="#tjanster">Se våra tjänster →</a></div></div>
<div class="hero-form-wrap">{form()}{JOUR}</div>
<figure class="hero-media"><img class="hero-photo" src="/sanering.webp" alt="Illustrativ bild av fuktkontroll i en bostad" width="1050" height="700" fetchpriority="high"><figcaption>Illustrationsbild: fuktkontroll i en bostad.</figcaption></figure></div></section>
<div class="hero-note"><div class="w">{proofs}</div></div>
<section class="b home-services" id="tjanster"><div class="w"><div class="section-head"><h2>Vilken hjälp behöver du?</h2><p>Från den första upptäckten till en planerad sanering. Välj tjänst för att läsa mer och beskriva ditt ärende.</p></div>{korten}<div class="service-extra"><span>Osäker på vad problemet är? Beskriv det i formuläret.</span><a href="#forfragan">Till förfrågan →</a></div></div></section>
<section class="urgent-band"><div class="w"><div class="urgent-copy"><span class="urgent-symbol">{bolt}</span><div><h2>Behöver du hjälp snarast?</h2><p>Markera ärendet som akut så försöker vi hitta ett företag med jour i ditt område. Tillgängligheten kan variera.</p></div></div><a class="btn" data-acute href="/?akut=1#forfragan">Starta akut förfrågan →</a></div></section>
{process}
<section class="b partner-trust" id="partnerkrav"><div class="w"><div class="intro"><h2>Rätt företag för rätt uppdrag.</h2><p>Det ska vara enkelt att veta vad man anlitar. När saneringsföretag ansluter till SaneraNu efterfrågar vi uppgifter som hjälper oss att matcha behov, kompetens och område.</p><a href="/om/">Läs mer om hur vi arbetar →</a></div><ul class="partner-criteria">{criteria}</ul></div></section>
{area_section()}
<section class="b knowledge" id="kunskap"><div class="w"><div class="section-head"><h2>Kunskap och prisguider.</h2><p>Få koll på nästa steg, vad du behöver och vad som påverkar kostnaden.</p></div>{home_guide_links()}</div></section>
<section class="b home-faq" id="fragor"><div class="w"><div class="faq-intro"><h2>Vanliga frågor om sanering.</h2><p>Du kan skicka en förfrågan utan att binda dig till något.</p><a href="/kontakt/">Kontakta oss om du undrar något annat</a></div><div>{faq_markup}</div></div></section>
<section class="partner-recruit"><div class="w"><div><h2>Driver du ett saneringsföretag?</h2><p>Anslut ditt företag och ta emot relevanta förfrågningar i de delar av Sverige där ni arbetar. Ange vilka uppdrag och jourtider ni kan erbjuda.</p></div><a class="btn" href="/for-foretag/">Bli partner →</a></div></section>
<section class="final-cta"><div class="w"><div><h2>Ta första steget mot en lösning.</h2><p>Beskriv ditt ärende kostnadsfritt. Du bestämmer själv om du vill gå vidare när du får kontakt med ett företag.</p></div><a class="btn" href="#forfragan">Beskriv ditt ärende →</a></div></section>''' + foot()


# Service-specific material: practical questions and quote scope, not invented prices.
AV_ASBEST = "https://www.av.se/halsa-och-sakerhet/kemiska-risker/tillstand/asbest/tillstand-for-rivning-av-asbest/"
AV_ANMALAN = "https://www.av.se/halsa-och-sakerhet/kemiska-risker/tillstand/asbest/anmalan-om-rivning-och-sanering-av-asbest/"
FHM = "https://www.folkhalsomyndigheten.se/regler-och-tillsyn/tillsynsvagledning-och-stod/halsoskydd-vagledning-och-tillsyn/tillsynsvagledning-om-fukt-och-mikroorganismer/"
KOV = "https://www.konsumentverket.se/varor-och-tjanster/anlita-hantverkare"
BOLT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m13 2-9 12h7l-1 8 10-12h-7l1-8Z"/></svg>'
SERVICE_DETAILS = {
 "mogelsanering": {
  "h1": "Mögelsanering", "sub": "Utred och åtgärda mögel.", "lead": "Upptäckt mögel, fuktfläckar eller unken lukt i bostaden? Beskriv problemet så försöker vi hitta ett saneringsföretag i Stockholms län som kan bedöma och åtgärda skadan.",
  "photo": "Illustrationsbild: inspektion av träkonstruktion på en vind.",
  "prep": ["Var i byggnaden du märker problemet", "Hur stor yta som verkar påverkad", "Om du känner till en tidigare fuktskada"],
  "factors": [("Omfattning", "Den angripna ytan och vilka utrymmen som berörs."),("Material och åtkomst", "Om material måste tas bort och hur lätt skadan kan nås."),("Fuktkällan", "Om utredning, uttorkning eller andra åtgärder ingår.")],
  "quote": ["Vilka ytor, material och utrymmen ingår?", "Ingår fuktutredning, behandling och uppföljning?", "Vad kostar eventuell rivning och bortforsling?"],
  "local": "För dig som har upptäckt mögel i en lägenhet, på en villavind eller i en annan fastighet i Stockholms län. Beskriv utrymme, ungefärlig omfattning och om du vet något om fuktkällan.",
  "local_detail": "I en villa kan uppdraget exempelvis gälla vind eller krypgrund. I en bostadsrätt kan styrelsen behöva samordna bedömning, tillträde och ansvar. Redan i förfrågan kan du ange om det gäller en enskild bostad eller hela fastigheten.",
  "next": "Behöver orsaken först undersökas? Läs om <a href='/fuktutredning/'>fuktutredning</a>.", "sources": [("Folkhälsomyndigheten – fukt och mikroorganismer", FHM)]},
 "asbestsanering": {
  "h1": "Asbestsanering", "sub": "Inför renovering eller rivning.", "lead": "Misstänker du asbest i golv, rörisolering, eternit eller annat äldre byggmaterial? Beskriv ärendet så försöker vi hitta ett företag med rätt kompetens och nödvändiga tillstånd i Stockholms län.",
  "photo": "Illustrationsbild: saneringsarbete med skyddsutrustning.",
  "prep": ["Vilket byggmaterial det gäller", "Ungefärlig mängd eller yta", "Om provtagning redan är gjord"],
  "factors": [("Material och mängd", "Vilket material som ska hanteras och uppskattad omfattning."),("Skydd och åtkomst", "Arbetsplatsens förutsättningar och behovet av avskärmning."),("Prov och avfall", "Vad som ingår i provtagning, hantering och borttransport.")],
  "quote": ["Har företaget giltigt tillstånd för just uppdraget?", "Ingår provtagning och hantering av farligt avfall?", "Hur dokumenteras arbetet och när kan det utföras?"],
  "local": "Inför renovering av ett badrum, golvbyte, takarbete eller rivning i Stockholms län kan misstänkt asbest behöva undersökas. Vi hjälper dig att hitta rätt kontakt.",
  "local_detail": "Om arbetet sker i ett flerbostadshus kan information om tillträde, gemensamma utrymmen och planerad byggstart vara särskilt viktig för företaget. Ange om materialet är provtaget och om arbetet redan har avbrutits.",
  "next": "Läs om <a href='/asbestsanering/#arbete'>vilka material som kan innehålla asbest och vad företaget gör</a>.", "sources": [("Arbetsmiljöverket – tillstånd för rivning och sanering", AV_ASBEST),("Arbetsmiljöverket – anmälan av arbetet", AV_ANMALAN)]},
 "luktsanering": {
  "h1": "Luktsanering", "sub": "När lukten inte försvinner.", "lead": "Röklukt, nikotin, djurlukt eller annan kvarvarande lukt? Berätta om bostaden och problemet så försöker vi hitta ett saneringsföretag som kan bedöma källan och föreslå rätt åtgärd.",
  "photo": "Illustrationsbild: utrustning för luktbehandling i en bostad.",
  "prep": ["Vilken typ av lukt du märker", "Var den känns starkast och när den började", "Om bostaden är möblerad eller tom"],
  "factors": [("Källa och varaktighet", "Luktens ursprung och hur länge problemet har funnits."),("Yta och material", "Vilka rum och material som är berörda."),("Metod och återställning", "Vilka behandlingar, rengöring eller materialbyten som ingår.")],
  "quote": ["Hur ska källan till lukten undersökas?", "Vilka ytor behandlas, rengörs eller behöver bytas?", "Ingår uppföljning och vilka säkerhetsvillkor gäller?"],
  "local": "För dig som behöver hjälp med röklukt, nikotin, djurlukt eller annan besvärande lukt i en bostad eller lokal i Stockholms län, exempelvis inför en överlåtelse eller uthyrning.",
  "local_detail": "Ange om lägenheten eller lokalen är tom eller används, vilka rum som berörs och vilken tidplan du har. Det hjälper företaget att avgöra om ett besök och en bedömning behöver göras innan offert.",
  "next": "Kommer lukten från ett okänt fuktproblem? Läs även om <a href='/fuktutredning/'>fuktutredning</a>.", "sources": []},
 "fuktutredning": {
  "h1": "Fuktutredning", "sub": "Hitta orsaken till fukten.", "lead": "Fuktfläckar, mögellukt eller misstänkt läckage? Vi försöker hitta ett företag som kan undersöka problemet, bedöma orsaken och ge underlag för nästa åtgärd.",
  "photo": "Illustrationsbild: fuktmätning vid en vägg.",
  "prep": ["Vilket rum eller byggnadsdel som berörs", "När fukten eller lukten först dök upp", "Eventuella tidigare läckage eller reparationer"],
  "factors": [("Utredningens omfattning", "Antal rum och konstruktioner som behöver undersökas."),("Mätning och prov", "Typ av mätning, eventuell uppföljning och analys."),("Rapport", "Vilket underlag, dokumentation och åtgärdsförslag som ingår.")],
  "quote": ["Vilka rum och konstruktioner ska undersökas?", "Ingår provtagning och eventuella återbesök?", "Ingår skriftlig rapport med slutsatser och rekommendationer?"],
  "local": "Misstänker du fukt bakom en vägg, i ett våtrum, i källaren eller på vinden? Skicka en förfrågan för att få kontakt med en fuktutredare i Stockholms län.",
  "local_detail": "För en förening eller fastighetsägare kan det vara värdefullt att ange om tidigare protokoll eller skadeutredningar finns. För ett enskilt hus räcker det att beskriva var problemet märks och vad som hänt när du skickar förfrågan.",
  "next": "Har utredningen redan visat problem med mögel? Läs om <a href='/mogelsanering/'>mögelsanering</a>.", "sources": [("Folkhälsomyndigheten – fukt och mikroorganismer", FHM)]},
}

SERVICE_DETAILS.update(NEW_DETAILS)
# Preserve the Stockholm local pages; general pages have national reach.
for service in TJANSTER:
    service["desc"] = service["desc"].replace("Stockholms län", "hela Sverige")
for slug, detail in SERVICE_DETAILS.items():
    detail["lead"] = detail["lead"].replace("Stockholms län", "hela Sverige")

SEO_SERVICE = {
 "fuktutredning": ("Fuktutredning & avfuktning av krypgrund | SaneraNu","Fukt i krypgrund, källare eller vind? Begär hjälp med fuktutredning och bedömning av avfuktning. Kostnadsfri förfrågan i hela Sverige.","Fukt i krypgrund eller källare?","Fuktfläckar, lukt eller fukt i krypgrunden? Beskriv om du behöver en utredning, bedömning av avfuktning eller åtgärdsförslag. Vi försöker hitta rätt företag.","Avfuktning av krypgrund: vad behöver du hjälp med?","En fuktutredning kan ge underlag för val av åtgärd. Ange om du söker hjälp med en befintlig avfuktare eller en installation, så kan vi försöka matcha uppdraget med en utförare som erbjuder rätt tjänst. <a href='/kunskapsbank/avfuktning-krypgrund/'>Läs vår guide om avfuktning av krypgrund och kostnad</a>."),
 "mogelsanering": ("Mögelsanering & svartmögel – pris och hjälp | SaneraNu","Svartmögel, mögellukt eller mögel på vind och i källare? Jämför vad en mögelsanering kan omfatta och skicka en gratis förfrågan.","Mögel och svartmögel.","Har du upptäckt fläckar, svartmögel eller mögellukt i bostad, vind eller krypgrund? Vi försöker hitta ett företag som bedömer skadan och föreslår lämpliga åtgärder.","När svartmögel behöver bedömas","Färgen på en fläck avgör inte vad den består av eller hur den ska åtgärdas. Beskriv utrymme, material och om problemet återkommer. <a href='/kunskapsbank/svartmogel-sanering/'>Läs mer om svartmögel och när professionell sanering kan behövas</a>."),
 "radonsanering": ("Radonsanering – kostnad, utredning och åtgärder | SaneraNu","Behöver du radonsanering i villa eller flerbostadshus? Se vad som påverkar kostnaden och skicka en förfrågan om hjälp med radon.","Åtgärder mot radon.","Har en radonmätning visat förhöjda värden? Beskriv fastighet och mätresultat så försöker vi hitta en specialist som kan bedöma rätt åtgärd.","Vad ingår i en radonsaneringsoffert?","Be om en specificering av utredning, åtgärd, installation och eventuell uppföljande mätning. <a href='/kunskapsbank/kostnad-radonsanering/'>Se vår guide om radonsaneringens kostnad</a>."),
 "ventilationssanering": ("Ventilationssanering & ventilationsrengöring | SaneraNu","Rengöring av ventilationskanaler, lukt eller förorening efter skada? Beskriv behovet och skicka en förfrågan om hjälp i din villa eller fastighet.","Rengöring eller sanering?","Behöver du rengöring av ventilationskanaler i villa, eller sanering efter en skada? Beskriv behovet så försöker vi hitta ett företag som kan bedöma rätt åtgärd.","Ventilationsrengöring i villa eller fastighet","Rengöring, service och skadesanering är olika uppdrag. Ange systemtyp om du känner till den och om det gäller underhåll eller en förorening. Vi matchar rutinunderhåll endast om en relevant utförare finns. <a href='/kunskapsbank/ventilationsrengoring-villa/'>Läs om ventilationsrengöring i villa och vad priset påverkas av</a>."),
 "pcbsanering": ("PCB-sanering – fogmassor, inventering och offert | SaneraNu","PCB i fog- eller golvmassa? Beskriv inventeringsresultat, byggnad och omfattning. Skicka en förfrågan om PCB-sanering för fastigheten.","PCB i byggnad och fogmassa.","Behöver ni bedöma eller sanera PCB i en fastighet? Ange om det finns en inventering, vilka byggnadsdelar som berörs och vilken tidplan ni har.","PCB-sanering för fastighetsägare och BRF","Ange byggnadens adressområde, vilket underlag som finns, ungefärlig omfattning och tillträdesförutsättningar. Be företaget förklara hur arbetet, eventuella skyddsåtgärder, dokumentation och avfallshantering avgränsas. <a href='/kunskapsbank/pcb-fogmassa/'>Läs guiden om PCB i fogmassa</a>."),
 "oljesanering": ("Oljesanering – oljespill i mark eller fastighet | SaneraNu","Behöver du hjälp med oljespill, oljeläckage eller förorenad mark? Beskriv plats och omfattning så försöker vi hitta en miljösaneringsspecialist.","Oljespill och förorenade ytor.","Gäller det oljespill på mark, i en lokal eller i en fastighet? Beskriv ärendet och om det är akut så försöker vi hitta en lämplig specialist.","Underlag för oljesanering","Beskriv om spillet är nytt eller gammalt, vilken yta eller mark som berörs och om ansvariga redan har kontaktats. En utförare behöver bedöma omfattning, provtagning och vilka åtgärder som kan ingå innan pris lämnas.")
}
for slug,(title,desc,sub,lead,heading,body) in SEO_SERVICE.items():
    BY_SLUG[slug]["desc"]=desc
    SERVICE_DETAILS[slug]["sub"]=sub
    SERVICE_DETAILS[slug]["lead"]=lead


def service_hero(t=None, local=False):
    if t:
        d = SERVICE_DETAILS[t["slug"]]
        label = "Stockholms län" if local else "Akuta och planerade ärenden i hela Sverige"
        h1 = f'{e(t["namn"])} <em>i Stockholm.</em>' if local else f'{e(d["h1"])}<br><em>{e(d["sub"])}</em>'
        lead = d["local"] if local else d["lead"]
        path = f'/{t["slug"]}/'; bc = f'<a href="/">Start</a> / <a href="{path}">{e(t["namn"])}</a> / Stockholm' if local else f'<a href="/">Start</a> / {e(t["namn"])}'
        img, caption, w, h = t["slug"] + ".webp", d["photo"], 600, 400
        price_href = path + "#pris" if local else "#pris"
        choice = t["slug"]
    else:
        label = "Sanering i Stockholms län"; h1 = 'Sanering <em>i Stockholm.</em>'; lead = "Mögel, asbest, fukt eller luktproblem i bostad eller lokal? Beskriv ärendet så försöker vi hitta ett saneringsföretag i ditt område, akut eller planerat.";bc='<a href="/">Start</a> / Stockholm';img,caption,w,h="sanering.webp","Illustrationsbild: fuktkontroll i en bostad.",1050,700;price_href="#tjanster";choice=None
    link_txt = "Vad påverkar priset?" if t else "Se tjänsterna"
    return f'''<section class="hero service-hero"><div class="w"><div class="service-copy"><div class="crumb">{bc}</div><span class="kicker"><i></i>{e(label)}</span><h1>{h1}</h1><p class="lead">{e(lead)}</p><div class="hero-actions"><a class="acute-action" data-acute href="/?akut=1#forfragan">{BOLT} Akut hjälp</a><a class="quiet-link" href="{price_href}">{link_txt} →</a></div></div><div class="hero-form-wrap">{form(choice)}{JOUR}</div><figure class="service-photo"><img src="/{img}" alt="{e(caption)}" width="{w}" height="{h}" fetchpriority="high"><figcaption>{e(caption)}</figcaption></figure></div></section>'''

def service_proof():
    pairs=[("Kostnadsfri förfrågan","Inga förpliktelser."),("Akut eller planerat","Ange när du behöver hjälp."),("Du väljer själv","Offert och tid avtalas med utföraren.")]
    return '<div class="hero-note"><div class="w">'+''.join(f'<div class="proof">{CHECK}<div><strong>{e(h)}</strong><small>{e(d)}</small></div></div>' for h,d in pairs)+'</div></div>'

def service_nav(items):
    return '<nav class="service-nav" aria-label="På den här sidan"><div class="w">'+''.join(f'<a href="{e(href)}">{e(label)}</a>' for href,label in items)+'<a class="nav-cta" href="#forfragan">Skicka förfrågan →</a></div></nav>'

def service_sidebar(t, local=False):
    d=SERVICE_DETAILS[t["slug"]]
    items=''.join(f'<li>{CHECK}<span>{e(item)}</span></li>' for item in d["prep"])
    area_link = '<a href="/sanering/">Alla områden i Sverige →</a>' if not local else '<a href="/sanering/stockholm/">Alla tjänster i Stockholms län →</a>'
    return f'''<aside class="service-side" aria-label="Inför din förfrågan"><div class="side-card"><h3>Ha gärna detta redo</h3><p>Du behöver inte ha alla svar. Det här hjälper företaget att bedöma ärendet.</p><ul>{items}</ul><a href="#forfragan" class="btn">Beskriv ditt ärende →</a></div><div class="area-card"><h3>{"Stockholms län" if local else "Hela Sverige"}</h3><p>Vi utgår från fastighetens postnummer och försöker hitta ett företag i området.</p>{area_link}</div></aside>'''

def source_links(d):
    return '<p class="source-links">Läs mer: '+ ' · '.join(f'<a href="{e(url)}" target="_blank" rel="noopener">{e(label)}</a>' for label,url in d["sources"])+'</p>' if d["sources"] else ''

def service_price(t):
    d=SERVICE_DETAILS[t["slug"]]; factors=''.join(f'<div class="factor"><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a,b in d["factors"]); quote=''.join(f'<li>{e(i)}</li>' for i in d["quote"])
    return f'''<section class="b service-price" id="pris"><div class="w price-layout"><div><h2>Vad kostar {e(t["namn"].lower())}?</h2><p>Det beror på uppdragets omfattning och förutsättningar. SaneraNu tar inte betalt för förfrågan; företaget bedömer arbetet och lämnar pris.</p><div class="price-factors">{factors}</div></div><div class="quote-card"><h3>Be om en tydlig offert</h3><ul>{quote}</ul><p>Fråga även om moms, eventuella tillägg och när arbetet kan utföras. <a href="{KOV}" target="_blank" rel="noopener">Konsumentverkets råd inför att anlita hantverkare</a>.</p><a class="btn" href="#forfragan">Få kontakt med ett företag →</a></div></div></section>'''

def service_faq_data(t):
    faq=list(t["faq"])
    if t["slug"] == "mogelsanering":
        faq[1] = ("Räcker det att tvätta bort mögel?", "Det beror på hur djupt angreppet sitter och vad som orsakat fukten. För återkommande eller större problem är det klokt att få materialet och grundorsaken bedömda.")
        faq[2] = ("Betalar försäkringen?", "Det beror på skadans orsak och dina försäkringsvillkor. Kontakta försäkringsbolaget och fråga vilken dokumentation som krävs innan du beställer åtgärder.")
    if t["slug"] == "asbestsanering":
        faq[0] = ("Får jag ta bort asbest själv?", "Vi rekommenderar att du inte bearbetar misstänkt asbest själv. Företag som river eller sanerar asbest ska ha tillstånd från Arbetsmiljöverket. Be företaget visa att de har rätt tillstånd för uppdraget.")
    if t["slug"] == "luktsanering":
        faq[0] = ("Är ozonbehandling alltid rätt metod?", "Nej, valet av behandling beror på luktkällan, materialet och bostadens förutsättningar. Låt företaget bedöma lämplig metod och ge skriftliga säkerhetsinstruktioner.")
    faq.extend([("Kan jag markera ärendet som akut?", "Ja. Välj Akut – snarast så försöker vi hitta ett företag med jour. Tillgänglighet och svarstid kan inte garanteras."),("Kostar det att skicka en förfrågan?", "Nej, SaneraNu tar inte betalt av dig för förfrågan. Ett eventuellt uppdrag avtalar du direkt med företaget.")])
    return faq

def faq_section(t, faq):
    items=''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)
    return f'''<section class="b service-faq" id="fragor"><div class="w"><div class="faq-intro"><h2>Frågor om {e(t["namn"].lower())}</h2><p>Undrar du hur förmedlingen fungerar? <a href="/#fragor">Läs vanliga frågor om SaneraNu</a>.</p>{source_links(SERVICE_DETAILS[t["slug"]])}</div><div>{items}</div></div></section>'''

def service_process():
    return STEPS.replace('class="b"','class="b home-process"',1)

def service_related(t, local=False):
    choices=[BY_SLUG[x] for x in RELATED.get(t["slug"],[]) if x in BY_SLUG and x!=t["slug"]]
    for other in TJANSTER:
        if len(choices)>=3: break
        if other["slug"]!=t["slug"] and other not in choices: choices.append(other)
    related=''.join(kort(other, "stockholm/" if local and other["slug"] in LOKALT else "", photo=True) for other in choices[:3])
    return f'''<section class="b service-related"><div class="w"><div class="section-head"><h2>Andra tjänster</h2><p>Se även närliggande tjänster och vad som kan höra ihop med ditt ärende.</p></div><div class="grid">{related}</div></div></section>'''

def service_end():
    return '''<section class="final-cta"><div class="w"><div><h2>Beskriv problemet för oss.</h2><p>Kostnadsfri förfrågan, akut eller planerad. Du bestämmer själv om du vill gå vidare.</p></div><a class="btn" href="#forfragan">Till förfrågan →</a></div></section>'''

def service_structured(t, path, local=False):
    return {"@context":"https://schema.org","@type":"Service","name":f'Förmedling av {t["namn"].lower()}' + (" i Stockholm" if local else ""),"url":SITE+path,"serviceType":"Förmedling av saneringsförfrågningar","provider":{"@type":"Organization","name":BRAND,"url":SITE},"areaServed":({"@type":"AdministrativeArea","name":"Stockholms län"} if local else {"@type":"Country","name":"Sverige"})}

def tjanst(t):
    d=SERVICE_DETAILS[t["slug"]];slug=t["slug"];path=f'/{slug}/';faq=service_faq_data(t)
    ld=[crumbs((t["namn"],path)),service_structured(t,path),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
    blocks=[]
    for i,(h,b) in enumerate(t["sektioner"]):
        if h=="Vad påverkar priset?":continue
        if slug=="asbestsanering" and i==0:
            b=f'<p>Undvik att borra, slipa, riva eller på annat sätt bearbeta misstänkt asbest. Företag som river eller sanerar asbest måste ha nödvändigt tillstånd och anmäla arbetet till Arbetsmiljöverket. <a href="{AV_ASBEST}" target="_blank" rel="noopener">Läs aktuella krav hos Arbetsmiljöverket</a>.</p>'
            blocks.append(f'<div class="safety-panel" id="arbete"><h2>{e(h)}</h2>{b}</div>');continue
        if slug=="luktsanering" and "normalt gör" in h:
            b="<p>Företaget undersöker luktkällan och bedömer vilka ytor och material som behöver rengöras, behandlas eller bytas. Metoden väljs efter bedömningen. Fråga om säkerhetskraven och hur resultatet följs upp.</p>"
        b=b.replace("ett kastrullbrand","en kastrullbrand")
        ident=' id="arbete"' if i==0 else ''
        blocks.append(f'<div class="article-block"{ident}><h2>{e(h)}</h2>{b}</div>')
    local_link = f'<a href="/{slug}/stockholm/">Se hur vi förmedlar {e(t["namn"].lower())} i Stockholm.</a>' if slug in LOKALT else '<a href="/sanering/">Se vilka områden vi tar emot förfrågningar från.</a>'
    if slug in SEO_SERVICE:
        _,_,_,_,heading,body=SEO_SERVICE[slug]
        blocks.insert(1, f'<div class="article-block"><h2>{e(heading)}</h2><p>{body}</p></div>')
    blocks.append(f'<div class="article-block"><h2>Hitta rätt nästa steg</h2><p>{d["next"]} {local_link}</p>{source_links(d)}</div>')
    nav=service_nav([("#arbete","Vad ingår?"),("#pris","Pris och offert"),("#sa-fungerar-det","Så fungerar det"),("#fragor","Vanliga frågor")])
    title=SEO_SERVICE[slug][0] if slug in SEO_SERVICE else f'{t["namn"]} – kostnad, hjälp och förfrågan | SaneraNu'
    return head(title,t["desc"],path,ld)+service_hero(t)+service_proof()+nav+f'<section class="b service-content"><div class="w"><article class="service-article">{"".join(blocks)}</article>{service_sidebar(t)}</div></section>'+service_price(t)+service_process()+faq_section(t,faq)+service_city_links(slug)+service_guide_links(slug)+service_related(t)+service_end()+foot()

def lokal(t):
    slug=t["slug"];d=SERVICE_DETAILS[slug];name=t["namn"];path=f'/{slug}/stockholm/'
    ld=[crumbs((name,f'/{slug}/'),("Stockholm",path)),service_structured(t,path,True)]
    title=f'{name} i Stockholm – akut eller planerad hjälp | SaneraNu'; desc=f'Behöver du {name.lower()} i Stockholms län? Kostnadsfri förfrågan, akut eller planerad. Ange postnummer så försöker vi hitta ett företag i ditt område.'
    nav=service_nav([("#lokalt","Hjälp i Stockholm"),("#omrade","Område"),(f'/{slug}/#pris',"Pris och offert"),("#sa-fungerar-det","Så fungerar det")])
    content=f'''<section class="b service-content" id="lokalt"><div class="w"><article class="service-article"><div class="article-block"><h2>{e(name)} i Stockholms län</h2>{LOKALT[slug]}<p>{e(d["local_detail"])}</p></div><div class="article-block" id="omrade"><h2>Vilka områden tar vi emot förfrågningar från?</h2><p>{e(OMR)}. Ange postnumret för fastigheten i formuläret. Vi kan inte garantera att ett företag kan ta varje uppdrag; om vi inte hittar ett passande företag meddelar vi dig.</p></div><div class="article-block"><h2>Vad kostar det och vad bör offerten innehålla?</h2><p>Priset beror på ärendet. Läs våra <a href="/{slug}/#pris">prisfaktorer och frågor att ställa inför en offert</a>. SaneraNu tar inte betalt av dig för förfrågan.</p><p>{d["next"]}</p>{source_links(d)}</div></article>{service_sidebar(t,True)}</div></section>'''
    return head(title,desc,path,ld)+service_hero(t,True)+service_proof()+nav+content+service_process()+city_service_links("stockholm",slug)+service_city_links(slug,"stockholm")+service_guide_links(slug)+service_related(t,True)+service_end()+foot()

def stockholm():
    path="/sanering/stockholm/";korten=service_catalogue(local=True)
    title="Sanering i Stockholm – akut eller planerad saneringshjälp | SaneraNu"
    desc="Behöver du sanering i Stockholms län? Skicka en förfrågan om någon av våra 14 saneringstjänster. Vi försöker hitta ett saneringsföretag i ditt område."
    return head(title,desc,path,[crumbs(("Sanering i Stockholm",path))])+region_hero("Stockholm", "Behöver du hjälp med en vattenskada, mögel, asbest eller annan sanering i Stockholms län? Ange fastighetens postnummer så försöker vi hitta rätt företag.")+service_proof()+service_nav([("#tjanster","Tjänster i Stockholm"),("#omrade","Område"),("#sa-fungerar-det","Så fungerar det")])+f'''<section class="b region-services" id="tjanster"><div class="w"><div class="section-head"><h2>Saneringstjänster i Stockholm</h2><p>Välj tjänst för mer information och en förfrågan där tjänsten redan är vald.</p></div>{korten}</div></section><section class="b region-area" id="omrade"><div class="w area-grid"><div><h2>Saneringshjälp i Stockholms län.</h2><p>Oavsett om förfrågan gäller en villa, en lägenhet eller en kommersiell lokal försöker vi hitta ett företag som arbetar med rätt typ av ärende i området.</p><p>Ange fastighetens postnummer. Tillgänglighet och jourtider kan variera.</p><a class="btn" href="#forfragan">Skicka förfrågan →</a></div><div class="areas"><h3>Områden vi tar emot förfrågningar från</h3><p>{e(OMR)}.</p><p>Vi kan inte lova att ett företag kan ta varje uppdrag. Om vi inte hittar ett passande företag meddelar vi dig.</p></div></div></section>'''+city_service_links("stockholm")+service_process()+service_end()+foot()



def city_service_links(city, exclude=None):
    name=CITY_NAMES[city]
    links=''.join(f'<a href="/{t["slug"]}/{city}/">{e(t["namn"])} i {e(name)} →</a>' for t in TJANSTER if (t["slug"],city) in LOCAL_ALL and t["slug"]!=exclude)
    if not links: return ''
    return f'<section class="b region-area"><div class="w"><div class="section-head"><h2>Lokala guider i {e(name)}</h2><p>Lokala råd och information inför din förfrågan.</p></div><div class="area-links">{links}</div><p><a href="/sanering/{city}/">Alla tjänster i {e(name)} →</a></p></div></section>'

def service_city_links(slug, exclude=None):
    name=BY_SLUG[slug]["namn"]
    links=''.join(f'<a href="/{slug}/{city}/">{e(name)} i {e(n)} →</a>' for city,n,_ in CITIES if (slug,city) in LOCAL_ALL and city!=exclude)
    if not links: return ''
    return f'<section class="b region-area"><div class="w"><div class="section-head"><h2>Lokala guider om {e(name.lower())}</h2><p>Välj ort för lokala råd och information. Vi tar även emot förfrågningar från övriga Sverige.</p></div><div class="area-links">{links}</div><p><a href="/sanering/">Se alla områden →</a></p></div></section>'

def local_seo_page(t, city):
    slug=t["slug"]; name=t["namn"]; place=CITY_NAMES[city]; region=CITY_REGIONS[city]; d=SERVICE_DETAILS[slug]
    heading, guidance, source_name, source_url, q, answer=LOCAL_DATA[slug,city]
    path=f'/{slug}/{city}/'
    title=f'{name} i {place} – hjälp och offert | SaneraNu'
    desc=f'{name} i {place}: {heading[0].lower()+heading[1:]}. Kostnadsfri förfrågan, akut eller planerad.'
    schema=service_structured(t,path)
    schema["name"]=f'Förmedling av {name.lower()} i {place}'
    schema["areaServed"]={"@type":"City","name":place,"containedInPlace":{"@type":"Country","name":"Sverige"}}
    ld=[crumbs((name,f'/{slug}/'),(place,path)),schema]
    hero=service_hero(t)
    hero=hero.replace(f'<h1>{e(d["h1"])}<br><em>{e(d["sub"])}</em></h1>',f'<h1>{e(name)} <em>i {e(place)}.</em></h1>',1)
    hero=hero.replace(f'<a href="/">Start</a> / {e(name)}',f'<a href="/">Start</a> / <a href="/sanering/{city}/">{e(place)}</a> / {e(name)}',1)
    hero=hero.replace('Akuta och planerade ärenden i hela Sverige',f'Akuta och planerade ärenden i {e(place)}',1)
    local_lead=d["lead"].replace(" i hela Sverige","")
    hero=hero.replace(f'<p class="lead">{e(d["lead"])}</p>',f'<p class="lead">{e(local_lead)} Ange postnumret för fastigheten i {e(place)} med omnejd.</p>',1)
    nav=service_nav([("#lokalt",f"Lokal vägledning"),("#pris","Pris och offert"),("#fragor","Vanliga frågor"),("#sa-fungerar-det","Så fungerar det")])
    source=f'<p class="source-links">Lokal information: <a href="{e(source_url)}" target="_blank" rel="noopener">{e(source_name)} →</a>. SaneraNu är en fristående förmedling, inte en kommunal tjänst eller samarbetspartner till källan.</p>'
    prep=''.join(f'<li>{e(x)}</li>' for x in d["prep"])
    body=f"""<section class="b service-content" id="lokalt"><div class="w"><article class="service-article"><div class="article-block"><h2>{e(heading)}</h2><p>{e(guidance)}</p>{source}</div><div class="article-block"><h2>Om du behöver hjälp snarast</h2><p>Om du behöver hjälp snarast väljer du akut i formuläret. Vi försöker hitta rätt företag i {e(place)} eller omgivande område. Tillgång till utförare och jour beror på vilka företag som är anslutna och kan ta uppdraget.</p><p><a href="/{slug}/">Läs mer om {e(name.lower())} och vad arbetet innebär →</a></p>{source_links(d)}</div></article>{service_sidebar(t).replace('<h3>Hela Sverige</h3>',f'<h3>{e(place)} med omnejd</h3>').replace('<a href="/sanering/">Alla områden i Sverige →</a>',f'<a href="/sanering/{city}/">Alla tjänster i {e(place)} →</a>')}</div></section>"""
    # Distinct local question + relevant general questions, no duplicate FAQ markup.
    faq=[(q,answer)]+service_faq_data(t)[-2:]
    return head(title,desc,path,ld)+hero+service_proof()+nav+body+service_price(t)+faq_section(t,faq)+service_process()+city_service_links(city,slug)+service_city_links(slug,city)+service_guide_links(slug)+service_related(t)+service_end()+foot()

# Knowledge bank: semantic category navigation, readable articles and relevant in-page forms.
CSS += """
.guide-intro{padding:53px 0 42px;background:#eeebe4;border-bottom:1px solid #dfded7}.guide-intro h1{max-width:22ch;font-size:clamp(2rem,4.2vw,3.8rem);line-height:1.04}.guide-intro p{max-width:63ch;color:var(--muted);font-size:1.1rem}.guide-intro .crumb{margin-bottom:20px}.guide-intro .guide-tag{color:var(--acc2);font-weight:750;font-size:.86rem;letter-spacing:.03em}.guide-cats{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}.guide-cats a{border:1px solid #d5dad9;border-radius:8px;background:#fff;padding:7px 13px;font-size:.92rem;font-weight:650;text-decoration:none;color:var(--ink)}.guide-cats a:hover,.guide-cats a:focus-visible{border-color:var(--acc);color:var(--acc2)}.guide-index{padding:38px 0 55px}.guide-group{margin-bottom:39px;scroll-margin-top:94px}.guide-group h2{margin-bottom:17px}.guide-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.guide-card{display:flex;flex-direction:column;background:#fff;border:1px solid #dedfd9;border-radius:13px;overflow:hidden;text-decoration:none;color:var(--ink);height:100%;transition:border-color .15s,box-shadow .15s}.guide-card:hover{border-color:var(--acc);box-shadow:0 6px 22px #1220330c}.guide-card img{width:100%;height:160px;object-fit:cover;display:block}.guide-card-content{padding:19px;display:flex;flex-direction:column;flex:1;align-items:flex-start}.guide-card h3{font-size:1.2rem;line-height:1.25;margin:5px 0 10px}.guide-card p{color:var(--muted);line-height:1.5;font-size:.93rem;margin:0 0 15px}.guide-card .card-link{margin-top:auto;color:var(--acc2)}.guide-card small{color:var(--muted);font-size:.77rem;font-weight:650}.guide-featured .guide-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.guide-featured .guide-card-content{padding:16px}.guide-featured .guide-card h3{font-size:1.08rem}.guide-featured .guide-card p{font-size:.87rem}.guide-featured .guide-card img{display:none}.guide-hero-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:35px;align-items:center}.guide-hero-grid figure{margin:0}.guide-hero-grid img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:13px}.guide-hero-grid figcaption{font-size:.72rem;color:var(--muted);padding:4px 0}.guide-body{padding:46px 0}.guide-layout{display:grid;grid-template-columns:minmax(0,1fr) 315px;gap:65px;align-items:start}.guide-prose{min-width:0;max-width:72ch}.guide-prose h2{font-size:1.54rem;margin:30px 0 10px;line-height:1.23;scroll-margin-top:100px}.guide-prose p{line-height:1.75;color:#354451;margin:0 0 15px}.guide-summary{background:#edf1f3;border-left:4px solid var(--acc);padding:19px 22px;border-radius:0 10px 10px 0;margin:0 0 25px}.guide-summary strong{display:block;margin-bottom:5px}.guide-summary p{margin:0!important}.guide-side{position:sticky;top:104px;display:grid;gap:15px}.guide-side section{background:#fff;border:1px solid #dedfd9;border-radius:13px;padding:20px}.guide-side h2{font-size:1.1rem}.guide-side p{font-size:.93rem;color:var(--muted)}.guide-side ul{list-style:none;padding:0;margin:12px 0;display:grid;gap:9px}.guide-side li{display:flex;gap:9px;font-size:.9rem;align-items:start}.guide-side li svg{width:19px;height:19px;color:var(--acc2);flex:none;margin-top:3px}.guide-side .btn{width:100%;justify-content:center;text-align:center}.guide-toc{display:grid;gap:7px;font-size:.92rem}.guide-toc a{color:var(--ink);text-underline-offset:3px}.guide-source-list{border-top:1px solid #ddd;padding-top:20px;margin-top:30px}.guide-source-list h2{margin-top:0;font-size:1.25rem}.guide-source-list ul{font-size:.9rem;padding-left:21px}.guide-source-list li{margin:7px 0}.guide-source-list a{overflow-wrap:anywhere}.guide-form-section{padding:42px 0;background:#eeebe4;border-block:1px solid #ddd}.guide-form-section .w{display:grid;grid-template-columns:.9fr 1.1fr;gap:50px;align-items:start}.guide-form-section .form{box-shadow:0 8px 26px #12203310}.guide-form-section p{color:var(--muted)}.guide-related{padding:38px 0}.guide-related .guide-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.guide-banner{display:flex;gap:25px;align-items:center;justify-content:space-between;margin:20px 0 0;background:#fff;border:1px solid #dedfd9;border-radius:13px;padding:20px}.guide-banner h2{font-size:1.25rem}.guide-banner p{margin:0;color:var(--muted);font-size:.94rem}.guide-banner .btn{flex:none}.guide-index .form{margin-top:0}
@media(max-width:900px){.guide-grid,.guide-related .guide-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.guide-layout{grid-template-columns:1fr;gap:25px}.guide-side{position:static;grid-template-columns:1fr 1fr}.guide-side section:last-child{order:-1}.guide-hero-grid,.guide-form-section .w{grid-template-columns:1fr;gap:22px}.guide-hero-grid img{max-height:300px}.guide-intro{padding:32px 0}.guide-prose{max-width:none}}
@media(max-width:540px){.guide-grid,.guide-related .guide-grid,.guide-featured .guide-grid,.guide-side{grid-template-columns:1fr}.guide-card img{height:142px}.guide-intro h1{font-size:2.2rem}.guide-prose h2{font-size:1.35rem}.guide-body{padding:26px 0}.guide-banner{align-items:flex-start;flex-direction:column;gap:12px}.guide-hero-grid figure{display:none}.guide-form-section{padding:30px 0}.guide-card-content{padding:16px}}
"""

CSS += partner.CSS

def guide_path(g):
    return f'/kunskapsbank/{g["slug"]}/'

def guide_img(g):
    return (g["service"] or "sanering")+".webp"

def guide_card(g,photo=True):
    img=f'<img src="/{guide_img(g)}" alt="" width="600" height="400" loading="lazy" decoding="async">' if photo else ''
    return f'<a class="guide-card" href="{guide_path(g)}">{img}<div class="guide-card-content"><small>{e(g["cat"])}</small><h3>{e(g["title"])}</h3><p>{e(g["desc"])}</p><span class="card-link">Läs guiden →</span></div></a>'

def guide_form_section(g=None):
    slug=g["service"] if g else None
    h="Vill du få hjälp med ditt ärende?"
    extra=f'<p><a href="/{slug}/">Läs mer om {e(BY_SLUG[slug]["namn"].lower())} →</a></p>' if slug else '<p>Osäker på vilken tjänst du behöver? Välj Annat i formuläret och beskriv problemet.</p>'
    return f'<section class="guide-form-section"><div class="w"><div><h2>{h}</h2><p>Skicka en kostnadsfri förfrågan. Vi försöker hitta rätt specialist i ditt område. Du väljer själv om du vill gå vidare.</p>{extra}<p>Vid akuta ärenden försöker vi hitta ett företag med jour. Tillgänglighet kan variera.</p></div><div>{form(slug)}{JOUR}</div></div></section>'

def guide_category_id(cat):
    return "kategori-"+str(CATEGORIES.index(cat)+1)

def knowledge_home():
    cats=''.join(f'<a href="#{guide_category_id(c)}">{e(c)}</a>' for c in CATEGORIES)
    groups=''.join(f'<section class="guide-group" id="{guide_category_id(c)}"><h2>{e(c)}</h2><div class="guide-grid">{"".join(guide_card(g) for g in GUIDES if g["cat"]==c)}</div></section>' for c in CATEGORIES)
    path='/kunskapsbank/'
    return head("Kunskapsbank – guider om sanering, skador och kostnader | SaneraNu","Praktiska guider om sanering, vattenskador, mögel, asbest, radon, ROT, försäkringar och offerter. Hitta rätt nästa steg.",path,[crumbs(("Kunskapsbank",path)),{"@context":"https://schema.org","@type":"CollectionPage","name":"SaneraNu kunskapsbank","url":SITE+path,"inLanguage":"sv-SE"}])+f'<section class="guide-intro"><div class="w"><div class="crumb"><a href="/">Start</a> / Kunskapsbank</div><h1>Kunskap när skadan är framme.</h1><p>Ta reda på vad du kan göra, när en specialist behövs och hur du jämför en offert. Här finns praktiska guider om skador, inomhusmiljö, byggnad och kostnader.</p><div class="guide-cats" aria-label="Kategorier">{cats}</div></div></section><section class="guide-index"><div class="w">{groups}</div></section>'+guide_form_section()+foot()

def guide_page(g):
    slug=g["service"]; path=guide_path(g)
    image=guide_img(g); caption=SERVICE_DETAILS[slug]["photo"] if slug else "Illustrationsbild: fuktkontroll i en bostad."
    published=g.get("published","2026-12-18")
    pub_label="21 december 2026" if published=="2026-12-21" else "18 december 2026"
    schema={"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"url":SITE+path,"mainEntityOfPage":SITE+path,"image":SITE+"/"+image,"inLanguage":"sv-SE","datePublished":published,"dateModified":published,"author":{"@type":"Organization","name":BRAND,"url":SITE},"publisher":{"@type":"Organization","name":BRAND,"url":SITE}}
    lead= f'<a class="acute-action" data-acute href="?akut=1#forfragan">{BOLT} Akut hjälp</a>' if g["urgent"] else '<a class="btn" href="#forfragan">Skicka förfrågan →</a>'
    toc=''.join(f'<a href="#guide-del-{i}">{e(h)}</a>' for i,(h,p) in enumerate(g["sections"],1))
    paragraphs=''.join(f'<section><h2 id="guide-del-{i}">{e(h)}</h2><p>{e(p)}</p></section>' for i,(h,p) in enumerate(g["sections"],1))
    check=''.join(f'<li>{CHECK}<span>{e(v)}</span></li>' for v in g["check"])
    links=''.join(f'<li><a href="{e(url)}" target="_blank" rel="noopener">{e(n)} →</a></li>' for n,url in g["sources"])
    related=[BY_GUIDE[x] for x in g["related"]]
    if len(related)<3:
        for other in GUIDES:
            if other["slug"]!=g["slug"] and other not in related and (other["cat"]==g["cat"] or other["service"]==slug): related.append(other)
            if len(related)>=3: break
    header=f'''<section class="guide-intro"><div class="w"><div class="crumb"><a href="/">Start</a> / <a href="/kunskapsbank/">Kunskapsbank</a> / {e(g["cat"])}</div><div class="guide-hero-grid"><div><span class="guide-tag">{e(g["cat"])}</span><h1>{e(g["title"])}</h1><p>{e(g["desc"])}</p><div class="hero-actions">{lead}<a class="quiet-link" href="#guide-del-1">Läs vidare ↓</a></div></div><figure><img src="/{image}" alt="{e(caption)}" width="600" height="400" fetchpriority="high"><figcaption>{e(caption)}</figcaption></figure></div></div></section>'''
    body=f'''<section class="guide-body"><div class="w guide-layout"><article class="guide-prose"><div class="guide-summary"><strong>Kort svar</strong><p>{e(g["summary"])}</p></div>{paragraphs}<section class="guide-source-list"><h2>Källor och vidare läsning</h2><p>Publicerad 18 december 2026 av SaneraNu. Allmän vägledning, inte en individuell bedömning.</p><ul>{links}</ul></section></article><aside class="guide-side" aria-label="Snabbguide"><section><h2>På den här sidan</h2><nav class="guide-toc" aria-label="Artikelinnehåll">{toc}</nav></section><section><h2>Inför kontakt med ett företag</h2><ul>{check}</ul><a href="#forfragan" class="btn">Beskriv ditt ärende →</a><p>Kostnadsfri förfrågan. Ingen bokning.</p></section></aside></div></section>'''
    body=body.replace("18 december 2026",pub_label)
    more=f'<section class="guide-related"><div class="w"><div class="section-head"><h2>Läs också</h2><p><a href="/kunskapsbank/">Alla guider →</a></p></div><div class="guide-grid">{"".join(guide_card(x) for x in related[:3])}</div></div></section>'
    result=head(g["title"]+" | SaneraNu",g["desc"],path,[crumbs(("Kunskapsbank","/kunskapsbank/"),(g["title"],path)),schema])
    result=result.replace('property="og:type" content="website"','property="og:type" content="article"',1).replace(f'property="og:image" content="{SITE}/sanering.webp"',f'property="og:image" content="{SITE}/{image}"',1)
    return result+header+body+guide_form_section(g)+more+foot()

def service_guide_links(slug):
    gs=[g for g in GUIDES if g["service"]==slug]
    gs.sort(key=lambda g: g.get("published","2026-12-18"), reverse=True)
    if not gs:
        gs=[BY_GUIDE["jamfor-saneringsofferter"],BY_GUIDE["sanering-brf"]]
    links=''.join(guide_card(g,False) for g in gs[:3])
    return f'<section class="b guide-featured"><div class="w"><div class="section-head"><h2>Guider inför ditt uppdrag</h2><p><a href="/kunskapsbank/">Se hela kunskapsbanken →</a></p></div><div class="guide-grid">{links}</div></div></section>'

def home_guide_links():
    slugs=["avfuktning-krypgrund","svartmogel-sanering","kostnad-radonsanering","ventilationsrengoring-villa"]
    return '<div class="guide-featured"><div class="guide-grid">'+''.join(guide_card(BY_GUIDE[x],False) for x in slugs)+'</div></div><div class="guide-banner"><div><h2>Alla guider i kunskapsbanken</h2><p>Skador, fukt, byggmaterial, priser och försäkringar.</p></div><a class="btn" href="/kunskapsbank/">Till kunskapsbanken →</a></div>'


def textsida(path, title, desc, body, noindex=False):
    return head(title, desc, path, noindex=noindex) + f'<section class="b"><div class="w prose">{body}</div></section>' + foot()

OM = '''<h1>Om förmedlingen</h1><p>SaneraNu hjälper privatpersoner, bostadsrättsföreningar, företag och fastighetsägare i hela Sverige att hitta saneringsföretag för olika typer av skador och saneringsbehov. Tillgängligheten beror på vilka företag som är anslutna och kan ta uppdrag i området.</p>
<h2>Så arbetar vi</h2><ul><li>Du beskriver ärendet i formuläret.</li><li>Vi går igenom förfrågan och skickar den till ett saneringsföretag som arbetar med just detta i ditt område.</li><li>Om du har valt det, och det första företaget inte kan ta uppdraget, kan förfrågan gå till ett andra företag. Aldrig fler än två.</li><li>Om vi inte hittar ett passande företag meddelar vi dig.</li></ul>
<h2>Vad vi inte gör</h2><p>Vi förmedlar både akuta och planerade saneringsärenden. Vid akuta ärenden försöker vi hitta ett företag med jour. Själva saneringen och jourinsatsen utförs av företaget, inte SaneraNu. Avtal, pris och tidpunkt gör du direkt med företaget, och det är företaget som ansvarar för arbetet. Vi kan inte garantera att ett företag tar uppdraget eller när det kan komma.</p>
<h2>Vad vi efterfrågar när företagen ansluter</h2><p>Organisationsnummer, F-skatt, ansvarsförsäkring, tjänsteområde och eventuella jourtider. För asbestarbeten efterfrågar vi uppgifter om nödvändiga tillstånd. <a href="/#partnerkrav">Läs mer om partnerkraven</a>.</p><h2>Hur vi tjänar pengar</h2><p>Tjänsten är gratis för dig. Saneringsföretagen betalar för de förfrågningar de tar emot.</p>
<h2>Skadedjur?</h2><p>Gäller det skadedjur som vägglöss, kackerlackor eller råttor? Använd vår systertjänst <a href="https://avlusa.se/">Avlusa.se</a>.</p>'''

FORETAG = '''<h1>För saneringsföretag</h1><p>SaneraNu tar emot förfrågningar om 14 saneringstjänster från privatpersoner, bostadsrättsföreningar, fastighetsägare och företag i hela Sverige. Ni anger vilka uppdrag och postnummer ni kan ta emot.</p>
<h2>Så fungerar samarbetet</h2><ul><li>Ni anger vilka tjänster och vilka postnummer ni tar uppdrag i, samt om ni erbjuder jour och under vilka tider.</li><li>Förfrågningar som passar skickas till er – i första hand exklusivt till ett företag.</li><li>Ni kontaktar kunden direkt och lämnar offert.</li><li>Ni betalar bara för förfrågningar som levererats enligt avtal. Dubbletter, felaktiga kontaktuppgifter och förfrågningar utanför ert område eller er tjänst krediteras.</li></ul>
<h2>Pilot</h2><p>Vi startar med ett fåtal företag. De första förfrågningarna är kostnadsfria så att ni kan bedöma kvaliteten innan ni bestämmer er. Ingen bindningstid.</p>
<h2>Vad vi behöver från er</h2><p>Organisationsnummer och F-skatt, ansvarsförsäkring, tjänster och område, kontaktperson, faktureringsuppgifter och eventuellt journummer med jourtider. För uppdrag som kräver tillstånd eller särskild kompetens behöver vi underlag som visar att ni kan utföra just den typen av arbete.</p>
<h2>Ansök om att bli partner</h2><p><a class="btn" href="mailto:partner@avlusa.se?subject=Partneransökan%20SaneraNu&body=Företag%3A%20%0AOrganisationsnummer%3A%20%0ATjänster%20och%20kompetens%3A%20%0AOmråde%20%2F%20postnummer%3A%20%0AKontaktperson%3A%20%0ATelefon%3A%20%0AJournummer%20och%20jourtider%3A%20%0A">Mejla en partneransökan</a></p><p>Eller skriv till <a href="mailto:partner@avlusa.se">partner@avlusa.se</a>.</p>'''

KONTAKT = '''<h1>Kontakt</h1><p>Vill du skicka en förfrågan om sanering? Använd <a href="/#forfragan">formuläret</a> – då får vi de uppgifter som behövs för att hitta rätt företag.</p>
<h2>Frågor om tjänsten eller dina uppgifter</h2><p>Mejla <a href="mailto:info@avlusa.se?subject=SaneraNu">info@avlusa.se</a>. SaneraNu drivs av samma team som Avlusa.se.</p>
<h2>Saneringsföretag</h2><p>Mejla <a href="mailto:partner@avlusa.se?subject=SaneraNu">partner@avlusa.se</a> eller läs mer på <a href="/for-foretag/">För företag</a>.</p>
<h2>Akut skada eller fara?</h2><p>Du kan markera din <a href="/#forfragan">förfrågan som akut</a> så försöker vi hitta ett företag med jour. Vid omedelbar fara, ring 112. Om skadan pågår kan du även kontakta ditt försäkringsbolags skadejour eller fastighetens jour.</p>'''

VILLKOR = '''<h1>Villkor</h1><p>Dessa villkor gäller när du skickar en förfrågan via saneranu.se.</p>
<h2>Tjänsten</h2><p>SaneraNu är en kostnadsfri förmedlingstjänst. Vi tar emot din förfrågan och försöker matcha den med ett saneringsföretag. Vi utför inga saneringar och lämnar inga offerter.</p>
<h2>Ingen garanti</h2><p>Vi kan inte garantera att ett företag tar emot förfrågan, när det kontaktar dig eller vilket pris det erbjuder. För akuta ärenden beror tillgängligheten på företag med jour i området. Om vi inte hittar ett passande företag meddelar vi dig.</p>
<h2>Avtal och ansvar</h2><p>Ett eventuellt avtal ingås direkt mellan dig och saneringsföretaget. Företaget ansvarar för offert, utförande, garantier och eventuella tillstånd. SaneraNu är inte part i avtalet och ansvarar inte för företagets arbete.</p>
<h2>Antal företag</h2><p>Förfrågan skickas i första hand till ett företag. Endast om du har valt det i formuläret kan den skickas till ytterligare ett företag, högst två totalt.</p>
<h2>Dina uppgifter</h2><p>Uppgifterna är dina och lämnas av dig frivilligt. Lämna inga hälsouppgifter eller andra känsliga uppgifter i fritextfältet. Hur vi behandlar personuppgifter framgår av <a href="/integritet/">integritetspolicyn</a>.</p>
<h2>Ändringar</h2><p>Vi kan uppdatera villkoren. Den version som gällde när du skickade förfrågan gäller för den förfrågan.</p>'''

INTEGRITET = '''<h1>Integritetspolicy</h1><p>Här beskriver vi hur SaneraNu hanterar personuppgifter när du skickar en förfrågan.</p>
<h2>Personuppgiftsansvarig</h2><p>Personuppgiftsansvarig för SaneraNu är Pascal Håkansson. Kontakt: <a href="mailto:info@avlusa.se">info@avlusa.se</a>.</p>
<h2>Vilka uppgifter vi behandlar</h2><p>Namn, telefonnummer och/eller e-post, postnummer, typ av fastighet, din roll, tidsram, om det är ett försäkringsärende, typ av problem och din beskrivning av ärendet.</p>
<h2>Varför och med vilket stöd</h2><p>För att hantera din förfrågan, matcha den med ett saneringsföretag och kontakta dig om det behövs. Den rättsliga grunden är ditt samtycke, som du lämnar när du skickar formuläret. Du kan när som helst återkalla det.</p>
<h2>Mottagare</h2><p>Ett saneringsföretag som kan ta uppdraget, och om du har valt det ytterligare ett. Företaget blir själv ansvarigt för de uppgifter det tar emot. Vi använder även leverantörer för drift och e-post som behandlar uppgifterna för vår räkning. Vi säljer inte dina uppgifter och använder dem inte för annan marknadsföring.</p>
<h2>Hur länge</h2><p>Förfrågningar sparas i högst 12 månader och raderas sedan.</p>
<h2>Intresseanmälan från saneringsföretag</h2><p>Partnerformuläret skapar ett mejlutkast lokalt i din webbläsare. Om du väljer att skicka mejlet behandlar vi företags- och kontaktuppgifter för att svara på intresseanmälan och bedöma ett möjligt samarbete. Lämna inte kunduppgifter eller känsliga personuppgifter. Kontakta oss vid frågor eller för att begära radering.</p><h2>Kakor och statistik</h2><p>Med ditt frivilliga godkännande använder vi Google Analytics 4 för att mäta besök och formulärsteg. Du kan välja statistik utan annonsmätning, statistik med annonsmätning eller avstå helt. Google kan behandla kakidentifierare, tekniska uppgifter om webbläsare och besök, sidans adress och hänvisande webbplats samt om formulärsteg slutförts. Om du väljer annonsmätning får Google även använda klickidentifierare för att mäta vilka annonser som leder till förfrågningar. Inga kontaktuppgifter, postnummer eller fritext ingår i våra anpassade statistikhändelser; bara godkända kampanjparametrar inkluderas i sidans mätadress. Google Analytics laddas inte om du avstår. Annonsanpassning och Google Signals är avstängda i webbplatsens mätkod. Statistikvalet sparas lokalt i upp till 180 dagar; du kan när som helst ändra det via Statistikinställningar i sidfoten. Du kan ta tillbaka ditt godkännande utan att påverka din förfrågan. En grov källa (till exempel organisk sökning) kan följa med din förfrågan; med statistikgodkännande sparas källan även under besöket. Förfrågningar fungerar oberoende av statistikvalet. Läs mer om <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Googles databehandling</a>.</p>
<h2>Dina rättigheter</h2><p>Du har rätt att begära tillgång, rättelse eller radering, att invända och att återkalla ditt samtycke. Mejla oss. Du kan också klaga hos Integritetsskyddsmyndigheten (IMY).</p>'''

def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for name, body in (("site.css", CSS.strip()), ("site.js", JS.strip()), ("analytics.js", ANALYTICS_JS.strip()), ("favicon.svg", FAV)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(body)
    asset = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sanering.webp")
    shutil.copyfile(asset, os.path.join(OUT, "sanering.webp"))
    for t in TJANSTER:
        name = t["slug"] + ".webp"
        if t["slug"] in ASSETS:
            with open(os.path.join(OUT, name), "wb") as image_file: image_file.write(base64.b64decode(ASSETS[t["slug"]]))
        else: shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), name), os.path.join(OUT, name))
    page("/", start())
    urls = ["/"]
    for t in TJANSTER:
        page(f'/{t["slug"]}/', tjanst(t)); urls.append(f'/{t["slug"]}/')
        if t["slug"] in LOKALT:
            page(f'/{t["slug"]}/stockholm/', lokal(t)); urls.append(f'/{t["slug"]}/stockholm/')
    for (service,city) in LOCAL_DATA:
        path=f"/{service}/{city}/"; page(path, local_seo_page(BY_SLUG[service],city)); urls.append(path)
    page("/sanering/stockholm/", stockholm()); urls.append("/sanering/stockholm/")
    page("/sanering/", nationwide()); urls.append("/sanering/")
    for region in REGIONS:
        path=f"/sanering/{region[0]}/"; page(path, regional_page(*region)); urls.append(path)
    for p, ti, de, bo in (("/om/", "Om förmedlingen | SaneraNu", "Så fungerar SaneraNu och vad vi gör och inte gör.", OM),
                          
                          ("/kontakt/", "Kontakt | SaneraNu", "Kontakta SaneraNu.", KONTAKT),
                          ("/villkor/", "Villkor | SaneraNu", "Villkor för att skicka en förfrågan via SaneraNu.", VILLKOR),
                          ("/integritet/", "Integritetspolicy | SaneraNu", "Så hanterar SaneraNu personuppgifter.", INTEGRITET)):
        page(p, textsida(p, ti, de, bo)); urls.append(p)
    path="/for-foretag/"
    page(path, head("Bli partner – för saneringsföretag | SaneraNu","Ta emot relevanta saneringsförfrågningar. Ange tjänster, område och jour. Kostnadsfri intresseanmälan för saneringsföretag i Sverige.",path,[crumbs(("För saneringsföretag",path))])+partner.page_body(TJANSTER,COUNTIES)+foot()); urls.append(path)
    with open(os.path.join(OUT,"partner.js"),"w",encoding="utf-8") as fh: fh.write(partner.JS)
    page("/kunskapsbank/", knowledge_home()); urls.append("/kunskapsbank/")
    for guide in GUIDES:
        path=guide_path(guide); page(path,guide_page(guide)); urls.append(path)
    # Gamla adresser från första versionen
    flytt("/skadedjur/", "https://avlusa.se/")
    for slug,name,län in REGIONS:
        flytt(f"/sanering-{slug}/", f"/sanering/{slug}/")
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

