"""Create original vector covers: illustrative, not photographs or test results."""
from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET
A=Path(__file__).resolve().parents[1]/"assets"
A.mkdir(exist_ok=True)
def save(name,svg):
    ET.fromstring(svg)
    (A/name).write_text(svg,encoding="utf-8")
def cover(name,title,subtitle,color,body):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="700" height="330" role="img" aria-label="{escape(title)} illustration">
    <defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="#55707D" fill="none" opacity=".16"/></pattern></defs>
    <rect width="700" height="330" rx="15" fill="#101B27"/><rect x="1" y="1" width="698" height="328" rx="14" fill="url(#grid)" stroke="#344757"/>
    <rect x="21" y="21" width="9" height="21" rx="3" fill="{color}"/><text x="44" y="38" fill="#A9BEC8" font-family="Arial,sans-serif" font-size="14" letter-spacing="2">ENGINEERING NOTEBOOK / PROJECT</text>
    {body}
    <rect x="0" y="261" width="700" height="69" rx="13" fill="#0C151E"/><text x="25" y="290" font-family="Arial,sans-serif" font-weight="bold" font-size="24" fill="#EDF5F7">{escape(title)}</text>
    <text x="25" y="313" font-family="Arial,sans-serif" font-size="14" fill="{color}">{escape(subtitle)}</text>
    <text x="675" y="313" font-family="Arial,sans-serif" font-size="11" text-anchor="end" fill="#718591">ILLUSTRATION</text>
    </svg>'''
    save(name,svg)
wheels="".join(f'<rect x="{x}" y="{y}" width="53" height="77" rx="13" fill="#1A2631" stroke="#617381" stroke-width="2"/><path d="M{x+8} {y+15}h37m-37 12h37m-37 12h37m-37 12h37m-37 12h37" stroke="#344654" stroke-width="3"/>' for x in [194,451] for y in [72,168])
cover("polaris-cover.svg","POLARIS / 4WD rover","Arduino • IMU • PID control","#75D5C0",f'''<g>
{wheels}<rect x="240" y="64" width="217" height="182" rx="30" fill="#2F454D" stroke="#709B99" stroke-width="3"/>
<rect x="262" y="84" width="173" height="144" rx="17" fill="#182E37" stroke="#557B82"/>
<rect x="278" y="98" width="96" height="70" rx="8" fill="#27695E" stroke="#85D4C7"/><rect x="306" y="117" width="39" height="33" rx="4" fill="#0F1C24"/><text x="326" y="160" font-size="12" font-family="Arial" fill="#C3F0E7" text-anchor="middle">MCU</text>
<rect x="387" y="119" width="33" height="50" rx="6" fill="#2D566B" stroke="#88B8D1"/><text x="403" y="183" font-family="Arial" fill="#B9D1DD" font-size="11" text-anchor="middle">IMU</text>
<path d="M277 190H419M278 190V205H420M326 168V190M402 169V205" fill="none" stroke="#75D5C0" stroke-width="2" stroke-dasharray="5 4"><animate attributeName="stroke-dashoffset" from="0" to="-18" dur="1.6s" repeatCount="indefinite"/></path>
<path d="M348 64V50M348 50l-8 11m8-11 8 11" fill="none" stroke="#82DCC8" stroke-width="2"/>
<path d="M100 190V110H176M524 112H599V190" stroke="#5D7985" stroke-width="2" fill="none" stroke-dasharray="6 5"/>
<text x="100" y="207" fill="#94ADB9" font-size="12" font-family="Arial">Sensor feedback</text><text x="598" y="207" text-anchor="end" fill="#94ADB9" font-size="12" font-family="Arial">Motor commands</text></g>''')
cover("parking-cover.svg","Smart parking barrier","Embedded C++ • State machine • Sensors","#8FB9E3",'''<path d="M90 223H620" stroke="#4B6373" stroke-width="4"/><path d="M113 205H602" stroke="#61798C" stroke-dasharray="16 16" stroke-width="3"/>
<rect x="461" y="136" width="64" height="83" rx="8" fill="#2F4558" stroke="#A1C9E5" stroke-width="2"/><circle cx="494" cy="165" r="7" fill="#77D8AC"><animate attributeName="opacity" values="1;.45;1" dur="2.4s" repeatCount="indefinite"/></circle><circle cx="490" cy="135" r="12" fill="#516C7E" stroke="#ABC0D0"/>
<g transform="rotate(0 490 135)"><rect x="297" y="126" width="196" height="18" rx="5" fill="#D2DFE7"/><path d="M319 126v18m46-18v18m46-18v18m46-18v18" stroke="#D07264" stroke-width="24"/><animateTransform attributeName="transform" type="rotate" values="0 490 135;28 490 135;28 490 135;0 490 135;0 490 135" keyTimes="0;.28;.60;.86;1" dur="8s" repeatCount="indefinite"/></g>
<path d="M137 180l25-51h128l38 51v34H130z" fill="#35566A" stroke="#91B9D2" stroke-width="2"/><path d="M170 141h108l23 38H149z" fill="#142A3A"/><circle cx="173" cy="214" r="19" fill="#101A24" stroke="#778FA0" stroke-width="3"/><circle cx="286" cy="214" r="19" fill="#101A24" stroke="#778FA0" stroke-width="3"/>
<path d="M454 154Q400 114 345 155M449 173Q400 134 351 173M443 190Q400 161 358 190" stroke="#8FB9E3" stroke-width="2" fill="none" opacity=".75"/><text x="544" y="159" font-family="Arial" fill="#9EB7C7" font-size="12">Barrier</text><text x="544" y="177" font-family="Arial" fill="#9EB7C7" font-size="12">controller</text>''')
cover("mosfet-cover.svg","Reverse-polarity protection","MOSFET • LTspice • Lab measurement","#F0BE80",'''<g stroke="#78A1AF" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<circle cx="148" cy="160" r="33"/><path d="M148 127V85H301M148 193V229H553V205M301 85V118M301 202V229M553 85V115M553 204V229"/><path d="M301 119v83M268 139v42M268 160H224v69M301 85H553"/><path d="M553 115l-14 13 28 14-28 14 28 14-28 14 14 20"/>
<path d="M277 160h23m-10-7 10 7-10 7" stroke="#F0BE80"/><path d="M139 152h18m-9-9v18M140 177h16" stroke="#F0BE80"/></g>
<g fill="#9EB8C3" font-size="13" font-family="Arial"><text x="99" y="107">DC input</text><text x="275" y="104">MOSFET</text><text x="568" y="163">Load</text><text x="219" y="247">Protection topology / conceptual</text></g>
<path d="M326 85H553" stroke="#F0BE80" stroke-width="3" stroke-dasharray="6 10"><animate attributeName="stroke-dashoffset" from="0" to="-32" dur="2s" repeatCount="indefinite"/></path>''')
cover("dice-cover.svg","Digital dice","555 timer • CD4017 counter • LED outputs","#D5BCF0",'''<g font-family="Arial,sans-serif">
<rect x="131" y="104" width="130" height="83" rx="10" stroke="#91A9BD" stroke-width="2" fill="#273B4B"/><text x="196" y="147" fill="#E4EDF4" text-anchor="middle" font-size="25" font-weight="bold">555</text><text x="196" y="169" fill="#A3B4C0" text-anchor="middle" font-size="13">Clock</text>
<rect x="316" y="104" width="130" height="83" rx="10" stroke="#91A9BD" stroke-width="2" fill="#273B4B"/><text x="381" y="147" fill="#E4EDF4" text-anchor="middle" font-size="24" font-weight="bold">4017</text><text x="381" y="169" fill="#A3B4C0" text-anchor="middle" font-size="13">Counter</text>
<path d="M261 144h13v-14h13v28h13v-14h16" fill="none" stroke="#D5BCF0" stroke-width="3"/>
<path d="M446 115h39v98M485 129h27M485 171h27M485 213h27" fill="none" stroke="#798B9D" stroke-width="2"/>
<rect x="508" y="83" width="122" height="145" rx="15" fill="#101D27" stroke="#657A8C"/>
'''+"".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#D5BCF0" opacity=".22"><animate attributeName="opacity" values=".22;1;.22;.22;.22;.22;.22" dur="4.8s" begin="{i*.8}s" repeatCount="indefinite"/></circle>' for i,(x,y) in enumerate([(542,111),(597,111),(542,154),(597,154),(542,197),(597,197)]))+'''<text x="142" y="212" font-size="13" fill="#9FB5C1">Pulse generation</text><text x="331" y="212" font-size="13" fill="#9FB5C1">Sequential outputs</text></g>''')
# Decorative, animated hardware companion in place of an unrelated mascot.
save("rover-lab.svg",'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 270" width="1000" height="270" role="img" aria-label="Animated illustrative rover moving across a circuit-board lab">
<defs><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" stroke="#3B6572" stroke-opacity=".22" fill="none"/></pattern></defs>
<rect width="1000" height="270" rx="16" fill="#101B25"/><rect x="1" y="1" width="998" height="268" rx="15" fill="url(#grid)" stroke="#344653"/>
<g font-family="Arial,sans-serif"><text x="30" y="39" fill="#E4EEF2" font-weight="bold" font-size="22">The hardware lab</text><text x="30" y="63" fill="#95ACB8" font-size="13">A tiny rover, a feedback loop and a lot to learn.</text></g>
<path d="M85 182H915M85 218H915" stroke="#406775" stroke-width="2"/><path d="M105 200H895" stroke="#85B9B6" stroke-opacity=".6" stroke-dasharray="11 14" stroke-width="3"/>
<g fill="#253E4D" stroke="#4D7B88"><rect x="61" y="120" width="63" height="44" rx="5"/><rect x="872" y="120" width="64" height="44" rx="5"/><path d="M93 164v18M904 164v18" fill="none"/></g>
<g font-family="Consolas,monospace" font-size="13" fill="#85BFB9"><text x="92" y="110" text-anchor="middle">START</text><text x="904" y="110" text-anchor="middle">BUILD</text></g>
<g transform="translate(145 0)">
<g transform="translate(0 0)"><rect x="0" y="135" width="145" height="68" rx="23" fill="#355A65" stroke="#8FC5C6" stroke-width="2"/><rect x="37" y="113" width="70" height="32" rx="8" fill="#203B47" stroke="#8FC5C6"/><rect x="50" y="120" width="45" height="13" rx="3" fill="#78CABA"/><circle cx="116" cy="160" r="6" fill="#F2CD7E"><animate attributeName="opacity" values=".35;1;.35" dur="1.8s" repeatCount="indefinite"/></circle>
<g stroke="#456575" fill="#0A141E" stroke-width="3"><circle cx="28" cy="202" r="20"/><circle cx="116" cy="202" r="20"/></g>
<g stroke="#A1C0CB" stroke-width="3"><g><path d="M28 188v28m-14-14h28"/><animateTransform attributeName="transform" type="rotate" from="0 28 202" to="360 28 202" dur="2.4s" repeatCount="indefinite"/></g><g><path d="M116 188v28m-14-14h28"/><animateTransform attributeName="transform" type="rotate" from="0 116 202" to="360 116 202" dur="2.4s" repeatCount="indefinite"/></g></g>
<path d="M72 113V92h20M92 92l6 6" fill="none" stroke="#9CDCDB" stroke-width="2"/><circle cx="99" cy="98" r="3" fill="#9CDCDB"/>
<animateTransform attributeName="transform" type="translate" values="0 0;565 0;565 0;0 0;0 0" keyTimes="0;.42;.5;.93;1" dur="13s" repeatCount="indefinite"/></g></g>
<text x="30" y="251" font-family="Consolas,monospace" font-size="12" fill="#8199A7">ILLUSTRATIVE ANIMATION / NOT A TEST RESULT</text>
<text x="970" y="251" text-anchor="end" font-family="Consolas,monospace" font-size="12" fill="#82C7B8">LEARN • BUILD • DEBUG • REPEAT</text></svg>''')
# Add decorative bitmap lettering to the existing custom avatar banner.
p=A/"embedded-banner.svg"
text=p.read_text(encoding="utf-8")
glyphs={
"S":["11111","10000","10000","11111","00001","00001","11111"],
"H":["10001","10001","10001","11111","10001","10001","10001"],
"A":["01110","10001","10001","11111","10001","10001","10001"],
"K":["10001","10010","10100","11000","10100","10010","10001"],
"E":["11111","10000","10000","11110","10000","10000","11111"],
"L":["10000","10000","10000","10000","10000","10000","11111"]}
grid=['<g aria-label="SHAKEEL decorative pixel lettering">']
for i,letter in enumerate("SHAKEEL"):
    for y,line in enumerate(glyphs[letter]):
        for x,ch in enumerate(line):
            fill=("#77BFB7","#A3E3D1","#68A6A4")[(i+x+y)%3] if ch=="1" else "#22343D"
            grid.append(f'<rect x="{62+i*74+x*12}" y="{75+y*9}" width="9.5" height="7" rx="1.3" fill="{fill}"/>')
grid.append('<text x="607" y="126" font-family="Arial,Helvetica,sans-serif" font-size="18" letter-spacing="1.2" fill="#C6D6DC">AHAMED A</text></g>')
needle='<text x="59" y="121" font-size="57" font-weight="700" fill="#F0F4F6">Shakeel Ahamed A</text>'
if needle in text: save("embedded-banner.svg",text.replace(needle,"".join(grid)))
print("Validated all vector artwork.")
