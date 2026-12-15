"""How the search zone on the Buena Vista main narrowed, 9 to 14 Dec 2026. No household names.
Data: bv-pressure/source-v2-kml/mc_post_kml.npz (11 Dec model) and leak-probability-v3/source/mc_v3.npz (13 Dec model)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
B='/mnt/project-files/bv-pressure/'
v2=np.load(B+'source-v2-kml/mc_post_kml.npz'); v3=np.load(B+'leak-probability-v3/source/mc_v3.npz')
A5=float(v3['A5']); LEN=float(v3['LEN']); END=LEN-A5; HOLE=float(v3['HOLE'])-A5; COR=float(v3['CORRAL'])-A5
e=np.arange(0,END+25,25)
h1=np.ones(len(e)-1); h1/=h1.sum()
x2=v2['x']-float(v2['S5A']); below2=(x2>=0).mean(); h2,_=np.histogram(x2[x2>=0],bins=e); h2=h2/h2.sum()
c3=(v3['de'][:-1]+v3['de'][1:])/2-A5; h3,_=np.histogram(c3,bins=e,weights=v3['dh']); h3=h3/h3.sum()
def zone(h,p=0.8):
    o=np.argsort(h)[::-1]; k=np.searchsorted(np.cumsum(h[o]),p)+1; return k*25
rows=[('9 Dec','Night sector test','The leak is somewhere on this road past valve 5a',h1,None),
      ('11 Dec','Three pressure readings + model','Most likely in the far half; a wet spot is noticed',h2,zone(h2)),
      ('13 Dec','Night pressure walk + valve tests + model','Two in three chances within 100 m of the wet spot',h3,zone(h3))]
INK='#12292f'; MUT='#51696f'; ACC='#0f7f93'
cm=LinearSegmentedColormap.from_list('c',['#e2eeef','#f6c66a','#e8743b','#a3122b'])
plt.rcParams['font.family']='DejaVu Sans'
fig=plt.figure(figsize=(14,7.4),dpi=110,facecolor='white')
fig.text(0.03,0.94,'Narrowing the search: one kilometre of buried pipe to one spot in five days',fontsize=19,fontweight='bold',color=INK)
fig.text(0.03,0.895,'Each strip is the Buena Vista main past valve 5a. Darker means the leak is more likely there, given everything measured by that date.',fontsize=11.5,color=MUT)
X0,X1=0.345,0.95
for i,(d,t,sub,h,z) in enumerate(rows):
    y=0.70-i*0.19; ax=fig.add_axes([X0,y,X1-X0,0.085])
    ax.imshow((h/h.max()*(0.4 if z is None else 1))[None,:],aspect='auto',cmap=cm,extent=[0,e[-1],0,1],vmin=0,vmax=1,interpolation='nearest')
    ax.set_xlim(0,END); ax.set_yticks([]); ax.set_xticks([]); [s.set_color('#c9d8da') for s in ax.spines.values()]
    ax.axvline(HOLE,color=INK,lw=1,ls=':') if i>0 else None
    fig.text(0.03,y+0.055,d,fontsize=17,fontweight='bold',color=ACC); fig.text(0.03,y+0.022,t,fontsize=11.5,fontweight='bold',color=INK)
    fig.text(0.03,y-0.008,sub,fontsize=10,color=MUT)
    lab='search zone ≈ %s m'%format(int(round(END,-1)),',') if z is None else '80%% of the chance within ≈ %d m'%z
    fig.text(X1+0.005,y+0.03,lab,fontsize=10.5,color=INK,ha='left',wrap=True) if False else ax.set_title(lab,loc='right',fontsize=11,color=INK,pad=4)
y=0.70-3*0.19; ax=fig.add_axes([X0,y,X1-X0,0.085]); ax.set_xlim(0,END); ax.set_ylim(0,1); ax.set_yticks([])
ax.axhspan(0,1,color='#e2eeef'); ax.axvspan(HOLE-6,HOLE+6,color='#a3122b'); [s.set_color('#c9d8da') for s in ax.spines.values()]
ax.set_title('found by digging, about 440 m past valve 5a',loc='right',fontsize=11,color=INK,pad=4)
ax.set_xticks([0,200,400,600,800,1000]); ax.tick_params(colors=MUT,labelsize=10); ax.set_xlabel('metres past valve 5a',color=MUT,fontsize=10.5)
ax.annotate('the leak',xy=(HOLE,0.5),xytext=(HOLE+60,0.5),va='center',fontsize=11.5,fontweight='bold',color='#a3122b',arrowprops=dict(arrowstyle='->',color='#a3122b'))
fig.text(0.03,y+0.055,'14 Dec',fontsize=17,fontweight='bold',color=ACC); fig.text(0.03,y+0.022,'Dig at the wet spot',fontsize=11.5,fontweight='bold',color=INK)
fig.text(0.03,y-0.008,'Leak confirmed, about 8 m³ an hour',fontsize=10,color=MUT)
fig.text(X0,0.865-0.03,'valve 5a',fontsize=10,color=MUT,ha='left'); fig.text(X1,0.865-0.03,'beach end',fontsize=10,color=MUT,ha='right')
fig.text(0.03,0.02,'Models: Monte Carlo simulations of the pipe hydraulics, varying ground heights, gauge error, pipe size, leak size and night use. 11 Dec model: %d%% chance the leak was past valve 5a.'%round(below2*100),fontsize=9.5,color=MUT)
fig.savefig('narrowing-en.png'); print(END,HOLE,COR,[r[4] for r in rows])
