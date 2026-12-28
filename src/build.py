import base64,re
F='node_modules/@fontsource/'
def f(n,p,w): return "@font-face{font-family:%s;font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}"%(n,w,base64.b64encode(open(F+p,'rb').read()).decode())
fonts=''.join([f('Bowlby','bowlby-one/files/bowlby-one-latin-400-normal.woff2',400),f('Hand','patrick-hand/files/patrick-hand-latin-400-normal.woff2',400),f('Hyper','atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2',400),f('Hyper','atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2',700)])
r=lambda p:open(p).read()
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 40'%3E%3Crect width='34' height='40' fill='%23FFCB3D'/%3E%3Cpath d='M5 37V19a12 12 0 0124 0v18l-4-4-4 4-4-4-4 4-4-4z' fill='%23fff' stroke='%231B2A22' stroke-width='3'/%3E%3C/svg%3E"
open('../index.html','w').write(f'''<!doctype html>
<!-- GREEN PHONE EDIT: Ghost Kitchen Lab, single file, no network needed -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#FFCB3D"><meta name="description" content="Order from restaurants that do not exist, read their pitches, and open a worse one."><title>Ghost Kitchen Lab</title><link rel="icon" href="{icon}"><style>{fonts}{r("app.css")}</style></head>
<body><div id="app"></div><noscript>This page needs JavaScript turned on.</noscript><script>
{r("data.js")}
{r("app.js")}
</script></body></html>''')
