#!/usr/bin/env python3
"""Writes /workspace/personal/dvz_sources/passages.json (DVŽ 2, 2026/27) from the PDFs' contents (hand-transcribed)."""
import json, pathlib
SRC = pathlib.Path('/workspace/personal/dvz_sources')
G4 = "Tu bom prosil/a za notranje spoznanje Gospoda, ki se je zame učlovečil (te zadnje besede v vsaki kontemplaciji prilagodim glede na odlomek), da bi ga vedno bolj ljubil/a in hodil/a za njim."
sessions = [
 dict(id='dvz2-1', label='DVŽ 2 - 1', email_date='2026-10-16T08:02+02:00', email_subject='DVŽ 1', meeting='2026-10-15',
      pdf='2026-10-16_DVZ2-01.pdf', pdf_original='DVŽ - 1 (2. teden).pdf',
      grace='Da bi ponovno okušal/a odrešenjsko veselje, da bi znova ganjeno in hvaležno strmel/a nad usmiljeno Božjo ljubeznijo do ljudi, do nas, do mene ... Prosim za poživitev zavesti, da sem dragocen/a, ljubljen/a …',
      structure='Vsak dan pol ure molitve ob predlaganih odlomkih; »kot ponavadi ni treba vzeti vsega«. PDF ne določa razporeda po dnevih. Vstop: eksamen (obnovitev temelja, pregled dneva z Gospodovim pogledom).',
      passages=[('ps-121','Ps 121','Psalm 121 (Psalmi 121, 126, 131)',None),
                ('ps-126','Ps 126','Psalm 126 (Psalmi 121, 126, 131)',None),
                ('ps-131','Ps 131','Psalm 131 (Psalmi 121, 126, 131)',None),
                ('ef-1-3-14','Ef 1,3-14','Duhovni blagoslov v Kristusu',None),
                ('ef-3-14-21','Ef 3,14-21','Spoznajte Kristusovo ljubezen',None),
                ('flp-3-7-16','Flp 3,7-16','„Za izgubo imam vse zaradi vzvišenosti spoznanja Kristusa Jezusa, mojega Gospoda.“',None),
                ('kol-1-9-23','Kol 1,9-23','Kristusova oseba in delo',None)]),
 dict(id='dvz2-2', label='DVŽ 2 - 2', email_date='2026-10-29T19:36+01:00', email_subject='DVŽ gradivo 2', meeting='2026-10-29',
      pdf='2026-10-29_DVZ2-02.pdf', pdf_original='DVŽ - 2 (2. teden).pdf',
      grace=['Podobno kot zgoraj v kontemplaciji večnega Kralja.', 'Tu bom prosil našega Gospoda za milost, da ne bi bil gluh na njegov klic, temveč hiter in prizadeven, da izpolnim njegovo najsvetejšo voljo.'],
      structure='Najprej vaja »Poziv zemeljskega kralja … večnega Kralja« (Dv 91-98), »to vajo naredite 2-3x, osredotočeni bolj na 2. del«; nato Božja beseda. Razporeda po dnevih PDF ne navaja.',
      passages=[('iz-6-1-8','Iz 6,1-8','Bog pokliče Izaija za preroka',None),
                ('lk-9-57-62','Lk 9,57-62','Rad bi hodil za Jezusom',None),
                ('lk-14-25-33','Lk 14,25-33','Odpoved vsemu',None)]),
 dict(id='dvz2-3', label='DVŽ 2 - 3', email_date='2026-11-12T18:42+01:00', email_subject='DVŽ gradivo 3', meeting='2026-11-12',
      pdf='2026-11-12_DVZ2-03.pdf', pdf_original='DVŽ - 3 (2. teden).pdf', grace=None,
      structure='Uvod: metoda kontemplacije (priprava, vstop, glavna prošnja, središče: gledam osebe, poslušam, kaj govorijo, opazujem, kaj delajo; pogovor; refleksija). Ponavljanje: »ustavim se tam, kjer sem v prejšnji vaji čutil/a večje duhovno okušanje« (Dv 2). Vsak odlomek ima svojo prošnjo.',
      passages=[('mt-1-1-17','Mt 1,1-17','Rodovnik Jezusa Kristusa','Bodite pozorni na to, v kakšno človeško družino prihaja Božji Sin. Kdo so njegovi predniki? Prihaja tudi v moj osebni rodovnik, v mojo družino …', 'Prosim za veselje in hvaležnost, ker Bog želi priti in prebivati med nami.'),
                ('lk-1-5-25','Lk 1,5-25','Napoved rojstva Janeza Krstnika','Zaharija in Elizabeta, njuno življenje … Napoved rojstva, Zaharijeva nevera … Ozračje čudenja, presenečenja …', 'Prosim za milost čudenja, veselja ob gledanju, kako Bog preseneča ...'),
                ('lk-1-26-38','Lk 1,26-38','Napoved Jezusovega rojstva','Tri Božje osebe so zrle na ves zemeljski krog, poln ljudi … Sveta Trojica se odloči, da druga oseba postane človek, da reši človeški rod in razodene Očetovo ljubezen vsem; in tako, ko je prišla polnost časov, je Bog poslal angela Gabrijela k Mariji v Nazaret …', 'Tu bom prosil za notranje spoznanje Gospoda, ki se je zame (iz ljubezni do mene) učlovečil, da bi ga bolj ljubil/a in hodil/a za njim (Dv 104).')]),
 dict(id='dvz2-4', label='DVŽ 2 - 4', email_date='2026-11-26T21:55+01:00', email_subject='DVŽ 2 - gradivo 4', meeting='2026-11-26',
      pdf='2026-11-26_DVZ2-04.pdf', pdf_original='DVŽ - 4 (2. teden).pdf', grace=G4,
      structure='Uvod »Navaditi se na majhnost« (Jožef, majhnost Boga). Tri odlomki za kontemplacijo; razporeda po dnevih PDF ne navaja.',
      passages=[('iz-7-10-14','Iz 7,10-14','Bog napoved rojstvo Emanuela','Kralj Ahaz v trenutku vojne nevarnosti in negotove prihodnosti ne zaupa ...'),
                ('mt-1-18-25','Mt 1,18-25','Angel razodene Jožefu skrivnost učlovečenja',None),
                ('lk-1-39-45','Lk 1,39-45','Marija obišče Elizabeto','Moč pozdrava … Delovanje Svetega Duha, veselje …')]),
 dict(id='dvz2-5', label='DVŽ 2 - 5', email_date='2026-12-10T22:10+01:00', email_subject='DVŽ gradivo 5', meeting='2026-12-10',
      pdf='2026-12-10_DVZ2-05.pdf', pdf_original='DVŽ - 5 (2. teden).pdf',
      grace='Prosim za vedno večje hrepenenje po Gospodu, ki prihaja, ki hrepeni po nas, ki je blizu … (prošnjo prilagodim glede na odlomek).',
      structure='Uvod: pravila za razločevanje duhov za drugi teden (Dv 329-331). Naslednje srečanje: sreda, 23. december ob 17h.',
      passages=[('lk-1-46-56','Lk 1,46-56','Marijina hvalnica','Hvalnica Bogu, ki dela velike reči... Bog obrača človeška merila... Bog je zvest svojim obljubam...'),
                ('iz-11-1-9','Iz 11,1-9',None,None),
                ('lk-1-57-66','Lk 1,57-66','Rojstvo Janeza Krstnika','(lahko tudi Zaharijeva hvalnica, vv. 67-79)')]),
]
out = []
for s in sessions:
    for i, tup in enumerate(s['passages']):
        pid, ref, title, note = tup[:4]; own = tup[4] if len(tup) > 4 else None
        out.append(dict(id=pid, session=s['id'], dvz=s['label'], order_in_session=i + 1,
                        email_date=s['email_date'], email_subject=s['email_subject'], email_from='janez.poljansek@rkc.si',
                        meeting_date=s['meeting'], pdf=s['pdf'], pdf_original_name=s['pdf_original'],
                        reference=ref, title=title, leader_note=note, grace=([own] if own else (s['grace'] if isinstance(s['grace'], list) or s['grace'] is None else [s['grace']])), structure_note=s['structure'],
                        text_file=f'texts/{pid}.txt', text_source='SSP, biblija.net (read 11 Dec 2026)'))
(SRC / 'passages.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
(SRC / 'sessions.json').write_text(json.dumps([{k: v for k, v in s.items() if k != 'passages'} | {'passage_ids': [p[0] for p in s['passages']]} for s in sessions], ensure_ascii=False, indent=1))
SITE_SRC = pathlib.Path('/workspace/personal/dvz_site/src/sources')
(SITE_SRC / 'texts').mkdir(parents=True, exist_ok=True)
for f in ('passages.json', 'sessions.json'): (SITE_SRC / f).write_text((SRC / f).read_text())
for t in (SRC / 'texts').glob('*.txt'): (SITE_SRC / 'texts' / t.name).write_text(t.read_text())
print(len(out), 'passages')
