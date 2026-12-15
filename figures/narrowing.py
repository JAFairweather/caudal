"""How the search zone on the Buena Vista main narrowed, 9 to 14 Dec 2026. No household names.
Data: bv-pressure/source-v2-kml/mc_post_kml.npz (11 Dec model) and leak-probability-v3/source/mc_v3.npz (13 Dec model)."""
import sys
LANG=sys.argv[1] if len(sys.argv)>1 else 'en'
TR={
'Narrowing the search: one kilometre of buried pipe to one spot in five days':('Cerrando la búsqueda: de un kilómetro de tubería enterrada a un punto en cinco días','Resserrer la recherche : d’un kilomètre de conduite enterrée à un seul point en cinq jours','Die Suche eingrenzen: von einem Kilometer erdverlegter Leitung auf einen Punkt in fünf Tagen'),
'Each strip is the Buena Vista main past valve 5a. Darker means the leak is more likely there, given everything measured by that date.':('Cada franja es la tubería principal de Buena Vista después de la válvula 5a. Más oscuro significa que la fuga es más probable ahí, con todo lo medido hasta esa fecha.','Chaque bande représente la conduite principale de Buena Vista après la vanne 5a. Plus c’est foncé, plus la fuite y est probable, compte tenu de tout ce qui avait été mesuré à cette date.','Jeder Streifen ist die Hauptleitung Buena Vista hinter Ventil 5a. Dunkler heißt: Das Leck ist dort wahrscheinlicher, nach allem, was bis zu diesem Tag gemessen war.'),
'9 Dec':('9 dic','9 déc.','9. Dez.'),'11 Dec':('11 dic','11 déc.','11. Dez.'),'13 Dec':('13 dic','13 déc.','13. Dez.'),'14 Dec':('14 dic','14 déc.','14. Dez.'),
'Night sector test':('Prueba nocturna por sectores','Test nocturne par secteurs','Nächtlicher Sektortest'),
'The leak is somewhere on this road past valve 5a':('La fuga está en algún punto de esta calle, después de la válvula 5a','La fuite est quelque part sur cette route, après la vanne 5a','Das Leck liegt irgendwo an dieser Straße hinter Ventil 5a'),
'Three pressure readings + model':('Tres lecturas de presión + modelo','Trois mesures de pression + modèle','Drei Druckmessungen + Modell'),
'Most likely in the far half; a wet spot is noticed':('Más probable en la mitad lejana; se nota un punto mojado','Plus probable dans la moitié éloignée ; un endroit humide est repéré','Am ehesten in der hinteren Hälfte; eine nasse Stelle fällt auf'),
'Night pressure walk + valve tests + model':('Recorrido nocturno de presión + pruebas de válvulas + modelo','Relevé nocturne de pression + tests de vannes + modèle','Nächtlicher Druckgang + Ventiltests + Modell'),
'Two in three chances within 100 m of the wet spot':('Dos de tres probabilidades a menos de 100 m del punto mojado','Deux chances sur trois à moins de 100 m de l’endroit humide','Zwei von drei Chancen im Umkreis von 100 m um die nasse Stelle'),
'search zone ≈ %s m':('zona de búsqueda ≈ %s m','zone de recherche ≈ %s m','Suchzone ≈ %s m'),
'80%% of the chance within ≈ %d m':('80%% de la probabilidad en ≈ %d m','80%% de la probabilité sur ≈ %d m','80%% der Wahrscheinlichkeit auf ≈ %d m'),
'found by digging, about 440 m past valve 5a':('encontrada al excavar, a unos 440 m después de la válvula 5a','trouvée en creusant, à environ 440 m après la vanne 5a','durch Graben gefunden, etwa 440 m hinter Ventil 5a'),
'metres past valve 5a':('metros después de la válvula 5a','mètres après la vanne 5a','Meter hinter Ventil 5a'),
'the leak':('la fuga','la fuite','das Leck'),
'Dig at the wet spot':('Excavación en el punto mojado','Fouille à l’endroit humide','Grabung an der nassen Stelle'),
'Leak confirmed, about 8 m³ an hour':('Fuga confirmada, unos 8 m³ por hora','Fuite confirmée, environ 8 m³ par heure','Leck bestätigt, etwa 8 m³ pro Stunde'),
'valve 5a':('válvula 5a','vanne 5a','Ventil 5a'),'beach end':('final, junto a la playa','extrémité côté plage','Ende am Strand'),
'Models: Monte Carlo simulations of the pipe hydraulics, varying ground heights, gauge error, pipe size, leak size and night use. 11 Dec model: %d%% chance the leak was past valve 5a.':('Modelos: simulaciones Monte Carlo de la hidráulica de la tubería, variando alturas del terreno, error del manómetro, diámetro, tamaño de la fuga y consumo nocturno. Modelo del 11 dic: %d%% de probabilidad de que la fuga estuviera después de la válvula 5a.','Modèles : simulations de Monte-Carlo de l’hydraulique de la conduite, en faisant varier l’altitude du terrain, l’erreur du manomètre, le diamètre, la taille de la fuite et la consommation nocturne. Modèle du 11 déc. : %d%% de chances que la fuite soit après la vanne 5a.','Modelle: Monte-Carlo-Simulationen der Rohrhydraulik mit variierten Geländehöhen, Manometerfehler, Rohrdurchmesser, Leckgröße und Nachtverbrauch. Modell vom 11. Dez.: %d%% Wahrscheinlichkeit, dass das Leck hinter Ventil 5a lag.'),
}
TR.update({
'10 Dec':('10 dic','10 déc.','10. Dez.'),
'Satellite images':('Imágenes de satélite','Images satellite','Satellitenbilder'),
'Free Sentinel-2 scenes, 2024 to 10 Dec 2026':('Escenas gratuitas de Sentinel-2, de 2024 al 10 dic 2026','Scènes Sentinel-2 gratuites, de 2024 au 10 déc. 2026','Kostenlose Sentinel-2-Szenen, 2024 bis 10. Dez. 2026'),
'A weak hint only, but it pointed the right way':('Solo un indicio débil, pero apuntó al lugar correcto','Un indice faible seulement, mais il pointait au bon endroit','Nur ein schwacher Hinweis, aber er zeigte in die richtige Richtung'),
'faint extra greenness along ≈ 150 m':('leve verdor adicional a lo largo de ≈ 150 m','légère verdure supplémentaire sur ≈ 150 m','leicht erhöhtes Grün auf ≈ 150 m'),
'faint hint':('indicio leve','indice léger','schwacher Hinweis'),
'green every dry season (natural)':('verde cada época seca (natural)','vert à chaque saison sèche (naturel)','jede Trockenzeit grün (natürlich)'),
'Five ways of looking, each one narrowing the search':('Cinco formas de mirar, y cada una cierra más la búsqueda','Cinq façons de regarder, chacune resserrant la recherche','Fünf Blickwinkel, jeder grenzt die Suche weiter ein'),
'Models: Monte Carlo simulations of the pipe hydraulics, varying ground heights, gauge error, pipe size, leak size and night use.':('Modelos: simulaciones Monte Carlo de la hidráulica de la tubería, variando alturas del terreno, error del manómetro, diámetro, tamaño de la fuga y consumo nocturno.','Modèles : simulations de Monte-Carlo de l’hydraulique de la conduite, en faisant varier l’altitude du terrain, l’erreur du manomètre, le diamètre, la taille de la fuite et la consommation nocturne.','Modelle: Monte-Carlo-Simulationen der Rohrhydraulik mit variierten Geländehöhen, Manometerfehler, Rohrdurchmesser, Leckgröße und Nachtverbrauch.'),
'Satellite: greenness of the roadside in dry-season images; December is too green to show much, so it will be run again in February and March.':('Satélite: verdor del borde de la calle en imágenes de época seca; diciembre es demasiado verde para mostrar mucho, por eso se repetirá en febrero y marzo.','Satellite : verdure du bord de la route sur des images de saison sèche ; décembre est trop vert pour montrer grand-chose, l’analyse sera donc refaite en février et mars.','Satellit: Grün am Straßenrand in Bildern der Trockenzeit; der Dezember ist zu grün, um viel zu zeigen, daher wird es im Februar und März wiederholt.'),
})
def TT(s):
    return s if LANG=='en' else TR[s][('es','fr','de').index(LANG)]
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
B='/mnt/project-files/bv-pressure/'
v2=np.load(B+'source-v2-kml/mc_post_kml.npz'); v3=np.load(B+'leak-probability-v3/source/mc_v3.npz')
A5=float(v3['A5']); LEN=float(v3['LEN']); END=LEN-A5; HOLE=float(v3['HOLE'])-A5
SAT=(414,564); NAT=(320,1030)   # faint Sentinel-2 hint and the two naturally green spots, metres past 5a (as on the v3 figure)
e=np.arange(0,END+25,25)
h1=np.ones(len(e)-1); h1/=h1.sum()
x2=v2['x']-float(v2['S5A']); hh2,_e=np.histogram(x2[x2>=0],bins=e); h2=hh2/hh2.sum()
c3=(v3['de'][:-1]+v3['de'][1:])/2-A5; hh3,_e=np.histogram(c3,bins=e,weights=v3['dh']); h3=hh3/hh3.sum()
def zone(h,p=0.8):
    o=np.argsort(h)[::-1]; return (np.searchsorted(np.cumsum(h[o]),p)+1)*25
num=lambda v: format(int(v),',') if LANG=='en' else format(int(v),',').replace(',',' ' if LANG=='fr' else '.')
rows=[('9 Dec','Night sector test','The leak is somewhere on this road past valve 5a','heat',h1,TT('search zone ≈ %s m')%num(round(END,-1))),
      ('10 Dec','Satellite images','Free Sentinel-2 scenes, 2024 to 10 Dec 2026','sat',None,TT('faint extra greenness along ≈ 150 m')),
      ('11 Dec','Three pressure readings + model','Most likely in the far half; a wet spot is noticed','heat',h2,TT('80%% of the chance within ≈ %d m')%zone(h2)),
      ('13 Dec','Night pressure walk + valve tests + model','Two in three chances within 100 m of the wet spot','heat',h3,TT('80%% of the chance within ≈ %d m')%zone(h3)),
      ('14 Dec','Dig at the wet spot','Leak confirmed, about 8 m³ an hour','dig',None,TT('found by digging, about 440 m past valve 5a'))]
INK='#12292f'; MUT='#51696f'; ACC='#0f7f93'; BG='#e2eeef'; GRN='#2e9d57'
cm=LinearSegmentedColormap.from_list('c',[BG,'#f6c66a','#e8743b','#a3122b'])
plt.rcParams['font.family']='DejaVu Sans'
fig=plt.figure(figsize=(14,8.6),dpi=110,facecolor='white')
fig.text(0.03,0.945,TT('Narrowing the search: one kilometre of buried pipe to one spot in five days'),fontsize=18,fontweight='bold',color=INK)
fig.text(0.03,0.905,TT('Each strip is the Buena Vista main past valve 5a. Darker means the leak is more likely there, given everything measured by that date.'),fontsize=10.5,color=MUT)
X0,X1=0.43,0.97; DY=0.155; Y0=0.745; HT=0.07
fig.text(X0,Y0+HT+0.045,TT('valve 5a'),fontsize=10,color=MUT,ha='left'); fig.text(X1,Y0+HT+0.045,TT('beach end'),fontsize=10,color=MUT,ha='right')
for i,(d,t,sub,kind,h,lab) in enumerate(rows):
    y=Y0-i*DY; ax=fig.add_axes([X0,y,X1-X0,HT]); ax.set_xlim(0,END); ax.set_ylim(0,1); ax.set_yticks([]); ax.set_xticks([])
    [sp.set_color('#c9d8da') for sp in ax.spines.values()]
    if kind=='heat':
        ax.imshow((h/h.max()*(0.4 if i==0 else 1))[None,:],aspect='auto',cmap=cm,extent=[0,e[-1],0,1],vmin=0,vmax=1,interpolation='nearest'); ax.set_xlim(0,END)
        if i>1: ax.axvline(HOLE,color=INK,lw=1,ls=':')
    elif kind=='sat':
        ax.axhspan(0,1,color=BG); ax.axvspan(SAT[0],SAT[1],facecolor='#bfe3c6',edgecolor=GRN,hatch='///',lw=1)
        ax.text(sum(SAT)/2,0.5,TT('faint hint'),ha='center',va='center',fontsize=10.5,fontweight='bold',color='#17603a',bbox=dict(fc='white',ec='none',alpha=.8,pad=1.5))
        for n in NAT: ax.plot([min(n,END-12)],[0.5],'o',ms=11,mfc='none',mec=GRN,mew=2)
        ax.text(NAT[0]-18,0.5,TT('green every dry season (natural)'),ha='right',va='center',fontsize=9,color=MUT)
    else:
        ax.axhspan(0,1,color=BG); ax.axvspan(HOLE-6,HOLE+6,color='#a3122b')
        ax.annotate(TT('the leak'),xy=(HOLE,0.5),xytext=(HOLE+60,0.5),va='center',fontsize=11.5,fontweight='bold',color='#a3122b',arrowprops=dict(arrowstyle='->',color='#a3122b'))
        ax.set_xticks([0,200,400,600,800,1000]); ax.tick_params(colors=MUT,labelsize=10); ax.set_xlabel(TT('metres past valve 5a'),color=MUT,fontsize=10.5)
    ax.set_title(lab,loc='right',fontsize=10.5,color=INK,pad=4)
    fig.text(0.03,y+0.05,TT(d),fontsize=16,fontweight='bold',color=ACC); fig.text(0.03,y+0.022,TT(t),fontsize=11,fontweight='bold',color=INK)
    fig.text(0.03,y-0.004,TT(sub),fontsize=9.5,color=MUT)
fig.text(0.03,0.038,TT('Models: Monte Carlo simulations of the pipe hydraulics, varying ground heights, gauge error, pipe size, leak size and night use.'),fontsize=9,color=MUT)
fig.text(0.03,0.014,TT('Satellite: greenness of the roadside in dry-season images; December is too green to show much, so it will be run again in February and March.'),fontsize=9,color=MUT)
fig.savefig('narrowing-%s.png'%LANG); print(LANG,'ok')
