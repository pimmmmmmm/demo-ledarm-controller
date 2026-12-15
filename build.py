t = open('src/page.tpl.html').read()
out = t.replace('/*__THREE__*/', open('src/three.min.js').read())
open('index.html', 'w').write(out)
print('index.html written,', len(out), 'bytes')
