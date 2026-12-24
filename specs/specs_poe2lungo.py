A=[0, 10.4, 19.7, 33.0, 41.7, 50.067, 62.2, 74.433, 82.833, 91.3, 102.833, 112.967, 126.267, 136.767, 152.7, 163.133, 175.1]
S=dict(key='poe2_atto1_lungo',scenes=[
 dict(kind='title'),
 dict(kind='art',art='river',zone='THE RIVERBANK',tag='BOSS',lines=[('y','THE BLOATED MILLER'),('w','Segui il fiume e sconfiggilo'),('c','Arrivi in città: Clearfell Encampment')]),
 dict(kind='art',art='beira',zone='CLEARFELL',tag='BONUS 1',got=0,new=1,at=9.5,lines=[('y','BEIRA OF THE ROTTEN PACK'),('w','Usa la testa che lascia'),('c','+10% resistenza al freddo')]),
 dict(kind='art',art='burrow',zone='MUD BURROW',tag='FACOLTATIVO',got=1,lines=[('y','THE DEVOURER'),('w','La missione ti dà oro'),('c','e una gemma di supporto')]),
 dict(kind='art',art='soul',zone='THE GRELWOOD',tag='MISSIONE',got=1,lines=[('y',"L'ALBERO DELLE ANIME"),('w',"Devi liberare l'Hooded One"),('c','Prima però passa dalla Red Vale')]),
 dict(kind='art',art='obelisk',zone='THE RED VALE',tag='BOSS',got=1,lines=[('y','THE RUST KING'),('w','Attiva i 3 obelischi'),('w','Elimina prima i guerrieri che evoca'),('c','Poi porta tutto a Renly')]),
 dict(kind='art',art='keys',zone='CEMETERY OF THE ETERNALS',tag='BOSS',got=1,lines=[('y','ASINIA E DRAVEN'),('w','Due tombe, due pezzi di chiave'),('c',"L'ordine lo scegli tu")]),
 dict(kind='art',art='lachlann',zone='CEMETERY OF THE ETERNALS',tag='BOSS',got=1,lines=[('y','LACHLANN'),('w','Usa anche attacchi di ghiaccio'),('c','Resta sempre in movimento')]),
 dict(kind='art',art='crowbell',zone='HUNTING GROUNDS',tag='BONUS 2',got=1,new=1,at=5.5,lines=[('y','THE CROWBELL'),('w','Lascia un libro: usalo'),('c','+2 punti passiva per i set di armi')]),
 dict(kind='art',art='mists',zone='FREYTHORN',tag='BONUS 3',got=2,new=1,at=9.5,lines=[('y','THE KING IN THE MISTS'),('w','Attiva gli altari rituali'),('w','Usa il teschio che ottieni'),('c','+30 Spirito')]),
 dict(kind='art',art='lute',zone='OGHAM FARMLANDS',tag='BONUS 4',got=3,new=1,at=7,lines=[('y','IL LIUTO DI UNA'),('w','Cercalo in una capanna'),('w','Riportalo a Una in città'),('c','+2 punti passiva per i set di armi')]),
 dict(kind='art',art='axe',zone='OGHAM VILLAGE',tag='BOSS',got=4,lines=[('y','THE EXECUTIONER'),('w','Elimina i rinforzi'),('w','Allontanati quando carica'),('c','Prendi gli attrezzi di Renly')]),
 dict(kind='art',art='candle',zone='OGHAM MANOR',tag='BONUS 5',got=4,new=1,at=8,lines=[('y','CANDLEMASS'),('w','Sconfiggilo e usa la sua essenza'),('c','+20 vita massima')]),
 dict(kind='art',art='geonor',zone='OGHAM MANOR',tag='BOSS FINALE',got=5,lines=[('y','COUNT GEONOR'),('w','Danni da freddo'),('w','Nella nebbia: uccidi i mostri e ricarica le fiale'),('c','Poi diventa un lupo')]),
 dict(kind='recap',zone='RIEPILOGO'),
 dict(kind='bell'),
])
for i,s in enumerate(S['scenes']): s['d']=round(A[i+1]-A[i],2)
