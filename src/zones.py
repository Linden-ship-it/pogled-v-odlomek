#!/usr/bin/env python3
"""Hand-tagged manifest zones (percent of the 1280x720 image) -> /workspace/personal/dvz_site/manifest.json."""
import json, pathlib
def Z(x, y, w, h, a=None):
    d = dict(x=x, y=y, w=w, h=h)
    if a: d['anchor'] = a
    return d
IMG = {
 'ps-121': dict(alt='Romar na stari poti, ki se iz Jerihe vzpenja skozi golo Judejsko puščavo, dviga oči h goram; daleč na grebenu obzidje Jeruzalema', subject=Z(40,33,18,60), faces=Z(45,34,8,9), keep=[Z(58,18,22,8)], quiet=[Z(0,0,38,48,'tl'), Z(0,72,40,28,'bl'), Z(60,62,40,38,'br')]),
 'ps-126': dict(alt='Vesele družine se vračajo domov skozi Negev, mož nosi snop ječmena, potok v suhi strugi spet teče', subject=Z(27,20,70,80), faces=Z(28,22,66,42), keep=[], quiet=[Z(0,0,45,32,'tl'), Z(0,45,24,55,'bl')]),
 'ps-131': dict(alt='Mati na rogoznici na dvorišču, odstavljeni otrok mirno počiva v njenem naročju', subject=Z(27,22,42,76), faces=Z(43,26,18,32), keep=[], quiet=[Z(0,0,38,50,'tl'), Z(0,0,48,22,'tl')]),
 'ef-1-3-14': dict(alt='Hišna skupnost na dvorišču posluša branje pisma, zlata svetloba pada nanje', subject=Z(30,18,45,80), faces=Z(40,18,30,22), keep=[], quiet=[Z(0,0,46,40,'tl')]),
 'ef-3-14-21': dict(alt='Pavel kleči v molitvi v preprosti sobi, skozi odprtino se razpira širno nebo v mraku', subject=Z(29,21,28,70), faces=Z(36,22,10,15), keep=[], quiet=[Z(53,0,47,32,'tr'), Z(0,0,30,50,'tl'), Z(56,78,44,22,'br')]),
 'flp-3-7-16': dict(alt='Mož teče po rimski cesti čez ravnino pri Filipih proti vzhajajočemu soncu, za seboj pušča plašč, usnjeno mošnjo in zvitke', subject=Z(32,10,32,84), faces=Z(52,12,10,13), keep=[Z(0,68,32,30)], quiet=[Z(0,0,32,36,'tl'), Z(62,58,38,42,'br')]),
 'kol-1-9-23': dict(alt='Skupnost v Kolosah pod figovcem posluša branje pisma, za njimi široka dolina reke Likos in beli skalni pragovi Hierapolisa', subject=Z(52,22,20,76), faces=Z(44,22,36,32), keep=[], quiet=[Z(0,0,46,40,'tl')]),
 'iz-6-1-8': dict(alt='Izaija kleči v svetišču, polnem kadila; seraf s šestimi krili (z dvema si zakriva obraz, z dvema noge, z dvema leti) se z žarečim ogljem v kleščah dotakne njegovih ustnic', subject=Z(30,45,30,55), faces=Z(38,46,9,14), keep=[Z(39,5,43,78), Z(65,82,22,18)], quiet=[Z(0,0,36,46,'tl'), Z(0,60,28,40,'bl')]),
 'lk-9-57-62': dict(alt='Jezus hodi po poti skozi suhe, zlatorjave samarijske griče ob koncu pomladi proti Jeruzalemu in se obrne k mladeniču ob sebi; v daljavi orač z volom gleda nazaj, v skalah lisica in gnezdo', subject=Z(10,25,45,75), faces=Z(14,26,35,16), keep=[Z(58,35,17,17), Z(66,82,6,7), Z(64,66,7,6)], quiet=[Z(0,0,48,30,'tl'), Z(72,55,28,45,'br')]),
 'lk-14-25-33': dict(alt='Jezus se na poti po suhi Jordanski dolini obrne k veliki množici, ki gre za njim; ob reki tamariske, na griču začet, nedokončan stolp z odrom', subject=Z(33,15,62,85), faces=Z(40,18,52,45), keep=[Z(72,10,16,22)], quiet=[Z(0,0,40,42,'tl'), Z(0,60,30,40,'bl')]),
 'mt-1-1-17': dict(alt='Jožef drži novorojenega Jezusa, Marija se sklanja k njemu; za njima po poti iz desne prihajajo predniki: spredaj kralj David s harfo in Batšeba, za njima v parih Boaz in Ruta, Salmon in Rahaba, Juda in Tamara, in dalje nazaj Abraham in Sara; rodovi se izgubljajo v zlati daljavi', subject=Z(18,12,52,88), faces=Z(38,12,26,38), keep=[Z(62,15,36,45)], quiet=[Z(0,0,20,40,'tl'), Z(0,55,16,45,'bl')]),
 'lk-1-5-25': dict(alt='Zaharija se v svetišču ob kadilnem oltarju prestraši, angel Gabriel ga mirno nagovori; skozi vrata moli ljudstvo', subject=Z(26,6,74,94), faces=Z(29,7,54,34), keep=[Z(42,66,31,34), Z(0,48,11,42), Z(12,44,8,28)], quiet=[Z(0,0,27,44,'tl'), Z(38,0,30,30,'tl')]),
 'lk-1-26-38': dict(alt='Marija kleči na rogoznici z vretenom in košaro volne, angel Gabriel ji spregovori v preprosti hiši v Nazaretu; skozi okno zeleni galilejski griči in široka Jezreelska ravnina z goro Tabor', subject=Z(32,4,68,96), faces=Z(48,4,34,52), keep=[], quiet=[Z(0,0,37,62,'tl'), Z(0,62,22,38,'bl')]),
 'iz-7-10-14': dict(alt='Izaija ob vodovodu pred Jeruzalemom ponuja kralju Ahazu znamenje, kralj prekriža roke; za njimi obzidano mesto s templjem nad dolino Kidron, levo Oljska gora, v daljavi puščava; na nebu bled odsev mlade matere z otrokom', subject=Z(39,36,61,64), faces=Z(41,36,57,20), keep=[Z(61,1,18,30)], quiet=[Z(0,0,58,38,'tl'), Z(0,40,38,60,'bl')]),
 'mt-1-18-25': dict(alt='Jožef spi na rogoznici, v sanjah mu angel spregovori; ob zori pri vratih sprejme Marijo; skozi dvorišče pogled z nazareškega grebena na Jezreelsko ravnino in goro Tabor', subject=Z(57,15,37,85), faces=Z(64,17,25,24), keep=[Z(26,6,24,70), Z(5,54,45,46)], quiet=[Z(0,0,26,52,'tl'), Z(50,0,25,22,'tl')]),
 'lk-1-39-45': dict(alt='Marija prihaja po stezi skozi zeleno dolino Ajn Karema, mimo studenca in cipres, in objame Elizabeto pred hišo', subject=Z(56,16,36,84), faces=Z(62,17,22,22), keep=[Z(22,54,12,32), Z(39,49,14,36)], quiet=[Z(0,0,30,52,'tl'), Z(0,0,54,19,'tl'), Z(27,40,27,30,'tl'), Z(0,80,46,20,'br')]),
 'lk-1-46-56': dict(alt='Marija z dvignjenimi rokami poje hvalnico, Elizabeta sedi ob njej, Zaharija gleda z vrat; za njimi se ozka zelena dolina Ajn Karema s cipresami izgublja v večernem mraku', subject=Z(36,17,56,83), faces=Z(47,17,42,28), keep=[Z(5,30,20,25)], quiet=[Z(0,0,30,40,'tl'), Z(0,0,50,18,'tl'), Z(0,75,34,25,'bl')]),
 'iz-11-1-9': dict(alt='Iz štora požene zelena mladika; deček vodi leva, volk leži z jagnjetom', subject=Z(38,8,30,75), faces=Z(53,9,10,14), keep=[Z(38,38,20,45), Z(16,44,26,28)], quiet=[Z(0,0,36,42,'tl'), Z(0,72,30,28,'bl')]),
 'lk-1-57-66': dict(alt='Zaharija z deščico v roki dviga obraz in hvali Boga, Elizabeta drži novorojenega Janeza, sosedje strmijo; na dvorišču trta in figa, čez zid strmo pobočje s cipresami v zgodnjem poletju', subject=Z(33,10,67,90), faces=Z(42,12,58,45), keep=[Z(37,53,13,18)], quiet=[Z(0,0,32,60,'tl'), Z(0,62,32,38,'bl')]),
}
REGEN = {'iz-6-1-8', 'kol-1-9-23', 'flp-3-7-16', 'lk-9-57-62', 'mt-1-18-25', 'lk-1-26-38', 'lk-1-57-66', 'ef-3-14-21', 'lk-1-5-25'}
STATUS = {k: 'regenerated 11 Dec 2026 under Florian\'s decision method; original in img/originals/, see DECISIONS.md' for k in REGEN}
for _k in ['iz-6-1-8', 'iz-7-10-14', 'lk-1-26-38', 'lk-1-5-25', 'lk-1-57-66', 'lk-14-25-33', 'lk-9-57-62', 'mt-1-1-17', 'mt-1-18-25']:
    STATUS[_k] = "regenerated 11 Dec 2026 (batch 2) under Florian's decision method; previous version in img/originals/<id>_pre-batch2_2026-12-11.jpg, see DECISIONS.md"
STATUS['lk-1-46-56'] = 'local edit 11 Dec 2026 (large gecko replaced by wall, tiny faint gecko); original in img/originals/'
STATUS['lk-1-39-45'] = 'rev3_animals_r2 (smaller hyrax and gecko) 11 Dec 2026; previous authorized merge rev2 in img/originals/'
for _k in ["iz-6-1-8", "iz-7-10-14", "mt-1-18-25", "lk-1-39-45", "lk-1-26-38", "lk-1-46-56", "lk-1-57-66", "lk-9-57-62", "lk-14-25-33", "ps-121", "ps-126", "flp-3-7-16", "mt-1-1-17"]:
    STATUS[_k] = 'batch 3, 11 Dec 2026: background replaced around the unchanged original figures (pixel composite); previous version in img/originals/<id>_pre-batch3_2026-12-11.jpg, see DECISIONS.md C-series'
STATUS['iz-6-1-8'] = 'batch 3, 11 Dec 2026: new six-winged seraph composited next to the unchanged original Isaiah; previous version in img/originals/iz-6-1-8_pre-batch3_2026-12-11.jpg, see DECISIONS.md C-series'
for _k, _t in {'ps-126': 'whole scene regenerated from scratch with one detailed prompt + current picture as reference (new method, 1 try); sheaf, hand and neck complete', 'lk-9-57-62': 'whole scene regenerated (new method, 1 try): dry golden-brown rocky late-spring Samaria, ploughman, fox and nest visible', 'mt-1-1-17': 'whole scene regenerated (new method, 3 tries): David and Bathsheba lead the ancestors from the right, left side empty', 'mt-1-18-25': 'whole scene regenerated (new method, 1 try): Gabriel looks at sleeping Joseph', 'lk-1-46-56': 'whole scene regenerated (new method, 1 try): same setting as Lk 1,39-45 at dusk, Mary matched to Lk 1,39-45', 'lk-1-57-66': 'whole scene regenerated (new method, 1 try): same setting as Lk 1,39-45 in morning light', 'lk-14-25-33': 'whole scene regenerated (new method, 1 try): clean faces, unfinished tower'}.items():
    STATUS[_k] = 'batch 3b, 11 Dec 2026: %s; previous version in img/originals/<id>_pre-batch3b_2026-12-11.jpg, see DECISIONS.md C8+' % _t
# C7 (11 Dec 2026): phone opening centre = main subject (x, w in %); others reached by panning
MAIN = {"iz-6-1-8": {"x": 38, "w": 24}, "ps-126": {"x": 62, "w": 34}, "kol-1-9-23": {"x": 55, "w": 14}, "lk-9-57-62": {"x": 30, "w": 18}, "lk-14-25-33": {"x": 44, "w": 14}, "mt-1-1-17": {"x": 50, "w": 24}, "lk-1-5-25": {"x": 34, "w": 14}, "lk-1-26-38": {"x": 43, "w": 14}, "iz-7-10-14": {"x": 56, "w": 16}, "lk-1-46-56": {"x": 45, "w": 16}, "lk-1-57-66": {"x": 40, "w": 20}}
for _k, _v in MAIN.items():
    IMG[_k]['main'] = _v
for k, v in IMG.items():
    v['file'] = f'img/{k}.jpg'
    v['status'] = STATUS.get(k, 'generated 11 Dec 2026; kept (no change needed or no better attempt), see DECISIONS.md')
pathlib.Path(str(pathlib.Path(__file__).resolve().parent.parent / 'manifest.json')).write_text(json.dumps({'version': 1, 'image_size': [1280, 720], 'images': IMG}, ensure_ascii=False, indent=1))
print(len(IMG))
