# Writes archive/royal/ and archive/garden/ pages (password-gated) from the marked master pages in tools/masters/.
# <slug>/index.html and <slug>/S = all events, /A = family, /N = friends.
# Markers: <!--g:SA-->...<!--/g--> (inner) and <!--G:SA-->...<!--/G--> (outer) keep a block only for the listed versions.
import re, os
GATE = open('tools/gate.snippet.html').read().strip()
gate = lambda h: h.replace('<head>', '<head>\n' + GATE, 1)
# Same GA4 + Tag Manager tags as tools/build.js (IDs in tools/ga.id and tools/gtm.id).
_rd = lambda f: open(f).read().strip() if os.path.exists(f) else ''
GA_ID, GTM_ID = _rd('tools/ga.id'), _rd('tools/gtm.id')
def tags(h, link):
    t = ''
    if GA_ID: t += f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag(\'js\',new Date());gtag(\'config\',\'{GA_ID}\',{{guest_link:\'{link}\'}});</script>\n'
    if GTM_ID: t += "<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','" + GTM_ID + "');</script>\n"
    if not t: return h
    h = h.replace('</head>', t + '</head>', 1)
    if GTM_ID: h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=' + GTM_ID + '" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>', h, count=1)
    return h
for slug in ('royal', 'garden'):
    src = open(f'tools/masters/{slug}.html').read()
    for g in 'SAN':
        keep = lambda m: m.group(2) if g in m.group(1) else ''
        out = re.sub(r'<!--g:([SAN]+)-->(.*?)<!--/g-->', keep, src, flags=re.S)
        out = re.sub(r'<!--G:([SAN]+)-->(.*?)<!--/G-->', keep, out, flags=re.S)
        if g == 'S':
            os.makedirs(f'archive/{slug}', exist_ok=True)
            open(f'archive/{slug}/index.html', 'w').write(tags(gate(out.replace('../assets/', '../../assets/')), 'archive-' + slug))
        os.makedirs(f'archive/{slug}/{g}', exist_ok=True)
        open(f'archive/{slug}/{g}/index.html', 'w').write(tags(gate(out.replace('../assets/', '../../../assets/')), 'archive-' + slug))
