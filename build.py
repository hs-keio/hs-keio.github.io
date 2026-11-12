# Generates index.html from the data below. Edit data, then run: python3 build.py
import html
E=html.escape
ME="H. Saito"
# (year, title, authors, venue_badge, venue_detail, type, topic)
P=[
(2026,"Ground Reaction Inertial Poser: Physics-based Human Motion Capture from Sparse IMUs and Insole Pressure Sensors","R. Hori, J.-T. Song, Z. Luo, J. Cao, S. Shin, H. Saito, K. Kitani","CVPR 2026","","Conference","Human motion"),
(2026,"Learning from Synthetic Data via Provenance-Based Input Gradient Guidance","K. Nagano, R. Fujii, R. Hachiuma, F. Sato, T. Sekii, H. Saito","CVPR 2026","","Conference","Learning"),
(2026,"Profile-Specific 3DMM Regression from a Single Lateral Face Image","T. Kanaya, H. Saito","CVPR 2026","","Conference","3D vision"),
(2026,"3D Reconstruction of American Football Game Situations from Handheld Monocular Video","K. Sawafuji, R. Otsubo, D. Mikami, H. Saito","CVPR W 2026","CVSports Workshop","Workshop","Sports"),
(2026,"MSVS: Multi-Shell Viewpoint Sampling for Comprehensive Evaluation of 3D Watermarking","T. Matsubara, L. Yao, C. Huang, M. Pan, H. Saito","ICASSP 2026","","Conference","3D vision"),
(2026,"Efficient Detailing and Update of 3D Gaussian Splatting from Feed-Forward Models’ Prediction","A. Sawada, M. Nakanoya, D. Kanetomo, T. Hosoi, H. Saito","IROS 2026","","Conference","3D vision"),
(2026,"Real-Time Dynamic Digital Twin Generation Using Multiple First-Person Views","H. Yazaki, S. Hirokawa, R. Hori, H. Saito, A. Sawada, M. Nakanoya","IEEE VR W 2026","4th Workshop on Seamless Reality (WSR)","Workshop","Mixed reality"),
(2026,"Preliminary Exploration of Sonification for Spatial Augmentation of Ball-Approach Dynamics and Timing in Tennis","K. Masai, H. Saito","IEEE VR W 2026","4th Workshop on Seamless Reality (WSR)","Workshop","Sports"),
(2026,"3D Gaussian Reference Parts for Robust Free-Viewpoint Visual Inspection","K. Ito, S. Ueda, S. Mori, J. Sugano, H. Adachi, H. Saito","2026","","Article","3D vision"),
(2025,"Towards Predicting Any Human Trajectory In Context","R. Fujii, H. Saito, R. Hachiuma","NeurIPS 2025","","Conference","Human motion"),
(2025,"IntelliCap: Intelligent Guidance for Consistent View Sampling","A. Yasunaga, H. Saito, D. Schmalstieg, S. Mori","ISMAR 2025","","Conference","Mixed reality"),
(2025,"Occlusion-Free 4D Gaussians for Open Surgery Videos Using Multi-Camera Shadowless Lamps","Y. Kato, S. Mori, H. Saito, Y. Takatsume, H. Kajita, M. Isogawa","MICCAI 2025","","Conference","Medical"),
(2025,"CrowdMAC: Masked Crowd Density Completion for Robust Crowd Density Forecasting","R. Fujii, R. Hachiuma, H. Saito","WACV 2025","","Conference","Human motion"),
(2025,"Dense Depth from Event Focal Stack","K. Horikawa, M. Isogawa, H. Saito, S. Mori","WACV 2025","","Conference","Event vision"),
(2025,"Human Preference-Aligned Concept Customization Benchmark via Decomposed Evaluation","R. Ishikawa, R. Fujii, H. Saito, R. Hachiuma","ICCV W 2025","","Workshop","Learning"),
(2025,"Human Mesh Reconstruction of Sports Players with Multiple Dynamic Cameras","Y. Hokari, R. Hori, H. Saito","CVPR W 2025","CVSports Workshop","Workshop","Sports"),
(2025,"EgoSurgery-HTS: A Dataset for Egocentric Hand–Tool Segmentation in Open Surgery Videos","N. Darjana, R. Fujii, H. Saito, H. Kajita","HTL 2025","Healthcare Technology Letters","Journal","Medical"),
(2025,"Real-Time Ball Tracking and Action Classification using an Event Camera","M. Yamane, M. Yamaguchi, K. Higa, R. Fujiwara, H. Saito","MMSports 2025","ACM MM Workshop","Workshop","Sports"),
(2025,"Players Tracking and Identification for Minimap Generation in American Football","R. Otsubo, K. Ishii, H. Saito","MMSports 2025","ACM MM Workshop","Workshop","Sports"),
(2025,"Hand Held Multi-Object Tracking Dataset in American Football","R. Otsubo, K. Sawafuji, H. Saito","MMSports 2025","ACM MM Workshop","Workshop","Sports"),
(2025,"Real-Time Event-Based Tennis Ball Tracking for Augmented Training","K. Masai, H. Saito","ISMAR-Adjunct 2025","","Workshop","Sports"),
(2025,"User-in-the-Loop View Sampling with Error Peaking Visualization","A. Yasunaga, H. Saito, S. Mori","2025","","Article","Mixed reality"),
(2025,"Gait Inertial Poser (GIP): Gait-Aware Human Motion Capture Using Shoe-Embedded IMUs","R. Hori, H. Deguchi, T. Maruyama, M. Tada, H. Saito","2025","","Article","Human motion"),
(2025,"Instant Slow-Motion Visualization of High-Speed Phenomena Based on Event Camera","K. Matsunaga, K. Masai, H. Saito","2025","","Article","Event vision"),
(2024,"Multimodal Cross-Domain Few-Shot Learning for Egocentric Action Recognition","M. Hatano, R. Hachiuma, R. Fujii, H. Saito","ECCV 2024","","Conference","Egocentric"),
(2024,"EgoSurgery-Phase: A Dataset of Surgical Phase Recognition from Egocentric Open Surgery Videos","R. Fujii, M. Hatano, H. Saito, H. Kajita","MICCAI 2024","","Conference","Medical"),
(2024,"Visuo-Tactile Zero-Shot Object Recognition with Vision-Language Model","S. Ueda, A. Hashimoto, M. Hamaya, K. Tanaka, H. Saito","IROS 2024","","Conference","Robotics"),
(2024,"E2GS: Event Enhanced Gaussian Splatting","H. Deguchi, M. Masuda, T. Nakabayashi, H. Saito","ICIP 2024","","Conference","Event vision"),
(2024,"Weakly Semi-Supervised Tool Detection in Minimally Invasive Surgery Videos","R. Fujii, R. Hachiuma, H. Saito","ICASSP 2024","","Conference","Medical"),
(2024,"Time-consistent Ball Tracking and Spin Estimation with Event Camera","K. Sato, T. Nakabayashi, M. Yamaguchi, K. Higa, R. Fujiwara, H. Saito","MMSports 2024","","Workshop","Sports"),
(2024,"EventPointMesh: Human Mesh Recovery Solely from Event Point Clouds","R. Hori, M. Isogawa, D. Mikami, H. Saito","Journal","Vol. 31, No. 9","Journal","Event vision"),
(2024,"EMAG: Ego-Motion Aware and Generalizable 2D Hand Forecasting from Egocentric Videos","M. Hatano, R. Hachiuma, H. Saito","ECCV W 2024","","Workshop","Egocentric"),
(2024,"Event-Based Ball Spin Estimation in Sports","T. Nakabayashi, K. Higa, M. Yamaguchi, R. Fujiwara, H. Saito","CVPR W 2024","CVSports Workshop","Workshop","Sports"),
(2024,"Occlusion Free Multi-Object Tracking Extension using Multi-Camera for Sport","M. Yamane, A. Kondo, M. Hatano, R. Hori, H. Saito","MMSports 2024","ACM MM Workshop","Workshop","Sports"),
(2023,"Multi-Layer Scene Representation from Composed Focal Stacks","R. Ishikawa, H. Saito, D. Kalkofen, S. Mori","Journal","Vol. 29, No. 11 · Best Journal Paper Award, IEEE ISMAR 2023","Journal","Mixed reality"),
(2023,"High-Quality Virtual Single-Viewpoint Surgical Video: Geometric Autocalibration of Multiple Cameras in Surgical Lights","Y. Kato, M. Isogawa, S. Mori, H. Saito, H. Kajita, Y. Takatsume","MICCAI 2023","","Conference","Medical"),
(2023,"Learning Food Picking without Food: Fracture Anticipation by Breaking Reusable Fragile Objects","R. Yagawa, R. Ishikawa, M. Hamaya, K. Tanaka, A. Hashimoto, H. Saito","ICRA 2023","","Conference","Robotics"),
(2023,"Unsupervised Fall Detection on Edge Devices","T. Nakabayashi, H. Saito","MVA 2023","","Conference","Human motion"),
(2023,"Event-Based Blur Kernel Estimation for Blind Motion Deblurring","T. Nakabayashi, K. Hasegawa, M. Matsugu, H. Saito","CVPR W 2023","Event-based Vision Workshop","Workshop","Event vision"),
(2023,"Event-Based Camera Tracker by ∇t NeRF","M. Masuda, Y. Sekikawa, H. Saito","Journal","Vol. 11","Journal","Event vision"),
(2023,"Accuracy Evaluation and Prediction of Single-Image Camera Calibration","S. Kikkawa, F. Okura, D. Muramatsu, Y. Yagi, H. Saito","Journal","Vol. 11","Journal","3D vision"),
(2023,"Screening for Degenerative Cervical Myelopathy with the 10-Second Grip-and-Release Test Using a Smartphone and Machine Learning","T. Ibara, R. Matsui, T. Koyama, et al., H. Saito","2023","","Article","Medical"),
]
APPT=[("Present","","Chair","School of Informatics, Management and Human Sciences, Graduate School of Science and Technology","Keio University","keio"),
("Present","","Group Leader","Keio AI Research Center, Keio University Global Research Institute (KGRI)","Keio University","keio"),
("2006","Present","Professor","Department of Information and Computer Science","Keio University","keio"),
("2001","2006","Associate Professor","Department of Information and Computer Science","Keio University","keio"),
("1997","1999","Visiting Researcher","Virtualized Reality Project, Robotics Institute","Carnegie Mellon University","ext"),
("1995","2001","Assistant Professor","Department of Information and Computer Science","Keio University","keio"),
("1992","1995","Research Associate / Assistant Professor","Department of Electrical Engineering","Keio University","keio")]
EDU=[("1992","Ph.D. in Electrical Engineering"),("1989","M.E. in Electrical Engineering"),("1987","B.E. in Electrical Engineering")]
PHD=[("2026","Ryosuke Hori, Ryo Fujii, Shiori Ueda"),("2025","Mana Masuda"),("2023","Atsunori Moteki"),("2022","Tomoya Kaichi, Linlin Zhang, Takehiro Ozawa"),("2021","Ryo Hachiuma, Masahiro Yamaguchi, Akiyoshi Kurobe"),("2020","Yusuke Sekikawa, Yoshikatsu Nakajima, Naoto Ienaga"),("2018","Siim Meerits"),("2017","Kosuke Hara"),("2016","Kunihiro Hasegawa"),("2015","Sho Tamaki, Takenori Hara"),("2014","Dao Huu Hung, Takuya Minagawa"),("2013","Sandy Eggi Martedi"),("2012","Hiroyuki Segi"),("2011","Hidenori Tanaka, Yuji Oyamada"),("2010","Hiroyo Ishikawa, Hideaki Uchiyama, Tomoaki Teshima"),("2009","Songkran Jarusirisawad, Chutisant Kerdvibulvech, Koichiro Yamauchi"),("2008","Yuko Uematsu"),("2006","Satoshi Yaguchi"),("2005","Jiahui Wang, Daisuke Iso, Naho Inamoto"),("2002","Makoto Kimura")]
SERV=[("Society Leadership",["President, Institute of Image Information and Television Engineers (ITE), 2025","President, Information and Systems Society of IEICE (IEICE-ISS), 2024","Chair, IEICE-ISS Technical Committee on Pattern Recognition and Media Understanding (PRMU)"]),
("Conference Leadership",["General Chair, IEEE ISMAR 2015; Program Chair, IEEE ISMAR 2016","Program Chair, ACCV 2014","Scientific Program Chair, EuroVR 2020","Steering Committee Member, IEEE ISMAR","General Chair, MVA 2009; General Co-Chair, ICAT 2006 and 2008"]),
("Editorial & Program Committees",["Editor-in-Chief, IPSJ Transactions on Computer Vision and Applications","Program Committee, ICCV, IEEE ISMAR, CVMP, and others"])]
HON=[("Fellow","Institute of Electronics, Information and Communication Engineers (IEICE)"),("Fellow","Virtual Reality Society of Japan (VRSJ)"),("Best Journal Paper Award","IEEE ISMAR 2023 — “Multi-Layer Scene Representation from Composed Focal Stacks”")]
SCHOLAR="https://scholar.google.com/citations?user=JU9x-bcAAAAJ"
HVRL="https://hvrl.ics.keio.ac.jp/"
PAST="https://hvrl.ics.keio.ac.jp/past-members"
ORCID="https://orcid.org/0000-0002-2421-9862"
TOPIC_ICON={"3D vision":"cube","Event vision":"bolt","Sports":"ball","Medical":"plus","Human motion":"run","Mixed reality":"ar","Egocentric":"eye","Robotics":"arm","Learning":"spark"}

def authors(a):
    return E(a).replace(E(ME),f'<strong class="me">{E(ME)}</strong>')
def pub(p,i,hidden):
    y,t,a,v,d,ty,tp=p
    venue = f'<strong>{E(v)}</strong>' if v not in(str(y),"Journal") else (f'<em>{ty}</em>' if v=="Journal" else f'<em>Article</em>')
    det = f' · {E(d)}' if d else ''
    award = 'Best Journal Paper' in d
    return f'''<article class="pub{' is-extra' if hidden else ''}" data-year="{y}" data-type="{ty}">
<div class="pub-art t-{tp.split()[0].lower()}" aria-hidden="true"><svg><use href="#i-{TOPIC_ICON[tp]}"/></svg><span>{E(tp)}</span></div>
<div class="pub-body"><div class="pub-meta"><span class="badge b-{ty.lower()}">{ty}</span><span class="year">{y}</span>{'<span class="badge b-award">Award</span>' if award else ''}</div>
<h3>{E(t)}</h3><p class="authors">{authors(a)}</p><p class="venue">{venue}{det}</p></div></article>'''

years=sorted({p[0] for p in P},reverse=True)
counts={y:sum(1 for p in P if p[0]==y) for y in years}
pubs="\n".join(pub(p,i,i>=8) for i,p in enumerate(P))
filters='<button class="chip is-active" data-filter="all" aria-pressed="true">All <span>'+str(len(P))+'</span></button>'+''.join(f'<button class="chip" data-filter="{y}" aria-pressed="false">{y} <span>{counts[y]}</span></button>' for y in years)
appt="\n".join(f'''<li class="tl-item" data-group="{g}"><div class="tl-date">{E(s)}{(' – '+E(e)) if e else ''}{' <span class="badge b-current">Current</span>' if (e=="Present" or s=="Present") else ''}</div><div class="tl-card"><h3>{E(r)}</h3><p>{E(u)}</p><p class="muted">{E(o)}</p></div></li>''' for s,e,r,u,o,g in APPT)
nk=sum(1 for a in APPT if a[5]=="keio"); ne=len(APPT)-nk
edu="\n".join(f'<li class="tl-item"><div class="tl-date">{y}</div><div class="tl-card"><h3>{E(d)}</h3><p class="muted">Keio University · Japan</p></div></li>' for y,d in EDU)
phd="\n".join(f'<div class="phd-row"><span class="phd-year">{y}</span><span>{E(n)}</span></div>' for y,n in PHD)
nphd_listed=sum(len(n.split(", ")) for _,n in PHD)
serv="\n".join(f'<div class="card"><h3>{E(h)}</h3><ul>'+''.join(f'<li>{E(x)}</li>' for x in items)+'</ul></div>' for h,items in SERV)
hon="\n".join(f'<li class="honor"><svg class="honor-ic" aria-hidden="true"><use href="#i-award"/></svg><div><h3>{E(a)}</h3><p>{E(b)}</p></div></li>' for a,b in HON)

ICONS='''<svg class="sprite" aria-hidden="true"><defs>
<symbol id="i-cube" viewBox="0 0 24 24"><path d="M12 2 3 7v10l9 5 9-5V7l-9-5Zm0 2.3L18.7 8 12 11.7 5.3 8 12 4.3ZM5 9.7l6 3.4v6.6l-6-3.3V9.7Zm8 10v-6.6l6-3.4v6.7l-6 3.3Z"/></symbol>
<symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 2 4 14h6l-1 8 9-12h-6l1-8Z"/></symbol>
<symbol id="i-ball" viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm7.9 9h-3a12.5 12.5 0 0 0-2.3-6.6A8 8 0 0 1 19.9 11ZM12 4.2c1.3 1.5 2.7 3.8 2.9 6.8H9.1c.2-3 1.6-5.3 2.9-6.8ZM9.4 4.4A12.5 12.5 0 0 0 7.1 11h-3a8 8 0 0 1 5.3-6.6ZM4.1 13h3a12.5 12.5 0 0 0 2.3 6.6A8 8 0 0 1 4.1 13Zm7.9 6.8c-1.3-1.5-2.7-3.8-2.9-6.8h5.8c-.2 3-1.6 5.3-2.9 6.8Zm2.6-.2a12.5 12.5 0 0 0 2.3-6.6h3a8 8 0 0 1-5.3 6.6Z"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6V3Z"/></symbol>
<symbol id="i-run" viewBox="0 0 24 24"><circle cx="14" cy="4" r="2"/><path d="m10.5 7.5 4 1.2 2 3.3H20v2h-4.6l-1.5-2.4-1.3 3.6 3 2.4V22h-2v-3.4l-3.2-2.5L9 22H6.9l3.3-9.2-1.6.7V16h-2v-3.9l3.9-4.6Z"/></symbol>
<symbol id="i-ar" viewBox="0 0 24 24"><path d="M3 7a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3h-3.2l-1.6-2.4a1.4 1.4 0 0 0-2.4 0L9.2 18H6a3 3 0 0 1-3-3V7Zm5 2.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm8 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4Z"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><path d="M12 5C6.5 5 2.7 9.4 1.5 12c1.2 2.6 5 7 10.5 7s9.3-4.4 10.5-7C21.3 9.4 17.5 5 12 5Zm0 11a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm0-6a2 2 0 1 0 0 4 2 2 0 0 0 0-4Z"/></symbol>
<symbol id="i-arm" viewBox="0 0 24 24"><path d="M5 20h10v2H5v-2Zm4-2h2v-5.6l5.3-3.1 1.7 1 2-3.4-3.5-2-1.6 1-1.7-1a2.5 2.5 0 1 0-1.4 1.6L13 7.4 9 9.7V18Z"/></symbol>
<symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 2l2.2 6.3L20.5 10l-6.3 2.2L12 18.5l-2.2-6.3L3.5 10l6.3-1.7L12 2Zm6.5 13 1 2.5 2.5 1-2.5 1-1 2.5-1-2.5-2.5-1 2.5-1 1-2.5Z"/></symbol>
<symbol id="i-award" viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-4 12.7V22l4-2 4 2v-7.3A7 7 0 0 0 12 2Zm0 2a5 5 0 1 1 0 10 5 5 0 0 1 0-10Z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.4V17h16V7.4l-8 5.3-8-5.3ZM5.8 7 12 11.1 18.2 7H5.8Z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></symbol>
<symbol id="i-ext" viewBox="0 0 24 24"><path d="M14 3h7v7h-2V6.4l-9.3 9.3-1.4-1.4L17.6 5H14V3ZM5 5h6v2H5v12h12v-6h2v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Z"/></symbol>
</defs></svg>'''

out=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hideo Saito — Professor, Keio University</title>
<meta name="description" content="Hideo Saito, Professor at Keio University, leads the Hyper Vision Research Laboratory (HVRL). Computer vision, mixed reality, event-based vision, sports and surgical video analysis.">
<meta property="og:title" content="Hideo Saito — Professor, Keio University">
<meta property="og:image" content="assets/portrait.jpg">
<link rel="stylesheet" href="style.css">
</head>
<body>
{ICONS}
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap nav">
<a class="brand" href="#top">Hideo Saito<span>.</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span><span></span></button>
<nav id="menu" aria-label="Main"><a href="#about">About</a><a href="#publications">Publications</a><a href="#appointments">Appointments</a><a href="#honors">Honors &amp; Service</a><a href="#students">Students</a><a href="#contact">Contact</a></nav>
</div>
</header>
<main id="main">
<section class="hero" id="top">
<div class="wrap hero-grid">
<img class="portrait" src="assets/portrait.jpg" width="800" height="800" alt="Portrait of Hideo Saito">
<div class="hero-text">
<p class="eyebrow"><svg aria-hidden="true"><use href="#i-pin"/></svg>Yokohama, Japan · Keio University</p>
<h1>Hideo Saito <span class="degree">Ph.D.</span></h1>
<p class="jp" lang="ja">斎藤 英雄</p>
<p class="role">Professor, Department of Information and Computer Science, Keio University</p>
<p class="role-sub">Head, Hyper Vision Research Laboratory (HVRL) · Group Leader, Keio AI Research Center (KGRI)</p>
<ul class="tags" aria-label="Research interests"><li>Computer vision</li><li>Mixed &amp; augmented reality</li><li>Event-based vision</li><li>Sports &amp; surgical video</li></ul>
<div class="actions"><a class="btn primary" href="#publications">Publications</a><a class="btn" href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar <svg aria-hidden="true"><use href="#i-ext"/></svg></a><a class="btn" href="{ORCID}" target="_blank" rel="noopener">ORCID <svg aria-hidden="true"><use href="#i-ext"/></svg></a><a class="btn" href="{HVRL}" target="_blank" rel="noopener">HVRL <svg aria-hidden="true"><use href="#i-ext"/></svg></a><a class="btn" href="mailto:hs@keio.jp">Email</a></div>
</div>
</div>
</section>

<section class="section" id="about">
<div class="wrap two-col">
<div><h2>About me</h2></div>
<div class="prose">
<p>I am a Professor in the Department of Information and Computer Science, Faculty of Science and Technology, Keio University, Japan, where I lead the <a href="{HVRL}" target="_blank" rel="noopener">Hyper Vision Research Laboratory (HVRL)</a>.</p>
<p>I currently serve as Chair of the School of Informatics, Management and Human Sciences in the Graduate School of Science and Technology, and as a Group Leader at the Keio AI Research Center, Keio University Global Research Institute (KGRI).</p>
</div>
</div>
</section>

<section class="section alt" id="publications">
<div class="wrap">
<div class="sec-head"><div><h2>Selected Papers</h2><p class="muted">Selected peer-reviewed papers from recent years. The complete list is available on <a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a>.</p></div></div>
<div class="filters" role="group" aria-label="Filter by year">{filters}</div>
<div class="pubs" id="pub-list">
{pubs}
</div>
<div class="more"><button class="btn" id="pub-more" aria-expanded="false">Show all {len(P)} papers</button></div>
</div>
</section>

<section class="section" id="appointments">
<div class="wrap">
<div class="sec-head"><h2>Appointments</h2></div>
<div class="filters" role="group" aria-label="Filter appointments"><button class="chip is-active" data-appt="all" aria-pressed="true">All <span>{len(APPT)}</span></button><button class="chip" data-appt="keio" aria-pressed="false">Keio University <span>{nk}</span></button><button class="chip" data-appt="ext" aria-pressed="false">Visiting <span>{ne}</span></button></div>
<ol class="timeline" id="appt-list">
{appt}
</ol>
<h2 class="mt">Education</h2>
<ol class="timeline">
{edu}
</ol>
</div>
</section>

<section class="section alt" id="honors">
<div class="wrap">
<div class="sec-head"><h2>Honors</h2></div>
<ul class="honors">{hon}</ul>
<h2 class="mt">Service</h2>
<div class="cards">{serv}</div>
</div>
</section>

<section class="section" id="students">
<div class="wrap two-col">
<div><h2>Doctoral Graduates</h2><p class="muted">Ph.D. graduates supervised at the Hyper Vision Research Laboratory, Keio University.</p><p class="big-num"><strong>{nphd_listed}</strong><span>Ph.D. graduates in total</span></p><p class="muted small">Past members, including master’s and bachelor’s graduates, are listed on the <a href="{PAST}" target="_blank" rel="noopener">HVRL past members page</a>.</p></div>
<div class="phd">{phd}</div>
</div>
</section>
</main>

<footer class="site-footer" id="contact">
<div class="wrap foot">
<div><p class="brand">Hideo Saito<span>.</span></p><p class="muted">Professor, Keio University<br>Department of Information and Computer Science</p></div>
<div class="contact"><p><svg aria-hidden="true"><use href="#i-pin"/></svg>3-14-1 Hiyoshi, Kohoku-ku, Yokohama 223-8522, Japan</p><p><svg aria-hidden="true"><use href="#i-mail"/></svg><a href="mailto:hs@keio.jp">hs@keio.jp</a></p></div>
<div class="links"><a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a><a href="{ORCID}" target="_blank" rel="noopener">ORCID</a><a href="{HVRL}" target="_blank" rel="noopener">HVRL</a></div>
</div>
<div class="wrap copy muted small">© 2026 Hideo Saito</div>
</footer>
<script src="script.js"></script>
</body>
</html>'''
open('index.html','w').write(out)
print('papers',len(P),'phd listed',nphd_listed)
