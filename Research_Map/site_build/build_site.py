import subprocess, re, html, sys
R='/home/clothibenj/Documents/git/PhD-Research-Log/Research_Map/'
S=sys.argv[1]
docs=[('compass','Compass','COMPASS.md','The one-page plan: questions, next steps, parked work, decision log'),
      ('map','Map','MAP.md','Six months, phase by phase: what was tried, found and corrected'),
      ('directions','Directions','DIRECTIONS.md','What may have been missed, which data to use, three papers'),
      ('proposal','Proposal','PROPOSAL_new_organisation.md','A lighter way to run the project')]
ids={f:i for i,_,f,_ in docs}
secs=[]
for i,label,f,sub in docs:
    h=subprocess.run(['pandoc',R+f,'-f','gfm+tex_math_dollars','-t','html5','--mathml','--wrap=none'],capture_output=True,text=True,check=True).stdout
    h=h.replace('src="fig/lineage.png"','src="lineage.svg"')
    def fix(m):
        href,text=m.group(1),m.group(2)
        if href.startswith('http'): return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'
        base=href.split('#')[0]
        if base in ids: return f'<a href="#{ids[base]}" class="xref">{text}</a>'
        return f'<span class="path">{text}</span>'
    h=re.sub(r'<a href="([^"]*)"[^>]*>(.*?)</a>',fix,h,flags=re.S)
    h=re.sub(r'<table>',r'<div class="tw"><table>',h); h=h.replace('</table>','</table></div>')
    h=re.sub(r'<pre(.*?)</pre>',lambda m:'<div class="tw"><pre'+m.group(1)+'</pre></div>',h,flags=re.S)
    h=re.sub(r'<h1[^>]*>.*?</h1>','',h,count=1,flags=re.S)
    secs.append(f'<section id="v-{i}" class="doc" data-view="{i}"><p class="eyebrow">{label}</p><h1>{html.escape(sub)}</h1>{h}</section>')
nav=''.join(f'<a href="#{i}" data-tab="{i}">{l}</a>' for i,l,_,_ in docs)
page=open(S+'/../template.html').read().replace('%%NAV%%',nav).replace('%%SECTIONS%%','\n'.join(secs))
open(S+'/index.html','w').write(page)
print(len(page))
