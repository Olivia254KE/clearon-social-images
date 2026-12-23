"""Design source of the weekly series samples (owner-approved style, 23 Dec 2026). Run: python3 docs/series/design.py <output folder>.
Copy a layout from here, then change the subject, facts and photo. Rules: CLAUDE.md section 7, "Weekly series"."""
import os,sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,R+"/tools")
from render_kit import *
O=os.path.join(os.path.abspath(sys.argv[1]),'')
CSS="""
.tag{position:absolute;top:56px;right:56px;z-index:20;font-weight:700;font-size:22px;letter-spacing:1.5px;text-transform:uppercase;padding:9px 20px;border:2px solid #fff;border-radius:8px;color:#fff}
.tag.d{border-color:#002244;color:#002244}
.a{position:absolute}.L{left:56px;right:56px}
.t{color:#00b9ab}.td{color:#00857b}.n{color:#002244}
"""
def go(name,body,css='',logo='white',bg='#002244'): render(page(body,CSS+f'body{{background:{bg}}}'+css,logo=logo),O+name+'.jpg')
fade=lambda top,mid=40:f'<div class="a" style="left:0;right:0;top:{top}px;bottom:0;background:linear-gradient(180deg,rgba(0,26,53,0) 0,rgba(0,26,53,.93) {mid}%,#001a35 100%)"></div>'

# 1 ASK
go('1_ask-a-clearing-agent',f'''<img class="bg" style="height:640px" src="{photo_crop('ship-bow-portrait_01',(0,1500,2400,2922))}">{scrim_top(300,.8)}
<div class="tag">Ask a Clearing Agent · No. 1</div>
<div class="a q"><div class="h n" style="font-size:86px">Can clearance start before my ship arrives?</div></div><div class="a tail"></div>
<div class="a L" style="top:798px;display:flex;gap:30px"><div class="h t" style="font-size:80px;line-height:1">Yes,</div><div style="font-size:36px;font-weight:600;line-height:1.35">the preparation can. It saves time and storage charges once your cargo lands.</div></div>
<div class="a L" style="top:955px;font-size:27px;font-weight:600">Have these ready before the vessel docks:</div>
<div class="a L g">'''+''.join(f'<div>{icon("check",30,"#00b9ab",3)}{x}</div>' for x in ['Import Declaration Form','Commercial invoice','Packing list','Certificate of Origin','Export declaration','Permits and certificates'])+'</div>',
'''.q{left:56px;right:56px;top:440px;background:#fff;border-radius:26px;padding:42px 46px 44px}.tail{left:130px;top:702px;border:22px solid transparent;border-top:32px solid #fff}
.g{top:1012px;display:grid;grid-template-columns:1fr 1fr;gap:20px 30px;font-size:29px;font-weight:500}.g div{display:flex;gap:14px;align-items:center}''')

# 2 COST
def prog(i,n=4,c='#002244'): return f'<div class="a L" style="bottom:122px;display:flex;align-items:center;gap:10px">'+''.join(f'<div style="flex:1;height:6px;border-radius:3px;background:{c};opacity:{1 if k<i else .22}"></div>' for k in range(n))+f'<b style="font-size:24px;color:{c};margin-left:14px">{i}/{n}</b></div>'
def mid(n):
    w,h=Image.open(f'{R}/brand/backgrounds/{n}.jpg').size; k=min(h,int(w*160/270)); return (0,(h-k)//2,w,(h+k)//2)
Y,G,C=mid('tyre-warehouse_01'),mid('generator-set_01'),mid('steel-coils_01')
T='<div class="tag d">What will it really cost? · Example</div>'

go('2_real-cost_01',f"""<img class="bg" style="height:660px" src="{photo_crop('furniture-showroom_01',(0,267,1920,1440))}">{scrim_top(330,.88)}<div class="tag">What will it really cost? · Example</div>
<div class="a L" style="top:705px"><div style="font-size:32px;font-weight:600">A 40ft container of hotel furniture. KSh 3.4 million, including freight and insurance.</div><div class="h" style="font-size:104px;margin-top:18px">How much is <span class="t">the tax?</span></div></div>
<div class="a L" style="top:985px;display:flex;align-items:center;gap:24px"><div class="h" style="font-size:72px;background:#fff;color:#002244;border-radius:12px;padding:12px 24px">35%</div><div style="font-size:30px;font-weight:600;line-height:1.35">is the usual import duty on furniture.<br>Then come VAT and two levies.</div></div><div class="a L" style="top:1145px;font-size:28px;font-weight:600">Take a guess, then swipe →</div>"""+prog(1,c='#fff'))
rows=[('Import duty on furniture','35% of 3,400,000',1190000),('VAT','16% of 4,590,000 (3,400,000 + duty)',734400),('Import Declaration Fee','2.5% of 3,400,000',85000),('Railway Development Levy','2% of 3,400,000',68000)]
assert sum(r[2] for r in rows)==2077400 and round(3400000*.35)==1190000 and round(4590000*.16)==734400
go('2_real-cost_02',T+'<div class="a L h n" style="top:225px;font-size:74px">VAT is charged on the duty too</div><div class="a L" style="top:375px">'+''.join(f'<div style="margin-bottom:32px;color:#002244"><div style="display:flex;justify-content:space-between;align-items:flex-end"><div><b style="font-size:34px">{a}</b><div style="font-size:26px;font-weight:500">{b}</div></div><div class="h" style="font-size:50px">{v:,}</div></div><div style="margin-top:10px;height:24px;background:#002244;width:{v/11900:.1f}%"></div></div>' for a,b,v in rows)+'</div><div class="a L n" style="top:1085px;font-size:28px;font-weight:600;line-height:1.4">Amounts in KSh. The 35% is for furniture. Other goods have their own duty rate.</div>'+prog(2),logo='color',bg='#fff')
go('2_real-cost_03',T+"""<div class="a L n" style="top:225px;font-size:36px;font-weight:600">Tax on this container of furniture:</div><div class="a L h n" style="top:285px;font-size:158px"><span style="font-size:70px">KSh</span> 2,077,400</div><div class="a L n" style="top:480px;font-size:36px;font-weight:600;line-height:1.35">For every KSh 100 of goods and freight, about KSh 61 more in duty, VAT and levies.</div>
<div class="a L" style="top:640px;height:210px;display:flex;color:#fff"><div style="flex:3400;background:#002244;padding:30px"><div style="font-size:28px;font-weight:600">Goods, freight, insurance</div><div class="h" style="font-size:66px;margin-top:14px">3,400,000</div></div><div style="flex:2077;background:#2a62d0;padding:30px 24px"><div style="font-size:28px;font-weight:600">Taxes</div><div class="h" style="font-size:66px;margin-top:14px">2,077,400</div></div></div>
<div class="a L n" style="top:890px;display:flex;justify-content:space-between;align-items:center;border-bottom:4px solid #002244;padding-bottom:22px"><b style="font-size:36px">Total so far</b><span class="h" style="font-size:76px">KSh 5,477,400</span></div>
<div class="a L n" style="top:1052px;font-size:30px;font-weight:500;line-height:1.4">Port charges, the clearing agent's fee and transport to your site come on top.</div>"""+prog(3),logo='color',bg='#fff')
B=[('0%','Most tractors, ploughs, harvesters','0'),('10%','Intermediate goods','340,000'),('25%','Most finished goods','850,000'),('35%','Furniture, usually','1,190,000')]
go('2_real-cost_04','<div class="tag">What will it really cost? · Example</div><div class="a L h" style="top:225px;font-size:92px">Different goods, <span class="t">different duty</span></div><div class="a L" style="top:440px;font-size:30px;font-weight:600">Import duty alone on the same KSh 3.4 million:</div><div class="a L" style="top:505px">'+''.join(f'<div class="v"><b>{a}</b><span>{x}</span><i>{v}</i></div>' for a,x,v in B)+f'</div><div class="a L" style="top:1010px;font-size:30px;font-weight:600;line-height:1.35">The product\'s HS code decides the rate. Check yours before you order:</div><div class="a wa" style="left:56px;top:1105px;padding:17px 30px">{icon("message-circle",36,"#fff")}Send your invoice and packing list</div>'+prog(4,c='#fff'),
'.v{display:flex;align-items:center;gap:26px;background:#fff;color:#002244;margin-bottom:14px;border-radius:12px;height:106px;padding:0 30px;font-size:30px;font-weight:600}.v b,.v i{font-family:Anton;font-weight:400;font-style:normal;font-size:52px}.v b{width:120px;color:#00857b}.v i{margin-left:auto;font-size:46px}')

# 3 SPOT
def bl(ans):
    pad=9 if ans else 14
    f=[('Shipper','Example Manufacturing Co., Shanghai'),('Consignee','Example Importers Ltd, Nairobi'),('Port of loading','Shanghai'),('Port of discharge','Mombasa'),('Container','1 x 40ft, sealed'),('Goods','620 cartons, as per invoice'),('Gross weight','14,880 kg')]
    r=''.join(f'<div class="r" style="padding:{pad}px 0"><span>{a}</span><b>{b}</b></div>' for a,b in f)
    if ans: r+='<div class="r x"><span>ACD Reference Code</span><b>ACDKE + digits</b></div>'
    return f'<div class="a doc" style="top:{505 if ans else 520}px"><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:4px solid #002244;padding-bottom:16px"><div class="h" style="font-size:46px">Bill of Lading</div><b style="font-size:24px;letter-spacing:2px">EXAMPLE</b></div>{r}</div>'
D='''.doc{left:92px;right:92px;background:#fff;color:#002244;padding:32px 40px 22px;box-shadow:0 18px 50px rgba(0,0,0,.45)}.r{display:flex;justify-content:space-between;font-size:28px;padding:14px 0;border-bottom:1px solid #c9d1db}.r span{font-weight:500}.r:last-child{border:0}.x{border:4px solid #2a62d0!important;margin:8px -20px 6px;padding:12px 16px;color:#1d4fb0}'''
go('3_spot-the-mistake_1_challenge',f'<img class="bg" src="{photo_crop("container-canyon_01",(560,0,1840,1600))}"><div class="a" style="inset:0;background:rgba(0,26,53,.8)"></div><div class="tag">Spot the mistake</div><div class="a L h" style="top:225px;font-size:90px">This container will not be loaded. <span class="t">Why?</span></div><div class="a L" style="top:440px;font-size:30px;font-weight:600">One thing is missing from this Bill of Lading.</div>'+bl(0)+'<div class="a L" style="top:1165px;font-size:32px;font-weight:600;text-align:center">Can you see it? The answer is here tomorrow.</div>',D)
go('3_spot-the-mistake_2_answer',f'<div class="tag d">Spot the mistake · Answer</div><div class="a L h n" style="top:225px;font-size:88px">No ACD code, no loading</div><div class="a L n" style="top:345px;font-size:30px;font-weight:500;line-height:1.4">Since 1 September 2026, shipping lines must check the Advance Cargo Declaration code before a container for Kenya is loaded.</div>'+bl(1).replace('470px','470px')+'<div class="a L n" style="top:1145px;font-size:28px;font-weight:600;line-height:1.4">It is arranged at origin, before loading. Ask your supplier or forwarder who is getting it.</div>',D+'.doc{box-shadow:0 10px 34px rgba(0,34,68,.22)}',logo='color',bg='#f5f1ea')

# 4 CONTAINER
def route(i,c='#fff'):
    st=['Order','Factory','Loading','At sea','Mombasa','Your site']
    return f'<div class="a L" style="top:1125px;display:flex;justify-content:space-between">'+''.join(f'<div style="width:150px;text-align:center;color:{c};font-size:24px;font-weight:{700 if k==i else 500}"><div style="width:26px;height:26px;border-radius:50%;margin:0 auto 10px;border:4px solid {c};background:{"#00b9ab" if k==i else "transparent"}"></div>{s}</div>' for k,s in enumerate(st))+'</div>'
K='<div class="tag{}">Follow the Container · Example</div>'
go('4_follow-the-container_ep1_01',f'<img class="bg" src="{photo_crop("container-trailer-sky_01",(1152,0,2400,1560))}">{scrim_top(330,.85)}{fade(480,38)}'+K.format('')+'<div class="a L" style="top:760px"><div style="font-size:32px;font-weight:700">Episode 1 of 6</div><div class="h" style="font-size:112px;margin-top:12px">One container.<br><span class="t">Every decision.</span></div><div style="font-size:31px;font-weight:600;margin-top:18px">Factory in China to a site in Kenya. Swipe →</div></div>'+route(0))
def term(n,h,g,bg,fg,ic):
    return f'<div style="flex:1;background:{bg};color:{fg};padding:34px 32px;border-radius:16px"><div class="h" style="font-size:96px">{n}</div><div style="font-size:28px;font-weight:600;line-height:1.35;min-height:114px;margin-top:6px">{h}</div>'+''.join(f'<div style="display:flex;gap:14px;align-items:center;font-size:27px;font-weight:500;margin-top:20px">{icon(ic,28,fg,2.5)}{x}</div>' for x in g)+'</div>'
S4=['Factory pickup','Truck to the port','Export clearance','Loading on board']
go('4_follow-the-container_ep1_02',K.format(' d')+'<div class="a L h n" style="top:225px;font-size:76px">One supplier, two prices</div><div class="a L n" style="top:322px;font-size:30px;font-weight:500">Same goods, same 40ft container. The EXW price looks lower.</div><div class="a L" style="top:395px;display:flex;gap:28px">'+term('EXW','You arrange everything from the factory gate:',S4,'#002244','#fff','user')+term('FOB','The supplier handles this before the ship sails:',S4,'#fff','#002244','factory')+'</div><div class="a L n" style="top:985px;font-size:30px;font-weight:600;line-height:1.4">Either way, ocean freight, insurance, Kenyan clearance and duty are yours.</div>'+route(0,'#002244'),logo='color',bg='#f5f1ea')
go('4_follow-the-container_ep1_03',f'<img class="bg" style="height:520px" src="{photo_crop("factory-assembly-line_01",(0,300,2135,1328))}">{scrim_top(330,.85)}'+K.format('')+'<div class="a L h" style="top:560px;font-size:96px">This importer <span class="t">takes FOB</span></div><div class="a L" style="top:690px;font-size:31px;font-weight:500;line-height:1.45">One factory that exports often, so the supplier gets the goods to the port, clears them for export and loads them.<br><b>Buying from several factories?</b> EXW can suit you better.</div><div class="a L" style="top:940px;border-left:6px solid #00b9ab;padding-left:26px;font-size:29px;font-weight:500;line-height:1.4"><b>Next Monday: Factory.</b> The goods are ready, but one paper is not. Follow us for episode 2.</div>'+route(0))
