#!/usr/bin/env python3
"""Build the static demo from verified sources.json (no network, no dependencies)."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))
E = html.escape

# Asymmetric spans for the collage — deliberately not uniform rounded cards.
SPANS = ['s7', 's5', 's4', 's8', 's6', 's6', 's5', 's7', 's8', 's4',
         's4', 's4', 's4', 's6', 's6', 's7', 's5', 's4', 's8', 's5',
         's7', 's6']

# Bakesy uses the same photograph for the 6" and 8" barrel cakes; show one tile.
featured = [x for x in DATA['featured'] if x['image'] != 'barrel_8.jpg']

tiles = []
for idx, item in enumerate(featured):
    span = SPANS[idx % len(SPANS)]
    tiles.append(f'''      <article class="tile {span}" data-group="{E(item['group'])}" data-name="{E(item['name'])}"
               data-price="{E(item['price'])}" data-img="assets/{E(item['image'])}" tabindex="0" role="button"
               aria-label="Open {E(item['name'])}">
        <img src="assets/{E(item['image'])}" alt="{E(item['alt'])}" loading="lazy">
        <div class="caption">
          <span class="num">{idx + 1:02d}</span>
          <span class="name">{E(item['name'])}</span>
          <span class="price">{E(item['price'])}</span>
        </div>
      </article>''')

gallery = '\n'.join(
    f'        <img src="assets/{E(g["image"])}" alt="Real bakery photo from the Bakesy gallery" loading="lazy">'
    for g in DATA['gallery']
)

rows = '\n'.join(
    f'          <li><span>{E(c["name"])}</span><b>{E(c["price"])}</b></li>'
    for c in DATA['catalog']
)

reviews = '\n'.join(f'''        <blockquote class="review">
          <p>“{E(r['quote'])}”</p>
          <footer>{E(r['author'])} · {E(r['item'])} · {E(r['when'])} · Verified Order</footer>
        </blockquote>''' for r in DATA['reviews'])

cats = ' · '.join(
    f'<a href="{E(c["url"])}" target="_blank" rel="noopener">{E(c["name"])}</a>'
    for c in DATA['categories']
)

L = DATA['links']
P = DATA['policies']

html_doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>The Crafty Cookie — Friday pickup concept (unofficial)</title>
<meta name="description" content="Unofficial design concept for The Crafty Cookie, Mount Nebo, WV. Built from the public Bakesy storefront. Orders stay on Bakesy.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8D%83%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="rail">
  <a class="brand" href="#top"><img src="assets/logo.jpg" alt="The Crafty Cookie logo"><span>THE CRAFTY COOKIE<em>MOUNT NEBO, WV</em></span></a>
  <span class="disclosure">Unofficial design concept. Not affiliated with The Crafty Cookie.</span>
  <nav>
    <a href="#counter">Counter</a><a href="#ticket">Rules</a><a href="#board">Prices</a>
    <a class="cta" href="{E(L['order_request'])}" target="_blank" rel="noopener">Order on Bakesy ↗</a>
  </nav>
</header>

<main id="top">
  <section class="hero" aria-label="Real cakes and cookies from the Bakesy storefront">
    <div class="hero-photo main"><img src="assets/hero_teapots.jpg" alt="Real teapot-shaped cake pops from The Crafty Cookie Bakesy storefront"></div>
    <div class="hero-photo side-a"><img src="assets/heart_vintage.jpg" alt="Real vintage heart cake from The Crafty Cookie Bakesy storefront"></div>
    <div class="hero-photo side-b"><img src="assets/book_cake.jpg" alt="Real stacked book cake from The Crafty Cookie Bakesy storefront"></div>
    <div class="hero-copy">
      <p class="kicker">MOUNT NEBO, WEST VIRGINIA · 245 RATINGS ON BAKESY</p>
      <h1>PICKED UP<br>FRIDAY.<br><span>MADE HERE.</span></h1>
      <p class="sub">A counter view of the real cakes, cupcakes, rolls and cookie cakes — with the bakery's own ordering rules printed beside them. Every order still goes through Bakesy.</p>
    </div>
    <div class="ribbon"><span>NO DELIVERY. EVER.</span><span>$40 ORDER MINIMUM</span><span>50% DEPOSIT IN 48 HOURS</span><span>LAYAWAY AVAILABLE</span></div>
  </section>

  <div class="notice">{E(DATA['announcement']).replace(' / ', ' <b>— Only printed ones</b> ')}</div>

  <section id="counter" class="counter">
    <div class="head">
      <div>
        <p class="kicker">01 / THE COUNTER</p>
        <h2>What actually comes out of the oven</h2>
        <p class="lede">Real photographs and exact names and prices from the public Bakesy storefront. Tap any photo for the larger view.</p>
      </div>
      <div class="filters" role="group" aria-label="Filter by item type">
        <button class="chip active" data-filter="all">All</button>
        <button class="chip" data-filter="cakes">Cakes</button>
        <button class="chip" data-filter="cupcakes">Cupcakes</button>
        <button class="chip" data-filter="cookies">Cookies</button>
        <button class="chip" data-filter="rolls">Rolls</button>
        <button class="chip" data-filter="pops">Pops</button>
        <button class="chip" data-filter="offerings">Boxes</button>
      </div>
    </div>
    <div class="collage" id="collage">
{chr(10).join(tiles)}
    </div>
    <div class="gallery-strip" aria-label="More real bakery photos from the Bakesy gallery">
{gallery}
    </div>
  </section>

  <section id="ticket" class="ticket-wrap">
    <div class="ticket">
      <div class="ticket-top"><span>THE CRAFTY COOKIE · MOUNT NEBO, WV</span><span>ORDER TICKET / READ BEFORE REQUESTING</span></div>
      <h2>THE FRIDAY TICKET</h2>
      <p class="idea">One idea behind this concept: this bakery's rules are as distinctive as its cakes, so they are printed like a pickup ticket right next to the photos instead of buried in a FAQ.</p>
      <dl class="rules">
        <div><dt>Minimum</dt><dd>{E(P['order_minimum'])}</dd></div>
        <div><dt>Deposit</dt><dd>{E(P['typical_deposit'])} · non-refundable, paid within 48 hr or the app deletes the order</dd></div>
        <div><dt>Balance</dt><dd>Paid 1 week before the scheduled pickup</dd></div>
        <div><dt>Rush</dt><dd>{E(P['rush_fee'])}</dd></div>
        <div><dt>Card</dt><dd>Add 4% for credit card payment</dd></div>
        <div><dt>Pickup</dt><dd>{E(P['pickup'])}</dd></div>
        <div><dt>Delivery</dt><dd>{E(P['delivery'])}</dd></div>
        <div><dt>Layaway</dt><dd>{E(P['layaway'])}</dd></div>
      </dl>
      <div class="ticket-foot">
        <p><b>Customized sugar cookies:</b> {E(P['customized_sugar_cookies'])}.</p>
        <div class="ticket-actions">
          <a class="cta" href="{E(L['order_request'])}" target="_blank" rel="noopener">Order request on Bakesy ↗</a>
          <a class="ghost" href="{E(L['availability'])}" target="_blank" rel="noopener">Availability on Bakesy ↗</a>
        </div>
      </div>
      <div class="cutline">✂ — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — —</div>
    </div>
  </section>

  <section id="board" class="board">
    <div class="head">
      <div>
        <p class="kicker">02 / PRICE BOARD</p>
        <h2>Exact items and prices</h2>
        <p class="lede">Copied from the storefront on 31 December 2026. Search filters this list locally; nothing is sent anywhere.</p>
      </div>
      <label class="search">Find an item <input id="find" type="search" placeholder="e.g. barrel, cupcake, smash" autocomplete="off"></label>
    </div>
    <ul class="catalog" id="catalog">
{rows}
    </ul>
  </section>

  <section id="reviews" class="reviews">
    <div class="head">
      <div>
        <p class="kicker">03 / VERIFIED ORDERS</p>
        <h2>What buyers wrote</h2>
        <p class="lede">Four quotes from <a href="{E(L['reviews'])}" target="_blank" rel="noopener">Bakesy Ratings &amp; Reviews</a> (245 ratings). Nothing edited or invented.</p>
      </div>
    </div>
    <div class="review-grid">
{reviews}
    </div>
  </section>

  <section id="about" class="about">
    <div class="head">
      <div>
        <p class="kicker">04 / ABOUT &amp; ORDER</p>
        <h2>The bakery keeps the orders</h2>
      </div>
    </div>
    <div class="about-grid">
      <div>
        <p class="about-text">{E(DATA['about'])}</p>
        <p class="note">This is a design demonstration only. Order buttons lead to the existing Bakesy storefront; no checkout, payment or order management is built here.</p>
        <div class="socials">
          <a href="{E(L['instagram'])}" target="_blank" rel="noopener">Instagram ↗</a>
          <a href="{E(L['facebook'])}" target="_blank" rel="noopener">Facebook ↗</a>
          <a href="{E(L['tiktok'])}" target="_blank" rel="noopener">TikTok ↗</a>
          <a href="{E(L['contact_sms'])}">Text the bakery ↗</a>
        </div>
      </div>
      <div class="catlist">
        <p class="kicker">BAKESY CATEGORIES</p>
        <p>{cats}</p>
        <p class="kicker" style="margin-top:1.4rem">BAKESY PAGES</p>
        <p><a href="{E(L['gallery'])}" target="_blank" rel="noopener">Gallery ↗</a> · <a href="{E(L['faqs'])}" target="_blank" rel="noopener">FAQs ↗</a> · <a href="{E(L['reviews'])}" target="_blank" rel="noopener">Reviews ↗</a></p>
      </div>
    </div>
  </section>
</main>

<footer class="foot">
  <p><b>Unofficial design concept. Not affiliated with The Crafty Cookie.</b> All product photographs, the logo, names, prices, policies and reviews belong to their owners and are used here solely for this design demonstration. They need the owner's permission before commercial publication.</p>
  <p>Noindex · no cookies · no analytics · no visitor data collected. Built from public Bakesy pages on 31 December 2026.</p>
</footer>

<div class="lightbox" id="lightbox" hidden aria-modal="true" role="dialog">
  <button class="close" id="close" aria-label="Close">×</button>
  <img id="lb-img" alt="">
  <div class="lb-cap"><b id="lb-name"></b><span id="lb-price"></span><a id="lb-link" href="{E(L['order_request'])}" target="_blank" rel="noopener">Order on Bakesy ↗</a></div>
</div>
<script src="app.js"></script>
</body>
</html>
'''
(ROOT / 'index.html').write_text(html_doc, encoding='utf-8')

css = r'''*{box-sizing:border-box}
:root{--bg:#141110;--ink:#f5efe9;--muted:#a89d96;--coral:#f26d7d;--gold:#d7a44d;--line:#3b3330;--paper:#efe7de}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Arial,Helvetica,sans-serif;line-height:1.45;overflow-x:hidden}
a{color:inherit}
img{display:block;max-width:100%}
.kicker{font:700 11px/1.3 "Courier New",monospace;letter-spacing:.18em;color:var(--coral);text-transform:uppercase;margin:0 0 .7rem}
.rail{position:sticky;top:0;z-index:40;display:flex;align-items:center;gap:1rem;justify-content:space-between;padding:.55rem 1.4rem;background:rgba(20,17,16,.95);border-bottom:1px solid var(--line);backdrop-filter:blur(6px)}
.brand{display:flex;align-items:center;gap:.6rem;text-decoration:none;font-weight:900;font-size:13px;letter-spacing:.08em}
.brand img{width:36px;height:36px;object-fit:cover;border:1px solid var(--coral)}
.brand em{display:block;font:600 9px/1.2 "Courier New",monospace;letter-spacing:.16em;color:var(--muted);font-style:normal}
.disclosure{font:600 10px/1.2 "Courier New",monospace;color:var(--muted);letter-spacing:.05em}
.rail nav{display:flex;align-items:center;gap:1.1rem;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.rail nav a{text-decoration:none;color:var(--muted)}
.rail nav a:hover{color:var(--ink)}
.cta,.ghost{display:inline-block;background:var(--coral);color:#1b1214!important;padding:.7rem 1.1rem;text-decoration:none;font-weight:900;letter-spacing:.05em;font-size:12px;text-transform:uppercase;border:2px solid var(--coral)}
.ghost{background:transparent;color:var(--ink)!important;border-color:var(--line)}
.ghost:hover{border-color:var(--coral)}
.hero{position:relative;min-height:92vh;display:grid;grid-template-columns:62% 38%;grid-template-rows:52% 48%;background:#0c0a09}
.hero-photo{overflow:hidden;position:relative}
.hero-photo img{width:100%;height:100%;object-fit:cover}
.hero-photo.main{grid-row:1 / 3}
.hero-photo.side-a{border-left:2px solid var(--bg);border-bottom:2px solid var(--bg)}
.hero-photo.side-b{border-left:2px solid var(--bg)}
.hero-copy{position:absolute;left:3.5vw;bottom:8.5vh;z-index:5;max-width:min(680px,72vw)}
.hero-copy h1{font-family:Impact,"Arial Narrow",Arial,sans-serif;font-weight:900;font-size:clamp(3rem,8vw,8rem);line-height:.87;letter-spacing:-.02em;margin:.3rem 0 1rem;text-transform:uppercase;text-shadow:0 3px 24px rgba(0,0,0,.65)}
.hero-copy h1 span{color:var(--coral)}
.hero-copy .sub{background:rgba(20,17,16,.88);border-left:4px solid var(--coral);padding:.8rem 1rem;max-width:470px;font-size:14px;color:#e7ded7}
.hero-copy .kicker{background:rgba(20,17,16,.88);display:inline-block;padding:.35rem .55rem;margin-bottom:.4rem}
.ribbon{position:absolute;bottom:0;left:0;right:0;z-index:6;display:flex;flex-wrap:wrap;justify-content:space-between;gap:.8rem;background:var(--coral);color:#1b1214;padding:.55rem 1.4rem;font:900 11px/1.2 "Courier New",monospace;letter-spacing:.12em}
.notice{background:var(--gold);color:#1b1214;padding:.7rem 1.4rem;font-weight:800;font-size:13px;letter-spacing:.04em;text-align:center}
.head{display:flex;align-items:flex-end;justify-content:space-between;gap:1.5rem;flex-wrap:wrap;margin-bottom:1.8rem}
.head h2{font-family:Impact,"Arial Narrow",Arial,sans-serif;font-weight:900;font-size:clamp(2rem,4.2vw,3.6rem);line-height:1;margin:0 0 .5rem;letter-spacing:.01em;text-transform:uppercase}
.lede{color:var(--muted);max-width:60ch;margin:0;font-size:14px}
.counter,.board,.reviews,.about{padding:clamp(2.5rem,6vw,5rem) clamp(1.1rem,4vw,3rem)}
.filters{display:flex;gap:.4rem;flex-wrap:wrap}
.chip{background:transparent;color:var(--muted);border:1px solid var(--line);padding:.45rem .8rem;font:700 11px/1 "Courier New",monospace;letter-spacing:.1em;text-transform:uppercase;cursor:pointer}
.chip.active,.chip:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.collage{display:grid;grid-template-columns:repeat(12,1fr);gap:10px}
.tile{position:relative;overflow:hidden;background:#221d1b;cursor:pointer;border:1px solid var(--line)}
.tile.s7{grid-column:span 7}.tile.s5{grid-column:span 5}.tile.s4{grid-column:span 4}.tile.s6{grid-column:span 6}.tile.s8{grid-column:span 8}
.tile img{width:100%;aspect-ratio:16/10;object-fit:cover;transition:transform .35s ease}
.tile.s4 img{aspect-ratio:1/1}
.tile:hover img{transform:scale(1.04)}
.tile[hidden]{display:none}
.caption{display:flex;align-items:baseline;gap:.7rem;padding:.55rem .7rem;background:#1a1615;border-top:2px solid var(--coral)}
.caption .num{font:700 10px "Courier New",monospace;color:var(--coral)}
.caption .name{font-size:13px;font-weight:800;flex:1}
.caption .price{font:700 11px "Courier New",monospace;color:var(--gold);white-space:nowrap}
.gallery-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:18px;padding-top:18px;border-top:1px solid var(--line)}
.gallery-strip img{width:100%;aspect-ratio:1/1;object-fit:cover;border:1px solid var(--line)}
.ticket-wrap{padding:0 clamp(1.1rem,4vw,3rem) clamp(2.5rem,6vw,5rem)}
.ticket{background:var(--paper);color:#1e1917;padding:clamp(1.4rem,3vw,2.6rem);position:relative;box-shadow:12px 12px 0 var(--coral)}
.ticket-top{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;font:700 10px "Courier New",monospace;letter-spacing:.14em;border-bottom:2px solid #1e1917;padding-bottom:.7rem}
.ticket h2{font-family:Impact,"Arial Narrow",Arial,sans-serif;font-size:clamp(2rem,4.5vw,3.8rem);line-height:1;margin:1.1rem 0 .4rem;letter-spacing:.02em;text-transform:uppercase}
.idea{font-size:14px;max-width:72ch;color:#4d4340;margin:0 0 1.4rem}
.rules{display:grid;grid-template-columns:repeat(2,1fr);gap:0 2rem;margin:0;border-top:1px dashed #8e8078}
.rules div{display:grid;grid-template-columns:110px 1fr;gap:.8rem;padding:.7rem 0;border-bottom:1px dashed #8e8078}
.rules dt{font:800 11px "Courier New",monospace;letter-spacing:.12em;text-transform:uppercase;color:#a63e4e}
.rules dd{margin:0;font-size:13.5px;font-weight:600}
.ticket-foot{margin-top:1.3rem;font-size:13px;color:#3b3330}
.ticket-actions{display:flex;gap:.7rem;flex-wrap:wrap;margin-top:1rem}
.ticket-actions .ghost{color:#1e1917!important;border-color:#1e1917}
.cutline{font:700 12px "Courier New",monospace;color:#8e8078;overflow:hidden;margin-top:1.4rem;white-space:nowrap}
.board{background:#1b1716}
.search{font:700 11px "Courier New",monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);display:flex;flex-direction:column;gap:.4rem}
.search input{background:transparent;border:1px solid var(--line);color:var(--ink);padding:.65rem .8rem;font:500 14px Arial,sans-serif;min-width:240px}
.catalog{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:0 2rem}
.catalog li{display:flex;justify-content:space-between;gap:.8rem;border-bottom:1px solid var(--line);padding:.55rem 0;font-size:13.5px}
.catalog li b{font:700 12px "Courier New",monospace;color:var(--gold);white-space:nowrap}
.review-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.review{margin:0;padding:1.3rem;background:#1d1817;border-top:3px solid var(--coral)}
.review p{margin:0 0 1rem;font-size:14px}
.review footer{font:600 10px/1.5 "Courier New",monospace;letter-spacing:.06em;color:var(--muted);text-transform:uppercase}
.about-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:2rem}
.about-text{font-size:clamp(1.2rem,2.2vw,1.7rem);font-weight:700;margin:0 0 1rem}
.note{color:var(--muted);font-size:13.5px;max-width:60ch}
.socials{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.2rem}
.socials a{font:800 11px "Courier New",monospace;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--coral);padding:.55rem .75rem;text-decoration:none}
.catlist{background:#1d1817;padding:1.4rem;border:1px solid var(--line);font-size:13px}
.catlist a{text-decoration:none;border-bottom:1px solid var(--coral)}
.foot{border-top:1px solid var(--line);padding:1.5rem clamp(1.1rem,4vw,3rem);color:var(--muted);font-size:12px;max-width:110ch}
.lightbox{position:fixed;inset:0;z-index:100;background:rgba(10,8,8,.94);display:grid;place-items:center;padding:2rem}
.lightbox[hidden]{display:none}
.lightbox img{max-width:min(90vw,780px);max-height:76vh;object-fit:contain;border:2px solid var(--coral)}
.lightbox .close{position:absolute;top:1rem;right:1.2rem;background:none;border:1px solid var(--line);color:var(--ink);font-size:28px;width:44px;height:44px;cursor:pointer}
.lb-cap{display:flex;gap:1rem;align-items:center;flex-wrap:wrap;margin-top:1rem;font-size:14px}
.lb-cap span{font:700 12px "Courier New",monospace;color:var(--gold)}
.lb-cap a{font:800 11px "Courier New",monospace;letter-spacing:.08em;text-transform:uppercase;background:var(--coral);color:#1b1214;padding:.5rem .8rem;text-decoration:none}
@media(max-width:900px){
 .disclosure{display:none}
 .hero{grid-template-columns:100%;grid-template-rows:55% 45%;min-height:75vh}
 .hero-photo.main{grid-row:1;grid-column:1}
 .hero-photo.side-a{grid-row:2;grid-column:1}
 .hero-photo.side-b{display:none}
 .hero-copy{left:1rem;bottom:7rem;max-width:calc(100vw - 2rem)}
 .hero-copy .sub{font-size:12.5px}
 .tile{grid-column:span 6!important}
 .gallery-strip{grid-template-columns:repeat(2,1fr)}
 .rules,.about-grid{grid-template-columns:1fr}
 .rail nav a:not(.cta){display:none}
}
@media(max-width:520px){
 .tile{grid-column:span 12!important}
 .rules div{grid-template-columns:1fr;gap:.2rem}
 .ribbon{font-size:9px;gap:.4rem}
}
'''
(ROOT / 'styles.css').write_text(css, encoding='utf-8')

js = r'''(function(){
  const chips=[...document.querySelectorAll('.chip')];
  const tiles=[...document.querySelectorAll('.tile')];
  chips.forEach(c=>c.addEventListener('click',()=>{
    chips.forEach(x=>x.classList.remove('active'));
    c.classList.add('active');
    const f=c.dataset.filter;
    tiles.forEach(t=>{t.hidden = f!=='all' && t.dataset.group!==f;});
  }));
  const find=document.getElementById('find');
  const rows=[...document.querySelectorAll('#catalog li')];
  find.addEventListener('input',()=>{
    const q=find.value.trim().toLowerCase();
    rows.forEach(r=>{r.hidden=!!q && !r.textContent.toLowerCase().includes(q);});
  });
  const lb=document.getElementById('lightbox');
  const lbImg=document.getElementById('lb-img'),lbName=document.getElementById('lb-name'),lbPrice=document.getElementById('lb-price');
  function open(t){
    lbImg.src=t.dataset.img; lbImg.alt=t.dataset.name;
    lbName.textContent=t.dataset.name; lbPrice.textContent=t.dataset.price;
    lb.hidden=false;
  }
  function close(){lb.hidden=true;lbImg.src='';}
  tiles.forEach(t=>{
    t.addEventListener('click',()=>open(t));
    t.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(t);}});
  });
  document.getElementById('close').addEventListener('click',close);
  lb.addEventListener('click',e=>{if(e.target===lb)close();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close();});
})();
'''
(ROOT / 'app.js').write_text(js, encoding='utf-8')
print('built', ROOT / 'index.html')
