import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

#Funzione della distribusione gaussiana
def G(x, A, mu, sigma):
    return A * np.exp(-(x - mu)**2 / (2.0 * sigma**2))

#Nome del file contenente i dati
filename="run214_2612031738.tdc"

i=0

#Conta del numero di rige presenti nel file (Nel file va rimossa l'ultima riga)
with open(filename, "r") as f:
    for line in f:
        i+=1
a=[]

#Inserire in un array i dati dal file
#Il file è formattato nel seguente modo "8%d8%d8%d\n"
with open(filename, "r") as f:
    for line in f:
        a.append([int(line[0:8]),int(line[8:16]),int(line[16:24])])

#Trasformare l'array in un Numpy array
A=np.array(a)

#Determinare il numero di eventi
num_columns=np.max(A[:, 0])
#Determinare il numero di canali interessati
num_rows=np.max(A[:, 1])-32+1

#Crere una matrice in cui inserire i dati di tempo in funzione dell'evento e del canale
Data_matrix=np.zeros((num_rows,num_columns))
#Determinare il numero di iterazioni da compiere per riempire la matrice dei dati
iterations=np.shape(A)[0]

#Riempire la matrice dei dati
for k in range(iterations):
    #Identificare la riga in cui inserire il dato, in  questo caso si tratta del canale di riferimento 
    #es. ch32 -> 0, ch48 -> 16
    i=A[k,1]-32
    #Identificare la colonna in cui inserire il dato, in questo caso si identifica l'evento preso in considerazione, 
    #poichè si tratta di un array il numero di evento viene scalato di 1, es. 1 -> 0 
    j=A[k,0]-1
    #Poichè vi possono essere ulteriori segnali da uno stesso canale all'interno di uno stesso evento,
    #si prende il primo che ha inoltre il valore più basso, quindi si inserisce il dato se solo se la cella è libera,
    #ovvero se il valore è ancora 0
    if Data_matrix[i,j]==0:
        Data_matrix[i,j]=A[k,2]    
    
print("Parte 1\n")



#Si crea una copia della matrice dati con i dati non puliti in caso fosse necessario un utilizzo in seguito 
Data_copy0=np.copy(Data_matrix)

#Si inizia con una prima pulizia dei dati

#Rimozione degli eventi in cui non vi è il segnale dal trigger (ch36 -> row 4)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]==0),1) 

#Rimozione degli eventi in cui il trigger (ch36) non sia in un determinato intervallo di tempo ragionevole [450,700]
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]>700),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]<450),1)

#Rimozione degli eventi in cui il il segnale dello scintillatore 1 (ch32) 
#non sia in un determinato intervallo di tempo ragionevole [450,700]
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[0]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[0]>700),1)

#Rimozione degli eventi in cui il il segnale dello scintillatore 2 (ch33) 
#non sia in un determinato intervallo di tempo ragionevole [450,700]
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[1]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[1]>700),1)

#Rimozione degli eventi in cui il il segnale dello scintillatore 3 (ch34) 
#non sia in un determinato intervallo di tempo ragionevole [450,700]
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[2]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[2]>700),1)

#Rimozione degli eventi in cui il il segnale dello scintillatore 4 (ch35) 
#non sia in un determinato intervallo di tempo ragionevole [450,700]
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[3]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[3]>700),1)




#Si crea una copia della matrice dati con i dati puliti, dopo questa prima pulizia
#in caso fosse necessario un utilizzo in seguito 
Data_copy1=np.copy(Data_matrix)

#Prendere i dati dalla matrice dati per i singoli canali 
ch32=Data_matrix[0] #Scintillatore 1
ch33=Data_matrix[1] #Scintillatore 2
ch34=Data_matrix[2] #Scintillatrre 3
ch35=Data_matrix[3] #Scinitllatore 4
ch36=Data_matrix[4] #Trigger

#Dati provenienti dalla camera
ch48=Data_matrix[16]
ch49=Data_matrix[17]
ch50=Data_matrix[18]
ch51=Data_matrix[19]
ch52=Data_matrix[20]
ch53=Data_matrix[21]
ch54=Data_matrix[22]
ch55=Data_matrix[23]

#Adesso si determina il numero di eventi per cui si ha un segnale dalla camera
hit1=np.logical_or(ch48!=0,ch49!=0)
hit2=np.logical_or(ch50!=0,ch51!=0)
hit3=np.logical_or(ch52!=0,ch53!=0)
hit4=np.logical_or(ch54!=0,ch55!=0)

Hit1=np.logical_or(hit1,hit2)
Hit2=np.logical_or(hit3,hit4)

hit=np.logical_or(Hit1,Hit2)

#Determinare il numero di eventi totali in cui vi è un trigger
triggers=int(Data_matrix.shape[1])
#Determinare il numero di eventi che la camera ha registrato
analized=int(np.sum(hit))

#Calcolo dell'efficienza della camera
efficiency=analized/triggers

print(f"Efficiency: {efficiency:.4f}\n")

#Si determinano il numero di hit per singolo canale
hit48=np.sum(ch48!=0)
hit49=np.sum(ch49!=0)
hit50=np.sum(ch50!=0)
hit51=np.sum(ch51!=0)
hit52=np.sum(ch52!=0)
hit53=np.sum(ch53!=0)
hit54=np.sum(ch54!=0)
hit55=np.sum(ch55!=0)

ch_list=[48,49,50,51,52,53,54,55]
hit_list=[hit48,hit49,hit50,hit51,hit52,hit53,hit54,hit55]

print("Hit per canale")

for i in range(len(ch_list)):
    print(f"{ch_list[i]:d}: {hit_list[i]:d}")
print("")

#Si disegna l'istogramma in cui si fappresenta il numero di hit in funzione del canale
plt.figure()
plt.title("Event Counts")
plt.bar(ch_list, hit_list, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()


#Si calcola il tempo medio dei tempi dei segnali degli scintillatori come punto di rifermento
T_m=(ch32+ch33+ch34+ch35)/4

#Si sottrae il tempo medio ai tempi del trigger (ch36)
hist_ch36=ch36-T_m

#Si disegna l'istogramma della distibuzione dei tempi
plt.figure()
plt.title("Triggers")
#Dall'istogramma prendo il numero di hit per bin e i separatori dei bin
counts36, edges36, patches36 = plt.hist(hist_ch36, 50,range=(60,110), edgecolor="black",linewidth=1, alpha=1)

#Fit gaussiano dell'istogramma
#Determino il centro dei bin
centers36 = 0.5 * (edges36[:-1] + edges36[1:])
#Determino i dati all'interno del range riportato in istogramma
mask36=np.logical_or(hist_ch36<60,hist_ch36>110)
#E li estraggo dall0array originale
data36=np.delete(hist_ch36,np.where(mask36))

#Impongo un passo base per il metodo di ottimizzazione 
#Prendo in considerazione il massimno di hit misurati in un bin,
#la media dei dati nel range, la deviazione standard dei dati nel range
p036 = [counts36.max(), np.mean(data36), np.std(data36)]
#Tramite metodo di ottimizzazine della curva si determinano a parametri ottimali e gli errori associati
popt36, pcov36 = curve_fit(G, centers36, counts36, p0=p036,sigma=np.sqrt(counts36.max()))
A_fit36, mu_fit36, sigma_fit36 = popt36
perr36 = np.sqrt(np.diag(pcov36))   
#Disegno la curva del fit
x36 = np.linspace(edges36[0], edges36[-1], 500)
plt.plot(x36, G(x36, *popt36), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()
#Lo stesso ragionamento è applicato agli isotgrammi successivi

print("Fit gaussiano del trigger (ch36)")
print(f"Fattore di scala: ({A_fit36:.4f} ± {perr36[0]:.4f})")
print(f"Media: ({mu_fit36:.4f} ± {perr36[1]:.4f})")
print(f"Std: ({sigma_fit36:.4f} ± {perr36[2]:.4f})")
print("")

#Dai canali elimino le caselle in cui non vi è stato inserito un valore (dove negli array si ha 0 nella casella)
ch48_cleaned=np.delete(ch48,np.where(ch48==0))
#Eliminto le caselle corrispondenti anche nell'array dei tempi medi
T_m_48=np.delete(T_m,np.where(ch48==0))
#Sottraggo l'array dei tempi medi all'array dei dati del canale ripulito
hist_ch48=ch48_cleaned-T_m_48

#Questo ragionamento viene applicato anche agli altri canali e in tutti casi succesivi

ch49_cleaned=np.delete(ch49,np.where(ch49==0))
T_m_49=np.delete(T_m,np.where(ch49==0))
hist_ch49=ch49_cleaned-T_m_49

ch50_cleaned=np.delete(ch50,np.where(ch50==0))
T_m_50=np.delete(T_m,np.where(ch50==0))
hist_ch50=ch50_cleaned-T_m_50

ch51_cleaned=np.delete(ch51,np.where(ch51==0))
T_m_51=np.delete(T_m,np.where(ch51==0))
hist_ch51=ch51_cleaned-T_m_51

ch52_cleaned=np.delete(ch52,np.where(ch52==0))
T_m_52=np.delete(T_m,np.where(ch52==0))
hist_ch52=ch52_cleaned-T_m_52

ch53_cleaned=np.delete(ch53,np.where(ch53==0))
T_m_53=np.delete(T_m,np.where(ch53==0))
hist_ch53=ch53_cleaned-T_m_53

ch54_cleaned=np.delete(ch54,np.where(ch54==0))
T_m_54=np.delete(T_m,np.where(ch54==0))
hist_ch54=ch54_cleaned-T_m_54

ch55_cleaned=np.delete(ch55,np.where(ch55==0))
T_m_55=np.delete(T_m,np.where(ch55==0))
hist_ch55=ch55_cleaned-T_m_55

#Adesso disegno gli istogrammi delle distribuzioni dei tempi per singolo canale range [-50,100]
plt.figure(figsize=(24,12))

#Il grafico è suddiviso in vari subplot per singolo canale
plt.subplot(241)
plt.title("CH 48")

counts48, edges48, patches48 = plt.hist(hist_ch48, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers48 = 0.5 * (edges48[:-1] + edges48[1:])
mask48=np.logical_or(hist_ch48<-50,hist_ch48>100)
data48=np.delete(hist_ch48,np.where(mask48))

p048 = [counts48.max(), np.mean(data48), np.std(data48)]
popt48, pcov48 = curve_fit(G, centers48, counts48, p0=p048,sigma=np.sqrt(counts48.max()))
A_fit48, mu_fit48, sigma_fit48 = popt48
perr48 = np.sqrt(np.diag(pcov48))   

x48 = np.linspace(edges48[0], edges48[-1], 500)
plt.plot(x48, G(x48, *popt48), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch48")
print(f"Fattore di scala: ({A_fit48:.4f} ± {perr48[0]:.4f})")
print(f"Media: ({mu_fit48:.4f} ± {perr48[1]:.4f})")
print(f"Std: ({sigma_fit48:.4f} ± {perr48[2]:.4f})")
print("")

plt.subplot(242)
plt.title("CH 49")
counts49, edges49, patches49 = plt.hist(hist_ch49, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers49 = 0.5 * (edges49[:-1] + edges49[1:])
mask49=np.logical_or(hist_ch49<-50,hist_ch49>100)
data49=np.delete(hist_ch49,np.where(mask49))

p049 = [counts49.max(), np.mean(data49), np.std(data49)]
popt49, pcov49 = curve_fit(G, centers49, counts49, p0=p049,sigma=np.sqrt(counts49.max()))
A_fit49, mu_fit49, sigma_fit49 = popt49
perr49 = np.sqrt(np.diag(pcov49))   

x49 = np.linspace(edges49[0], edges49[-1], 500)
plt.plot(x49, G(x49, *popt49), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch49")
print(f"Fattore di scala: ({A_fit49:.4f} ± {perr49[0]:.4f})")
print(f"Media: ({mu_fit49:.4f} ± {perr49[1]:.4f})")
print(f"Std: ({sigma_fit49:.4f} ± {perr49[2]:.4f})")
print("")

plt.subplot(243)
plt.title("CH 50")
counts50, edges50, patches50 = plt.hist(hist_ch50, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers50 = 0.5 * (edges50[:-1] + edges50[1:])
mask50=np.logical_or(hist_ch50<-50,hist_ch50>100)
data50=np.delete(hist_ch50,np.where(mask50))

p050 = [counts50.max(), np.mean(data50), np.std(data50)]
popt50, pcov50 = curve_fit(G, centers50, counts50, p0=p050,sigma=np.sqrt(counts50.max()))
A_fit50, mu_fit50, sigma_fit50 = popt50
perr50 = np.sqrt(np.diag(pcov50))   

x50 = np.linspace(edges50[0], edges50[-1], 500)
plt.plot(x50, G(x50, *popt50), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch50")
print(f"Fattore di scala: ({A_fit50:.4f} ± {perr50[0]:.4f})")
print(f"Media: ({mu_fit50:.4f} ± {perr50[1]:.4f})")
print(f"Std: ({sigma_fit50:.4f} ± {perr50[2]:.4f})")
print("")

plt.subplot(244)
plt.title("CH 51")
counts51, edges51, patches51 = plt.hist(hist_ch51, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers51 = 0.5 * (edges51[:-1] + edges51[1:])
mask51=np.logical_or(hist_ch51<-50,hist_ch51>100)
data51=np.delete(hist_ch51,np.where(mask51))

p051 = [counts51.max(), np.mean(data51), np.std(data51)]
popt51, pcov51 = curve_fit(G, centers51, counts51, p0=p051,sigma=np.sqrt(counts51.max()))
A_fit51, mu_fit51, sigma_fit51 = popt51
perr51 = np.sqrt(np.diag(pcov51))   

x51 = np.linspace(edges51[0], edges51[-1], 500)
plt.plot(x51, G(x51, *popt51), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch51")
print(f"Fattore di scala: ({A_fit51:.4f} ± {perr51[0]:.4f})")
print(f"Media: ({mu_fit51:.4f} ± {perr51[1]:.4f})")
print(f"Std: ({sigma_fit51:.4f} ± {perr51[2]:.4f})")
print("")

plt.subplot(245)
plt.title("CH 52")
counts52, edges52, patches52 = plt.hist(hist_ch52, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers52 = 0.5 * (edges52[:-1] + edges52[1:])
mask52=np.logical_or(hist_ch52<-50,hist_ch52>100)
data52=np.delete(hist_ch52,np.where(mask52))

p052 = [counts52.max(), np.mean(data52), np.std(data52)]
popt52, pcov52 = curve_fit(G, centers52, counts52, p0=p052,sigma=np.sqrt(counts52.max()))
A_fit52, mu_fit52, sigma_fit52 = popt52
perr52 = np.sqrt(np.diag(pcov52))   

x52 = np.linspace(edges52[0], edges52[-1], 500)
plt.plot(x52, G(x52, *popt52), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch52")
print(f"Fattore di scala: ({A_fit52:.4f} ± {perr52[0]:.4f})")
print(f"Media: ({mu_fit52:.4f} ± {perr52[1]:.4f})")
print(f"Std: ({sigma_fit52:.4f} ± {perr52[2]:.4f})")
print("")

plt.subplot(246)
plt.title("CH 53")
counts53, edges53, patches53 = plt.hist(hist_ch53, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers53 = 0.5 * (edges53[:-1] + edges53[1:])
mask53=np.logical_or(hist_ch53<-50,hist_ch53>100)
data53=np.delete(hist_ch53,np.where(mask53))

p053 = [counts53.max(), np.mean(data53), np.std(data53)]
popt53, pcov53 = curve_fit(G, centers53, counts53, p0=p053,sigma=np.sqrt(counts53.max()))
A_fit53, mu_fit53, sigma_fit53 = popt53
perr53 = np.sqrt(np.diag(pcov53))   

x53 = np.linspace(edges53[0], edges53[-1], 500)
plt.plot(x53, G(x53, *popt53), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit53:.4f} ± {perr53[0]:.4f})")
print(f"Media: ({mu_fit53:.4f} ± {perr53[1]:.4f})")
print(f"Std: ({sigma_fit53:.4f} ± {perr53[2]:.4f})")
print("")

plt.subplot(247)
plt.title("CH 54")
counts54, edges54, patches54 = plt.hist(hist_ch54, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers54 = 0.5 * (edges54[:-1] + edges54[1:])
mask54=np.logical_or(hist_ch54<-50,hist_ch54>100)
data54=np.delete(hist_ch54,np.where(mask54))

p054 = [counts54.max(), np.mean(data54), np.std(data54)]
popt54, pcov54 = curve_fit(G, centers54, counts54, p0=p054,sigma=np.sqrt(counts54.max()))
A_fit54, mu_fit54, sigma_fit54 = popt54
perr54 = np.sqrt(np.diag(pcov54))   

x54 = np.linspace(edges54[0], edges54[-1], 500)
plt.plot(x54, G(x54, *popt54), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch54")
print(f"Fattore di scala: ({A_fit54:.4f} ± {perr54[0]:.4f})")
print(f"Media: ({mu_fit54:.4f} ± {perr54[1]:.4f})")
print(f"Std: ({sigma_fit54:.4f} ± {perr54[2]:.4f})")
print("")

plt.subplot(248)
plt.title("CH 55")
counts55, edges55, patches55 = plt.hist(hist_ch55, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers55 = 0.5 * (edges55[:-1] + edges55[1:])
mask55=np.logical_or(hist_ch55<-50,hist_ch55>100)
data55=np.delete(hist_ch55,np.where(mask55))

p055 = [counts55.max(), np.mean(data55), np.std(data55)]
popt55, pcov55 = curve_fit(G, centers55, counts55, p0=p055,sigma=np.sqrt(counts55.max()))
A_fit55, mu_fit55, sigma_fit55 = popt55
perr55 = np.sqrt(np.diag(pcov55))   

x55 = np.linspace(edges55[0], edges55[-1], 500)
plt.plot(x55, G(x55, *popt55), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch50")
print(f"Fattore di scala: ({A_fit55:.4f} ± {perr55[0]:.4f})")
print(f"Media: ({mu_fit55:.4f} ± {perr55[1]:.4f})")
print(f"Std: ({sigma_fit55:.4f} ± {perr55[2]:.4f})")
print("")

plt.show()

#####################################################################################################################

print("Parte 2\n")

#In questo caso oltre la pulizia iniziale si eliminano gli eventi in cui più camere inviano un segnale 
#nello stesso evento

#Si determina quando il canale manda un segnale
hitA=ch48!=0
hitB=ch49!=0
hitC=ch50!=0
hitD=ch51!=0
hitE=ch52!=0
hitF=ch53!=0
hitG=ch54!=0
hitH=ch55!=0

#Si determina il numero di segnali per evento
HitSum=hitA.astype(int)+hitB.astype(int)+hitC.astype(int)+hitD.astype(int)+hitE.astype(int)+hitF.astype(int)+hitG.astype(int)+hitH.astype(int)
#Si crea una maschera per l'eliminazione dati.
mask=HitSum>1
#Si eliminano gli eventi per cui più camere inviano un segnale nello stesso evento
Data_matrix=np.delete(Data_matrix,np.where(mask),1)

#Si crea una copia della matrice appena ripulita nel caso in cui serva per per operazioni successive
Data_copy2=np.copy(Data_matrix)

ch32b=Data_matrix[0]
ch33b=Data_matrix[1]
ch34b=Data_matrix[2]
ch35b=Data_matrix[3]
ch36b=Data_matrix[4]


ch48b=Data_matrix[16]
ch49b=Data_matrix[17]
ch50b=Data_matrix[18]
ch51b=Data_matrix[19]
ch52b=Data_matrix[20]
ch53b=Data_matrix[21]
ch54b=Data_matrix[22]
ch55b=Data_matrix[23]

hit1b=np.logical_or(ch48b!=0,ch49b!=0)
hit2b=np.logical_or(ch50b!=0,ch51b!=0)
hit3b=np.logical_or(ch52b!=0,ch53b!=0)
hit4b=np.logical_or(ch54b!=0,ch55b!=0)

Hit1b=np.logical_or(hit1b,hit2b)
Hit2b=np.logical_or(hit3b,hit4b)

hitb=np.logical_or(Hit1b,Hit2b)

triggersb=int(Data_matrix.shape[1])
analizedb=int(np.sum(hitb))

efficiencyb=analizedb/triggersb

print(f"Efficiency: {efficiencyb:.4f}\n")

hit48b=np.sum(ch48b!=0)
hit49b=np.sum(ch49b!=0)
hit50b=np.sum(ch50b!=0)
hit51b=np.sum(ch51b!=0)
hit52b=np.sum(ch52b!=0)
hit53b=np.sum(ch53b!=0)
hit54b=np.sum(ch54b!=0)
hit55b=np.sum(ch55b!=0)

ch_listb=[48,49,50,51,52,53,54,55]
hit_listb=[hit48b,hit49b,hit50b,hit51b,hit52b,hit53b,hit54b,hit55b]

print("Hit per canale")

for i in range(len(ch_list)):
    print(f"{ch_listb[i]:<d}: {hit_listb[i]:>d}")
print("")

plt.figure()
plt.title("Event Counts b")
plt.bar(ch_listb, hit_listb, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

T_mb=(ch32b+ch33b+ch34b+ch35b)/4

hist_ch36b=ch36b-T_mb

plt.figure()
plt.title("Triggers b")
counts36b, edges36b, patches36b = plt.hist(hist_ch36b, 50,range=(60,110), edgecolor="black",linewidth=1, alpha=1)

centers36b = 0.5 * (edges36b[:-1] + edges36b[1:])
mask36b=np.logical_or(hist_ch36b<60,hist_ch36b>110)
data36b=np.delete(hist_ch36b,np.where(mask36b))

p036b = [counts36b.max(), np.mean(data36b), np.std(data36b)]
popt36b, pcov36b = curve_fit(G, centers36b, counts36b, p0=p036b,sigma=np.sqrt(counts36b.max()))
A_fit36b, mu_fit36b, sigma_fit36b = popt36b
perr36b = np.sqrt(np.diag(pcov36b))   

x36b = np.linspace(edges36b[0], edges36b[-1], 500)
plt.plot(x36b, G(x36b, *popt36b), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

print("Fit gaussiano del trigger (ch36)")
print(f"Fattore di scala: ({A_fit36b:.4f} ± {perr36b[0]:.4f})")
print(f"Media: ({mu_fit36b:.4f} ± {perr36b[1]:.4f})")
print(f"Std: ({sigma_fit36b:.4f} ± {perr36b[2]:.4f})")
print("")

ch48b_cleaned=np.delete(ch48b,np.where(ch48b==0))
T_m_48b=np.delete(T_mb,np.where(ch48b==0))
hist_ch48b=ch48b_cleaned-T_m_48b

ch49b_cleaned=np.delete(ch49b,np.where(ch49b==0))
T_m_49b=np.delete(T_mb,np.where(ch49b==0))
hist_ch49b=ch49b_cleaned-T_m_49b

ch50b_cleaned=np.delete(ch50b,np.where(ch50b==0))
T_m_50b=np.delete(T_mb,np.where(ch50b==0))
hist_ch50b=ch50b_cleaned-T_m_50b

ch51b_cleaned=np.delete(ch51b,np.where(ch51b==0))
T_m_51b=np.delete(T_mb,np.where(ch51b==0))
hist_ch51b=ch51b_cleaned-T_m_51b

ch52b_cleaned=np.delete(ch52b,np.where(ch52b==0))
T_m_52b=np.delete(T_mb,np.where(ch52b==0))
hist_ch52b=ch52b_cleaned-T_m_52b

ch53b_cleaned=np.delete(ch53b,np.where(ch53b==0))
T_m_53b=np.delete(T_mb,np.where(ch53b==0))
hist_ch53b=ch53b_cleaned-T_m_53b

ch54b_cleaned=np.delete(ch54b,np.where(ch54b==0))
T_m_54b=np.delete(T_mb,np.where(ch54b==0))
hist_ch54b=ch54b_cleaned-T_m_54b

ch55b_cleaned=np.delete(ch55b,np.where(ch55b==0))
T_m_55b=np.delete(T_mb,np.where(ch55b==0))
hist_ch55b=ch55b_cleaned-T_m_55b



plt.figure(figsize=(24,12))

plt.subplot(241)
plt.title("CH 48b")
counts48b, edges48b, patches48b = plt.hist(hist_ch48b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers48b = 0.5 * (edges48b[:-1] + edges48b[1:])
mask48b=np.logical_or(hist_ch48b<-50,hist_ch48b>100)
data48b=np.delete(hist_ch48b,np.where(mask48b))

p048b = [counts48b.max(), np.mean(data48b), np.std(data48b)]
popt48b, pcov48b = curve_fit(G, centers48b, counts48b, p0=p048b,sigma=np.sqrt(counts48b.max()))
A_fit48b, mu_fit48b, sigma_fit48b = popt48b
perr48b = np.sqrt(np.diag(pcov48b))   

x48b = np.linspace(edges48b[0], edges48b[-1], 500)
plt.plot(x48b, G(x48b, *popt48b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch48")
print(f"Fattore di scala: ({A_fit48b:.4f} ± {perr48b[0]:.4f})")
print(f"Media: ({mu_fit48b:.4f} ± {perr48b[1]:.4f})")
print(f"Std: ({sigma_fit48b:.4f} ± {perr48b[2]:.4f})")
print("")

plt.subplot(242)
plt.title("CH 49b")
counts49b, edges49b, patches49b = plt.hist(hist_ch49b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers49b = 0.5 * (edges49b[:-1] + edges49b[1:])
mask49b=np.logical_or(hist_ch49b<-50,hist_ch49b>100)
data49b=np.delete(hist_ch49b,np.where(mask49b))

p049b = [counts49b.max(), np.mean(data49b), np.std(data49b)]
popt49b, pcov49b = curve_fit(G, centers49b, counts49b, p0=p049b,sigma=np.sqrt(counts49b.max()))
A_fit49b, mu_fit49b, sigma_fit49b = popt49b
perr49b = np.sqrt(np.diag(pcov49b))   

x49b = np.linspace(edges49b[0], edges49b[-1], 500)
plt.plot(x49b, G(x49b, *popt49b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch49")
print(f"Fattore di scala: ({A_fit49b:.4f} ± {perr49b[0]:.4f})")
print(f"Media: ({mu_fit49b:.4f} ± {perr49b[1]:.4f})")
print(f"Std: ({sigma_fit49b:.4f} ± {perr49b[2]:.4f})")
print("")

plt.subplot(243)
plt.title("CH 50b")
counts50b, edges50b, patches50b = plt.hist(hist_ch50b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers50b = 0.5 * (edges50b[:-1] + edges50b[1:])
mask50b=np.logical_or(hist_ch50b<-50,hist_ch50b>100)
data50b=np.delete(hist_ch50b,np.where(mask50b))

p050b = [counts50b.max(), np.mean(data50b), np.std(data50b)]
popt50b, pcov50b = curve_fit(G, centers50b, counts50b, p0=p050b,sigma=np.sqrt(counts50b.max()))
A_fit50b, mu_fit50b, sigma_fit50b = popt50b
perr50b = np.sqrt(np.diag(pcov50b))   

x50b = np.linspace(edges50b[0], edges50b[-1], 500)
plt.plot(x50b, G(x50b, *popt50b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch50")
print(f"Fattore di scala: ({A_fit50b:.4f} ± {perr50b[0]:.4f})")
print(f"Media: ({mu_fit50b:.4f} ± {perr50b[1]:.4f})")
print(f"Std: ({sigma_fit50b:.4f} ± {perr50b[2]:.4f})")
print("")

plt.subplot(244)
plt.title("CH 51b")
counts51b, edges51b, patches51b = plt.hist(hist_ch51b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers51b = 0.5 * (edges51b[:-1] + edges51b[1:])
mask51b=np.logical_or(hist_ch51b<-50,hist_ch51b>100)
data51b=np.delete(hist_ch51b,np.where(mask51b))

p051b = [counts51b.max(), np.mean(data51b), np.std(data51b)]
popt51b, pcov51b = curve_fit(G, centers51b, counts51b, p0=p051b,sigma=np.sqrt(counts51b.max()))
A_fit51b, mu_fit51b, sigma_fit51b = popt51b
perr51b = np.sqrt(np.diag(pcov51b))   

x51b = np.linspace(edges51b[0], edges51b[-1], 500)
plt.plot(x51b, G(x51b, *popt51b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch51")
print(f"Fattore di scala: ({A_fit51b:.4f} ± {perr51b[0]:.4f})")
print(f"Media: ({mu_fit51b:.4f} ± {perr51b[1]:.4f})")
print(f"Std: ({sigma_fit51b:.4f} ± {perr51b[2]:.4f})")
print("")

plt.subplot(245)
plt.title("CH 52b")
counts52b, edges52b, patches52b = plt.hist(hist_ch52b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers52b = 0.5 * (edges52b[:-1] + edges52b[1:])
mask52b=np.logical_or(hist_ch52b<-50,hist_ch52b>100)
data52b=np.delete(hist_ch52b,np.where(mask52b))

p052b = [counts52b.max(), np.mean(data52b), np.std(data52b)]
popt52b, pcov52b = curve_fit(G, centers52b, counts52b, p0=p052b,sigma=np.sqrt(counts52b.max()))
A_fit52b, mu_fit52b, sigma_fit52b= popt52b
perr52b = np.sqrt(np.diag(pcov52b))   

x52b = np.linspace(edges52b[0], edges52b[-1], 500)
plt.plot(x52b, G(x52b, *popt52b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch52")
print(f"Fattore di scala: ({A_fit52b:.4f} ± {perr52b[0]:.4f})")
print(f"Media: ({mu_fit52b:.4f} ± {perr52b[1]:.4f})")
print(f"Std: ({sigma_fit52b:.4f} ± {perr52b[2]:.4f})")
print("")

plt.subplot(246)
plt.title("CH 53b")
counts53b, edges53b, patches53b = plt.hist(hist_ch53b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers53b = 0.5 * (edges53b[:-1] + edges53b[1:])
mask53b=np.logical_or(hist_ch53b<-50,hist_ch53b>100)
data53b=np.delete(hist_ch53b,np.where(mask53b))

p053b = [counts53b.max(), np.mean(data53b), np.std(data53b)]
popt53b, pcov53b = curve_fit(G, centers53b, counts53b, p0=p053b,sigma=np.sqrt(counts53b.max()))
A_fit53b, mu_fit53b, sigma_fit53b = popt53b
perr53b = np.sqrt(np.diag(pcov53b))   

x53b = np.linspace(edges53b[0], edges53b[-1], 500)
plt.plot(x53b, G(x53b, *popt53b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit53b:.4f} ± {perr53b[0]:.4f})")
print(f"Media: ({mu_fit53b:.4f} ± {perr53b[1]:.4f})")
print(f"Std: ({sigma_fit53b:.4f} ± {perr53b[2]:.4f})")
print("")

plt.subplot(247)
plt.title("CH 54b")
counts54b, edges54b, patches54b= plt.hist(hist_ch54b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers54b = 0.5 * (edges54b[:-1] + edges54b[1:])
mask54b=np.logical_or(hist_ch54b<-50,hist_ch54b>100)
data54b=np.delete(hist_ch54b,np.where(mask54b))

p054b = [counts54b.max(), np.mean(data54b), np.std(data54b)]
popt54b, pcov54b = curve_fit(G, centers54b, counts54b, p0=p054b,sigma=np.sqrt(counts54b.max()))
A_fit54b, mu_fit54b, sigma_fit54b = popt54b
perr54b = np.sqrt(np.diag(pcov54b))   

x54b = np.linspace(edges54b[0], edges54b[-1], 500)
plt.plot(x54b, G(x54b, *popt54b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch54")
print(f"Fattore di scala: ({A_fit54b:.4f} ± {perr54b[0]:.4f})")
print(f"Media: ({mu_fit54b:.4f} ± {perr54b[1]:.4f})")
print(f"Std: ({sigma_fit54b:.4f} ± {perr54b[2]:.4f})")
print("")

plt.subplot(248)
plt.title("CH 55b")
counts55b, edges55b, patches55b = plt.hist(hist_ch55b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers55b = 0.5 * (edges55b[:-1] + edges55b[1:])
mask55b=np.logical_or(hist_ch55b<-50,hist_ch55b>100)
data55b=np.delete(hist_ch55b,np.where(mask55b))

p055b = [counts55b.max(), np.mean(data55b), np.std(data55b)]
popt55b, pcov55b = curve_fit(G, centers55b, counts55b, p0=p055b,sigma=np.sqrt(counts55b.max()))
A_fit55b, mu_fit55b, sigma_fit55b = popt55b
perr55b = np.sqrt(np.diag(pcov55b))   

x55b = np.linspace(edges55b[0], edges55b[-1], 500)
plt.plot(x55b, G(x55b, *popt55b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch55")
print(f"Fattore di scala: ({A_fit55b:.4f} ± {perr55b[0]:.4f})")
print(f"Media: ({mu_fit55b:.4f} ± {perr55b[1]:.4f})")
print(f"Std: ({sigma_fit55b:.4f} ± {perr55b[2]:.4f})")
print("")

plt.show()

#################################################################################################################

print("Parte 3\n")

#In questo caso a partire dalla matrice dopo la prima pulizia eliminiamo i dati per cui i tempi riportati non sono
#nel range (-20,40)

#In questa condizione il range per l'istogramma non viene considerato poichè dato dalla selezione dati

#Si riprende la matrice dopo la prima pulizia
Data_matrix=np.copy(Data_copy1)

#Si calcolano i tempi medi a partire delle prime 4 righe della matrice
T_mC=(Data_matrix[0]+Data_matrix[1]+Data_matrix[2]+Data_matrix[3])/4

#Adesso si elimineranno gli eventi dei canali con il segnale non in tempo (-20,40)
#Si controlla che la casella non sia vuota per mancanza di dati
nonZero16=Data_matrix[16]!=0
#Si determina se il dato non è nel range voluto
X16=Data_matrix[16]-T_mC<-20
Y16=Data_matrix[16]-T_mC>40
notInTime16=np.logical_or(X16,Y16)
#Si crea la maschera per l'eliminazione degli eventi
#Si cerca che il dato sia presente (e qunidi diverso da 0) e che non sia in range
mask16=np.logical_and(nonZero16,notInTime16)
#Elimino gli eventi data la maschera
Data_matrix=np.delete(Data_matrix, np.where(mask16),1)
#Elimino gli eventi anche dall'array dei tempi medi
T_mC=np.delete(T_mC, np.where(mask16))

#Lo stesso ragionamento si applica alle altre righe e di consegeuenza agli altri canali

nonZero17=Data_matrix[17]!=0
X17=Data_matrix[17]-T_mC<-20
Y17=Data_matrix[17]-T_mC>40
notInTime17=np.logical_or(X17,Y17)
mask17=np.logical_and(nonZero17,notInTime17)
Data_matrix=np.delete(Data_matrix, np.where(mask17),1)
T_mC=np.delete(T_mC, np.where(mask17))

nonZero18=Data_matrix[18]!=0
X18=Data_matrix[18]-T_mC<-20
Y18=Data_matrix[18]-T_mC>40
notInTime18=np.logical_or(X18,Y18)
mask18=np.logical_and(nonZero18,notInTime18)
Data_matrix=np.delete(Data_matrix, np.where(mask18),1)
T_mC=np.delete(T_mC, np.where(mask18))

nonZero19=Data_matrix[19]!=0
X19=Data_matrix[19]-T_mC<-20
Y19=Data_matrix[19]-T_mC>40
notInTime19=np.logical_or(X19,Y19)
mask19=np.logical_and(nonZero19,notInTime19)
Data_matrix=np.delete(Data_matrix, np.where(mask19),1)
T_mC=np.delete(T_mC, np.where(mask19))

nonZero20=Data_matrix[20]!=0
X20=Data_matrix[20]-T_mC<-20
Y20=Data_matrix[20]-T_mC>40
notInTime20=np.logical_or(X20,Y20)
mask20=np.logical_and(nonZero20,notInTime20)
Data_matrix=np.delete(Data_matrix, np.where(mask20),1)
T_mC=np.delete(T_mC, np.where(mask20))

nonZero21=Data_matrix[21]!=0
X21=Data_matrix[21]-T_mC<-20
Y21=Data_matrix[21]-T_mC>40
notInTime21=np.logical_or(X21,Y21)
mask21=np.logical_and(nonZero21,notInTime21)
Data_matrix=np.delete(Data_matrix, np.where(mask21),1)
T_mC=np.delete(T_mC, np.where(mask21))

nonZero22=Data_matrix[22]!=0
X22=Data_matrix[22]-T_mC<-20
Y22=Data_matrix[22]-T_mC>40
notInTime22=np.logical_or(X22,Y22)
mask22=np.logical_and(nonZero22,notInTime22)
Data_matrix=np.delete(Data_matrix, np.where(mask22),1)
T_mC=np.delete(T_mC, np.where(mask22))

nonZero23=Data_matrix[23]!=0
X23=Data_matrix[23]-T_mC<-20
Y23=Data_matrix[23]-T_mC>40
notInTime23=np.logical_or(X23,Y23)
mask23=np.logical_and(nonZero23,notInTime23)
Data_matrix=np.delete(Data_matrix, np.where(mask23),1)
T_mC=np.delete(T_mC, np.where(mask23))

#Si crea una copia della matrice appena ripulita nel caso in cui serva per per operazioni successive
Data_copy3=np.copy(Data_matrix)

ch32c=Data_matrix[0]
ch33c=Data_matrix[1]
ch34c=Data_matrix[2]
ch35c=Data_matrix[3]
ch36c=Data_matrix[4]


ch48c=Data_matrix[16]
ch49c=Data_matrix[17]
ch50c=Data_matrix[18]
ch51c=Data_matrix[19]
ch52c=Data_matrix[20]
ch53c=Data_matrix[21]
ch54c=Data_matrix[22]
ch55c=Data_matrix[23]

hit1c=np.logical_or(ch48c!=0,ch49c!=0)
hit2c=np.logical_or(ch50c!=0,ch51c!=0)
hit3c=np.logical_or(ch52c!=0,ch53c!=0)
hit4c=np.logical_or(ch54c!=0,ch55c!=0)

Hit1c=np.logical_or(hit1c,hit2c)
Hit2c=np.logical_or(hit3c,hit4c)

hitc=np.logical_or(Hit1c,Hit2c)

triggersc=int(Data_matrix.shape[1])
analizedc=int(np.sum(hitc))

efiiciencyc=analizedc/triggersc

print(f"Efficiency: {efficiency:.4f}\n")

hit48c=np.sum(ch48c!=0)
hit49c=np.sum(ch49c!=0)
hit50c=np.sum(ch50c!=0)
hit51c=np.sum(ch51c!=0)
hit52c=np.sum(ch52c!=0)
hit53c=np.sum(ch53c!=0)
hit54c=np.sum(ch54c!=0)
hit55c=np.sum(ch55c!=0)

ch_listc=[48,49,50,51,52,53,54,55]
hit_listc=[hit48c,hit49c,hit50c,hit51c,hit52c,hit53c,hit54c,hit55c]

print("Hit per canale")

for i in range(len(ch_list)):
    print(f"{ch_listc[i]:d}: {hit_listc[i]:d}")
print("")

plt.figure()
plt.title("Event Counts c")
plt.bar(ch_listc, hit_listc, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

T_mc=(ch32c+ch33c+ch34c+ch35c)/4

hist_ch36c=ch36c-T_mc

plt.figure()
plt.title("Triggers c")
counts36c, edges36c, patches36c = plt.hist(hist_ch36c, 50,range=(60,110), edgecolor="black",linewidth=1, alpha=1)

centers36c = 0.5 * (edges36c[:-1] + edges36c[1:])
mask36c=np.logical_or(hist_ch36c<60,hist_ch36c>110)
data36c=np.delete(hist_ch36c,np.where(mask36c))

p036c = [counts36c.max(), np.mean(data36c), np.std(data36c)]
popt36c, pcov36c = curve_fit(G, centers36c, counts36c, p0=p036c,sigma=np.sqrt(counts36c.max()))
A_fit36c, mu_fit36c, sigma_fit36c = popt36c
perr36c = np.sqrt(np.diag(pcov36c))   

x36c = np.linspace(edges36c[0], edges36c[-1], 500)
plt.plot(x36c, G(x36c, *popt36c), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

print("Fit gaussiano del trigger (ch36)")
print(f"Fattore di scala: ({A_fit36c:.4f} ± {perr36c[0]:.4f})")
print(f"Media: ({mu_fit36c:.4f} ± {perr36c[1]:.4f})")
print(f"Std: ({sigma_fit36c:.4f} ± {perr36c[2]:.4f})")
print("")

ch48c_cleaned=np.delete(ch48c,np.where(ch48c==0))
T_m_48c=np.delete(T_mc,np.where(ch48c==0))
hist_ch48c=ch48c_cleaned-T_m_48c

ch49c_cleaned=np.delete(ch49c,np.where(ch49c==0))
T_m_49c=np.delete(T_mc,np.where(ch49c==0))
hist_ch49c=ch49c_cleaned-T_m_49c

ch50c_cleaned=np.delete(ch50c,np.where(ch50c==0))
T_m_50c=np.delete(T_mc,np.where(ch50c==0))
hist_ch50c=ch50c_cleaned-T_m_50c

ch51c_cleaned=np.delete(ch51c,np.where(ch51c==0))
T_m_51c=np.delete(T_mc,np.where(ch51c==0))
hist_ch51c=ch51c_cleaned-T_m_51c

ch52c_cleaned=np.delete(ch52c,np.where(ch52c==0))
T_m_52c=np.delete(T_mc,np.where(ch52c==0))
hist_ch52c=ch52c_cleaned-T_m_52c

ch53c_cleaned=np.delete(ch53c,np.where(ch53c==0))
T_m_53c=np.delete(T_mc,np.where(ch53c==0))
hist_ch53c=ch53c_cleaned-T_m_53c

ch54c_cleaned=np.delete(ch54c,np.where(ch54c==0))
T_m_54c=np.delete(T_mc,np.where(ch54c==0))
hist_ch54c=ch54c_cleaned-T_m_54c

ch55c_cleaned=np.delete(ch55c,np.where(ch55c==0))
T_m_55c=np.delete(T_mc,np.where(ch55c==0))
hist_ch55c=ch55c_cleaned-T_m_55c



plt.figure(figsize=(24,12))

plt.subplot(241)
plt.title("CH 48c")
counts48c, edges48c, patches48c = plt.hist(hist_ch48c, 50,edgecolor="black",linewidth=1, alpha=1)

centers48c = 0.5 * (edges48c[:-1] + edges48c[1:])
data48c=hist_ch48c

p048c = [counts48c.max(), np.mean(data48c), np.std(data48c)]
popt48c, pcov48c = curve_fit(G, centers48c, counts48c, p0=p048c,sigma=1)
A_fit48c, mu_fit48c, sigma_fit48c = popt48c
perr48c = np.sqrt(np.diag(pcov48c))   

x48c = np.linspace(edges48c[0], edges48c[-1], 500)
plt.plot(x48c, G(x48c, *popt48c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch48")
print(f"Fattore di scala: ({A_fit48c:.4f} ± {perr48c[0]:.4f})")
print(f"Media: ({mu_fit48c:.4f} ± {perr48c[1]:.4f})")
print(f"Std: ({sigma_fit48c:.4f} ± {perr48c[2]:.4f})")
print("")

plt.subplot(242)
plt.title("CH 49c")
counts49c, edges49c, patches49c = plt.hist(hist_ch49c, 50, edgecolor="black",linewidth=1, alpha=1)

centers49c = 0.5 * (edges49c[:-1] + edges49c[1:])

data49c=hist_ch49c

p049c = [counts49c.max(), np.mean(data49c), np.std(data49c)]
popt49c, pcov49c = curve_fit(G, centers49c, counts49c, p0=p049c,sigma=np.sqrt(counts48c.max()))
A_fit49c, mu_fit49c, sigma_fit49c = popt49c
perr49c = np.sqrt(np.diag(pcov49c))   

x49c = np.linspace(edges49c[0], edges49c[-1], 500)
plt.plot(x49c, G(x49c, *popt49c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch49")
print(f"Fattore di scala: ({A_fit49c:.4f} ± {perr49c[0]:.4f})")
print(f"Media: ({mu_fit49c:.4f} ± {perr49c[1]:.4f})")
print(f"Std: ({sigma_fit49c:.4f} ± {perr49c[2]:.4f})")
print("")

plt.subplot(243)
plt.title("CH 50c")
counts50c, edges50c, patches50c = plt.hist(hist_ch50c, 50, edgecolor="black",linewidth=1, alpha=1)

centers50c = 0.5 * (edges50c[:-1] + edges50c[1:])

data50c=hist_ch50c

p050c = [counts50c.max(), np.mean(data50c), np.std(data50c)]
popt50c, pcov50c = curve_fit(G, centers50c, counts50c, p0=p050c,sigma=np.sqrt(counts49c.max()))
A_fit50c, mu_fit50c, sigma_fit50c = popt50c
perr50c = np.sqrt(np.diag(pcov50c))   

x50c = np.linspace(edges50c[0], edges50c[-1], 500)
plt.plot(x50c, G(x50c, *popt50c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch50")
print(f"Fattore di scala: ({A_fit50c:.4f} ± {perr50c[0]:.4f})")
print(f"Media: ({mu_fit50c:.4f} ± {perr50c[1]:.4f})")
print(f"Std: ({sigma_fit50c:.4f} ± {perr50c[2]:.4f})")
print("")

plt.subplot(244)
plt.title("CH 51c")
counts51c, edges51c, patches51c = plt.hist(hist_ch51c, 50, edgecolor="black",linewidth=1, alpha=1)

centers51c = 0.5 * (edges51c[:-1] + edges51c[1:])

data51c=hist_ch51c

p051c = [counts51c.max(), np.mean(data51c), np.std(data51c)]
popt51c, pcov51c = curve_fit(G, centers51c, counts51c, p0=p051c,sigma=np.sqrt(counts51c.max()))
A_fit51c, mu_fit51c, sigma_fit51c = popt51c
perr51c = np.sqrt(np.diag(pcov51c))   

x51c = np.linspace(edges51c[0], edges51c[-1], 500)
plt.plot(x51c, G(x51c, *popt51c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch51")
print(f"Fattore di scala: ({A_fit51c:.4f} ± {perr51c[0]:.4f})")
print(f"Media: ({mu_fit51c:.4f} ± {perr51c[1]:.4f})")
print(f"Std: ({sigma_fit51c:.4f} ± {perr51c[2]:.4f})")
print("")

plt.subplot(245)
plt.title("CH 52c")
counts52c, edges52c, patches52c = plt.hist(hist_ch52c, 50, edgecolor="black",linewidth=1, alpha=1)


centers52c = 0.5 * (edges52c[:-1] + edges52c[1:])

data52c=hist_ch52c

p052c = [counts52c.max(), np.mean(data52c), np.std(data52c)]
popt52c, pcov52c = curve_fit(G, centers52c, counts52c, p0=p052c,sigma=np.sqrt(counts52c.max()))
A_fit52c, mu_fit52c, sigma_fit52c = popt52c
perr52c = np.sqrt(np.diag(pcov52c))   

x52c = np.linspace(edges52c[0], edges52c[-1], 500)
plt.plot(x52c, G(x52c, *popt52c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch52")
print(f"Fattore di scala: ({A_fit52c:.4f} ± {perr52c[0]:.4f})")
print(f"Media: ({mu_fit52c:.4f} ± {perr52c[1]:.4f})")
print(f"Std: ({sigma_fit52c:.4f} ± {perr52c[2]:.4f})")
print("")

plt.subplot(246)
plt.title("CH 53c")
counts53c, edges53c, patches53c = plt.hist(hist_ch53c, 50, edgecolor="black",linewidth=1, alpha=1)

centers53c = 0.5 * (edges53c[:-1] + edges53c[1:])

data53c=hist_ch53c

p053c = [counts53c.max(), np.mean(data53c), np.std(data53c)]
popt53c, pcov53c = curve_fit(G, centers53c, counts53c, p0=p053c,sigma=np.sqrt(counts53c.max()))
A_fit53c, mu_fit53c, sigma_fit53c = popt53c
perr53c = np.sqrt(np.diag(pcov53c))   

x53c = np.linspace(edges53c[0], edges53c[-1], 500)
plt.plot(x53c, G(x53c, *popt53c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit53c:.4f} ± {perr53c[0]:.4f})")
print(f"Media: ({mu_fit53c:.4f} ± {perr53c[1]:.4f})")
print(f"Std: ({sigma_fit53c:.4f} ± {perr53c[2]:.4f})")
print("")

plt.subplot(247)
plt.title("CH 54c")
counts54c, edges54c, patches54c = plt.hist(hist_ch54c, 50, edgecolor="black",linewidth=1, alpha=1)

centers54c = 0.5 * (edges54c[:-1] + edges54c[1:])

data54c=hist_ch54c

p054c = [counts54c.max(), np.mean(data54c), np.std(data54c)]
popt54c, pcov54c = curve_fit(G, centers54c, counts54c, p0=p054c,sigma=np.sqrt(counts54c.max()))
A_fit54c, mu_fit54c, sigma_fit54c = popt54c
perr54c = np.sqrt(np.diag(pcov54c))   

x54c = np.linspace(edges54c[0], edges54c[-1], 500)
plt.plot(x54c, G(x54c, *popt54c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch54")
print(f"Fattore di scala: ({A_fit54c:.4f} ± {perr54c[0]:.4f})")
print(f"Media: ({mu_fit54c:.4f} ± {perr54c[1]:.4f})")
print(f"Std: ({sigma_fit54c:.4f} ± {perr54c[2]:.4f})")
print("")

plt.subplot(248)
plt.title("CH 55c")
counts55c, edges55c, patches55c = plt.hist(hist_ch55c, 50, edgecolor="black",linewidth=1, alpha=1)

centers55c = 0.5 * (edges55c[:-1] + edges55c[1:])
data55c=hist_ch55c

p055c = [counts55c.max(), np.mean(data55c), np.std(data55c)]
popt55c, pcov55c = curve_fit(G, centers55c, counts55c, p0=p055c,sigma=np.sqrt(counts55c.max()))
A_fit55c, mu_fit55c, sigma_fit55c = popt55c
perr55c = np.sqrt(np.diag(pcov55c))   

x55c = np.linspace(edges55c[0], edges55c[-1], 500)
plt.plot(x55c, G(x55c, *popt55c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch55")
print(f"Fattore di scala: ({A_fit55c:.4f} ± {perr55c[0]:.4f})")
print(f"Media: ({mu_fit55c:.4f} ± {perr55c[1]:.4f})")
print(f"Std: ({sigma_fit55c:.4f} ± {perr55c[2]:.4f})")
print("")

plt.show()

#################################################################################################################

print("Parte 4\n")

#In questo caso a partire dalla matrice dopo la seconda pulizia, ovvero in quella con un singolo segnale dalla 
#camera per evento, eliminiamo i dati per cui i tempi riportati non sono nel range (-20,40)

Data_matrix=np.copy(Data_copy2)

T_mD=(Data_matrix[0]+Data_matrix[1]+Data_matrix[2]+Data_matrix[3])/4


nonZero16d=Data_matrix[16]!=0
X16d=Data_matrix[16]-T_mD<-20
Y16d=Data_matrix[16]-T_mD>40
notInTime16d=np.logical_or(X16d,Y16d)
mask16d=np.logical_and(nonZero16d,notInTime16d)
Data_matrix=np.delete(Data_matrix, np.where(mask16d),1)
T_mD=np.delete(T_mD, np.where(mask16d))

nonZero17d=Data_matrix[17]!=0
X17d=Data_matrix[17]-T_mD<-20
Y17d=Data_matrix[17]-T_mD>40
notInTime17d=np.logical_or(X17d,Y17d)
mask17d=np.logical_and(nonZero17d,notInTime17d)
Data_matrix=np.delete(Data_matrix, np.where(mask17d),1)
T_mD=np.delete(T_mD, np.where(mask17d))

nonZero18d=Data_matrix[18]!=0
X18d=Data_matrix[18]-T_mD<-20
Y18d=Data_matrix[18]-T_mD>40
notInTime18d=np.logical_or(X18d,Y18d)
mask18d=np.logical_and(nonZero18d,notInTime18d)
Data_matrix=np.delete(Data_matrix, np.where(mask18d),1)
T_mD=np.delete(T_mD, np.where(mask18d))

nonZero19d=Data_matrix[19]!=0
X19d=Data_matrix[19]-T_mD<-20
Y19d=Data_matrix[19]-T_mD>40
notInTime19d=np.logical_or(X19d,Y19d)
mask19d=np.logical_and(nonZero19d,notInTime19d)
Data_matrix=np.delete(Data_matrix, np.where(mask19d),1)
T_mD=np.delete(T_mD, np.where(mask19d))

nonZero20d=Data_matrix[20]!=0
X20d=Data_matrix[20]-T_mD<-20
Y20d=Data_matrix[20]-T_mD>40
notInTime20d=np.logical_or(X20d,Y20d)
mask20d=np.logical_and(nonZero20d,notInTime20d)
Data_matrix=np.delete(Data_matrix, np.where(mask20d),1)
T_mD=np.delete(T_mD, np.where(mask20d))

nonZero21d=Data_matrix[21]!=0
X21d=Data_matrix[21]-T_mD<-20
Y21d=Data_matrix[21]-T_mD>40
notInTime21d=np.logical_or(X21d,Y21d)
mask21d=np.logical_and(nonZero21d,notInTime21d)
Data_matrix=np.delete(Data_matrix, np.where(mask21d),1)
T_mD=np.delete(T_mD, np.where(mask21d))

nonZero22d=Data_matrix[22]!=0
X22d=Data_matrix[22]-T_mD<-20
Y22d=Data_matrix[22]-T_mD>40
notInTime22d=np.logical_or(X22d,Y22d)
mask22d=np.logical_and(nonZero22d,notInTime22d)
Data_matrix=np.delete(Data_matrix, np.where(mask22d),1)
T_mD=np.delete(T_mD, np.where(mask22d))

nonZero23d=Data_matrix[23]!=0
X23d=Data_matrix[23]-T_mD<-20
Y23d=Data_matrix[23]-T_mD>40
notInTime23d=np.logical_or(X23d,Y23d)
mask23d=np.logical_and(nonZero23d,notInTime23d)
Data_matrix=np.delete(Data_matrix, np.where(mask23d),1)
T_mD=np.delete(T_mD, np.where(mask23d))

Data_copy4=np.copy(Data_matrix)

ch32d=Data_matrix[0]
ch33d=Data_matrix[1]
ch34d=Data_matrix[2]
ch35d=Data_matrix[3]
ch36d=Data_matrix[4]


ch48d=Data_matrix[16]
ch49d=Data_matrix[17]
ch50d=Data_matrix[18]
ch51d=Data_matrix[19]
ch52d=Data_matrix[20]
ch53d=Data_matrix[21]
ch54d=Data_matrix[22]
ch55d=Data_matrix[23]

hit1d=np.logical_or(ch48d!=0,ch49d!=0)
hit2d=np.logical_or(ch50d!=0,ch51d!=0)
hit3d=np.logical_or(ch52d!=0,ch53d!=0)
hit4d=np.logical_or(ch54d!=0,ch55d!=0)

Hit1d=np.logical_or(hit1d,hit2d)
Hit2d=np.logical_or(hit3d,hit4d)

hitd=np.logical_or(Hit1d,Hit2d)

triggersd=int(Data_matrix.shape[1])
analizedd=int(np.sum(hitd))

efficiencyd=analizedd/triggersd

print(f"Efficiency: {efficiencyd:.4f}\n")

hit48d=np.sum(ch48d!=0)
hit49d=np.sum(ch49d!=0)
hit50d=np.sum(ch50d!=0)
hit51d=np.sum(ch51d!=0)
hit52d=np.sum(ch52d!=0)
hit53d=np.sum(ch53d!=0)
hit54d=np.sum(ch54d!=0)
hit55d=np.sum(ch55d!=0)

ch_listd=[48,49,50,51,52,53,54,55]
hit_listd=[hit48d,hit49d,hit50d,hit51d,hit52d,hit53d,hit54d,hit55d]

print("Hit per canale")

for i in range(len(ch_list)):
    print(f"{ch_listd[i]:d}: {hit_listd[i]:d}")
print("")

plt.figure()
plt.title("Event Counts d")
plt.bar(ch_listd, hit_listd, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

T_md=(ch32d+ch33d+ch34d+ch35d)/4

hist_ch36d=ch36d-T_md

plt.figure()
plt.title("Triggers d")
counts36d, edges36d, patches36d = plt.hist(hist_ch36c, 50,range=(60,110), edgecolor="black",linewidth=1, alpha=1)

centers36d = 0.5 * (edges36d[:-1] + edges36d[1:])
mask36d=np.logical_or(hist_ch36d<60,hist_ch36d>110)
data36d=np.delete(hist_ch36d,np.where(mask36d))

p036d = [counts36d.max(), np.mean(data36d), np.std(data36d)]
popt36d, pcov36d = curve_fit(G, centers36d, counts36d, p0=p036d,sigma=np.sqrt(counts36d.max()))
A_fit36d, mu_fit36d, sigma_fit36d = popt36d
perr36d = np.sqrt(np.diag(pcov36d))   

x36d = np.linspace(edges36d[0], edges36d[-1], 500)
plt.plot(x36d, G(x36d, *popt36d), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")
plt.show()

print("Fit gaussiano del trigger (ch36)")
print(f"Fattore di scala: ({A_fit36d:.4f} ± {perr36d[0]:.4f})")
print(f"Media: ({mu_fit36d:.4f} ± {perr36d[1]:.4f})")
print(f"Std: ({sigma_fit36d:.4f} ± {perr36d[2]:.4f})")
print("")

ch48d_cleaned=np.delete(ch48d,np.where(ch48d==0))
T_m_48d=np.delete(T_md,np.where(ch48d==0))
hist_ch48d=ch48d_cleaned-T_m_48d

ch49d_cleaned=np.delete(ch49d,np.where(ch49d==0))
T_m_49d=np.delete(T_md,np.where(ch49d==0))
hist_ch49d=ch49d_cleaned-T_m_49d

ch50d_cleaned=np.delete(ch50d,np.where(ch50d==0))
T_m_50d=np.delete(T_md,np.where(ch50d==0))
hist_ch50d=ch50d_cleaned-T_m_50d

ch51d_cleaned=np.delete(ch51d,np.where(ch51d==0))
T_m_51d=np.delete(T_md,np.where(ch51d==0))
hist_ch51d=ch51d_cleaned-T_m_51d

ch52d_cleaned=np.delete(ch52d,np.where(ch52d==0))
T_m_52d=np.delete(T_md,np.where(ch52d==0))
hist_ch52d=ch52d_cleaned-T_m_52d

ch53d_cleaned=np.delete(ch53d,np.where(ch53d==0))
T_m_53d=np.delete(T_md,np.where(ch53d==0))
hist_ch53d=ch53d_cleaned-T_m_53d

ch54d_cleaned=np.delete(ch54d,np.where(ch54d==0))
T_m_54d=np.delete(T_md,np.where(ch54d==0))
hist_ch54d=ch54d_cleaned-T_m_54d

ch55d_cleaned=np.delete(ch55d,np.where(ch55d==0))
T_m_55d=np.delete(T_md,np.where(ch55d==0))
hist_ch55d=ch55d_cleaned-T_m_55d



plt.figure(figsize=(24,12))

plt.subplot(241)
plt.title("CH 48d")
counts48d, edges48d, patches48d = plt.hist(hist_ch48d, 50,edgecolor="black",linewidth=1, alpha=1)

centers48d = 0.5 * (edges48d[:-1] + edges48d[1:])

data48d=hist_ch48d

p048d = [counts48d.max(), np.mean(data48d), np.std(data48d)]
popt48d, pcov48d = curve_fit(G, centers48d, counts48d, p0=p048d,sigma=np.sqrt(counts48d.max()))
A_fit48d, mu_fit48d, sigma_fit48d = popt48d
perr48d = np.sqrt(np.diag(pcov48d))   

x48d = np.linspace(edges48d[0], edges48d[-1], 500)
plt.plot(x48d, G(x48d, *popt48d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch48")
print(f"Fattore di scala: ({A_fit48d:.4f} ± {perr48d[0]:.4f})")
print(f"Media: ({mu_fit48d:.4f} ± {perr48d[1]:.4f})")
print(f"Std: ({sigma_fit48d:.4f} ± {perr48d[2]:.4f})")
print("")

plt.subplot(242)
plt.title("CH 49d")
counts49d, edges49d, patches49d = plt.hist(hist_ch49d, 50, edgecolor="black",linewidth=1, alpha=1)

centers49d = 0.5 * (edges49d[:-1] + edges49d[1:])

data49d=hist_ch49d

p049d = [counts49d.max(), np.mean(data49d), np.std(data49d)]
popt49d, pcov49d = curve_fit(G, centers49d, counts49d, p0=p049d,sigma=np.sqrt(counts49d.max()))
A_fit49d, mu_fit49d, sigma_fit49d = popt49d
perr49d = np.sqrt(np.diag(pcov49d))   

x49d = np.linspace(edges49d[0], edges49d[-1], 500)
plt.plot(x49d, G(x49d, *popt49d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch49")
print(f"Fattore di scala: ({A_fit49d:.4f} ± {perr49d[0]:.4f})")
print(f"Media: ({mu_fit49d:.4f} ± {perr49d[1]:.4f})")
print(f"Std: ({sigma_fit49d:.4f} ± {perr49d[2]:.4f})")
print("")

plt.subplot(243)
plt.title("CH 50d")
counts50d, edges50d, patches50d = plt.hist(hist_ch50d, 50, edgecolor="black",linewidth=1, alpha=1)

centers50d = 0.5 * (edges50d[:-1] + edges50d[1:])

data50d=hist_ch50d

p050d = [counts50d.max(), np.mean(data50d), np.std(data50d)]
popt50d, pcov50d = curve_fit(G, centers50d, counts50d, p0=p050d,sigma=np.sqrt(counts50d.max()))
A_fit50d, mu_fit50d, sigma_fit50d = popt50d
perr50d = np.sqrt(np.diag(pcov50d))   

x50d = np.linspace(edges50d[0], edges50d[-1], 500)
plt.plot(x50d, G(x50d, *popt50d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch50")
print(f"Fattore di scala: ({A_fit50d:.4f} ± {perr50d[0]:.4f})")
print(f"Media: ({mu_fit50d:.4f} ± {perr50d[1]:.4f})")
print(f"Std: ({sigma_fit50d:.4f} ± {perr50d[2]:.4f})")
print("")

plt.subplot(244)
plt.title("CH 51cd")
counts51d, edges51d, patches51d = plt.hist(hist_ch51d, 50, edgecolor="black",linewidth=1, alpha=1)

centers51d = 0.5 * (edges51d[:-1] + edges51d[1:])

data51d=hist_ch51d

p051d = [counts51d.max(), np.mean(data51d), np.std(data51d)]
popt51d, pcov51d = curve_fit(G, centers51d, counts51d, p0=p051d,sigma=np.sqrt(counts51d.max()))
A_fit51d, mu_fit51d, sigma_fit51d = popt51d
perr51d = np.sqrt(np.diag(pcov51d))   

x51d = np.linspace(edges51d[0], edges51d[-1], 500)
plt.plot(x51d, G(x51d, *popt51d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch51")
print(f"Fattore di scala: ({A_fit51d:.4f} ± {perr51d[0]:.4f})")
print(f"Media: ({mu_fit51d:.4f} ± {perr51d[1]:.4f})")
print(f"Std: ({sigma_fit51d:.4f} ± {perr51d[2]:.4f})")
print("")

plt.subplot(245)
plt.title("CH 52d")
counts52d, edges52d, patches52d = plt.hist(hist_ch52d, 50, edgecolor="black",linewidth=1, alpha=1)

centers52d = 0.5 * (edges52d[:-1] + edges52d[1:])

data52d=hist_ch52d

p052d = [counts52d.max(), np.mean(data52d), np.std(data52d)]
popt52d, pcov52d = curve_fit(G, centers52d, counts52d, p0=p052d,sigma=np.sqrt(counts52d.max()))
A_fit52d, mu_fit52d, sigma_fit52d = popt52d
perr52d = np.sqrt(np.diag(pcov52d))   

x52d = np.linspace(edges52d[0], edges52d[-1], 500)
plt.plot(x52d, G(x52d, *popt52d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch52")
print(f"Fattore di scala: ({A_fit52d:.4f} ± {perr52d[0]:.4f})")
print(f"Media: ({mu_fit52d:.4f} ± {perr52d[1]:.4f})")
print(f"Std: ({sigma_fit52d:.4f} ± {perr52d[2]:.4f})")
print("")

plt.subplot(246)
plt.title("CH 53d")
counts53d, edges53d, patches53d = plt.hist(hist_ch53d, 50, edgecolor="black",linewidth=1, alpha=1)

centers53d = 0.5 * (edges53d[:-1] + edges53d[1:])

data53d=hist_ch53d

p053d = [counts53d.max(), np.mean(data53d), np.std(data53d)]
popt53d, pcov53d = curve_fit(G, centers53d, counts53d, p0=p053d,sigma=np.sqrt(counts53d.max()))
A_fit53d, mu_fit53d, sigma_fit53d = popt53d
perr53d = np.sqrt(np.diag(pcov53d))   

x53d = np.linspace(edges53d[0], edges53d[-1], 500)
plt.plot(x53d, G(x53d, *popt53d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit53d:.4f} ± {perr53d[0]:.4f})")
print(f"Media: ({mu_fit53d:.4f} ± {perr53d[1]:.4f})")
print(f"Std: ({sigma_fit53d:.4f} ± {perr53d[2]:.4f})")
print("")

plt.subplot(247)
plt.title("CH 54d")
counts54d, edges54d, patches54d = plt.hist(hist_ch54d, 50, edgecolor="black",linewidth=1, alpha=1)

centers54d = 0.5 * (edges54d[:-1] + edges54d[1:])

data54d=hist_ch54d

p054d = [counts54d.max(), np.mean(data54d), np.std(data54d)]
popt54d, pcov54d = curve_fit(G, centers54d, counts54d, p0=p054d,sigma=np.sqrt(counts54d.max()))
A_fit54d, mu_fit54d, sigma_fit54d = popt54d
perr54d = np.sqrt(np.diag(pcov54d))   

x54d = np.linspace(edges54d[0], edges54d[-1], 500)
plt.plot(x54d, G(x54d, *popt54d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit54d:.4f} ± {perr54d[0]:.4f})")
print(f"Media: ({mu_fit54d:.4f} ± {perr54d[1]:.4f})")
print(f"Std: ({sigma_fit54d:.4f} ± {perr54d[2]:.4f})")
print("")

plt.subplot(248)
plt.title("CH 55d")
counts55d, edges55d, patches55d = plt.hist(hist_ch55d, 50, edgecolor="black",linewidth=1, alpha=1)

centers55d = 0.5 * (edges55d[:-1] + edges55d[1:])
data55d=hist_ch55d

p055d = [counts55d.max(), np.mean(data55d), np.std(data55d)]
popt55d, pcov55d = curve_fit(G, centers55d, counts55d, p0=p055d,sigma=np.sqrt(counts55d.max()))
A_fit55d, mu_fit55d, sigma_fit55d = popt55d
perr55d = np.sqrt(np.diag(pcov55d))   

x55d = np.linspace(edges55d[0], edges55d[-1], 500)
plt.plot(x55d, G(x55d, *popt55d), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.grid(True,"both")

print("Fit gaussiano del ch53")
print(f"Fattore di scala: ({A_fit55d:.4f} ± {perr55d[0]:.4f})")
print(f"Media: ({mu_fit55d:.4f} ± {perr55d[1]:.4f})")
print(f"Std: ({sigma_fit55d:.4f} ± {perr55d[2]:.4f})")
print("")

plt.show()