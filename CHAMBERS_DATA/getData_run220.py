import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def G(x, A, mu, sigma):
    return A * np.exp(-(x - mu)**2 / (2.0 * sigma**2))


filename="run220_2612041602.tdc"

i=0

with open(filename, "r") as f:
    for line in f:
        i+=1
a=[]


with open(filename, "r") as f:
    for line in f:
        a.append([int(line[0:8]),int(line[8:16]),int(line[16:24])])

A=np.array(a)

num_columns=np.max(A[:, 0])
num_rows=np.max(A[:, 1])-32+1

Data_matrix=np.zeros((num_rows,num_columns))
iterations=np.shape(A)[0]

for k in range(iterations):
    i=A[k,1]-32
    j=A[k,0]-1
    if Data_matrix[i,j]==0:
        Data_matrix[i,j]=A[k,2]    
    
   
Data_copy0=np.copy(Data_matrix)
    
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]==0),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]>700),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[4]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[0]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[1]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[2]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[3]<450),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[0]>700),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[1]>700),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[2]>700),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[3]>700),1)

Data_copy1=np.copy(Data_matrix)


ch32=Data_matrix[0]
ch33=Data_matrix[1]
ch34=Data_matrix[2]
ch35=Data_matrix[3]
ch36=Data_matrix[4]


ch48=Data_matrix[16]
ch49=Data_matrix[17]
ch50=Data_matrix[18]
ch51=Data_matrix[19]
ch52=Data_matrix[20]
ch53=Data_matrix[21]
ch54=Data_matrix[22]
ch55=Data_matrix[23]

hit1=np.logical_or(ch48!=0,ch49!=0)
hit2=np.logical_or(ch50!=0,ch51!=0)
hit3=np.logical_or(ch52!=0,ch53!=0)
hit4=np.logical_or(ch54!=0,ch55!=0)

Hit1=np.logical_or(hit1,hit2)
Hit2=np.logical_or(hit3,hit4)

hit=np.logical_or(Hit1,Hit2)

triggers=int(Data_matrix.shape[1])
analized=int(np.sum(hit))

efiiciency=analized/triggers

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

plt.figure()
plt.title("Event Counts")
plt.bar(ch_list, hit_list, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
plt.show()

T_m=(ch32+ch33+ch34+ch35)/4

hist_ch36=ch36-T_m

plt.figure()
plt.title("Triggers")
counts36, edges36, patches36 = plt.hist(hist_ch36, 50,range=(60,110), edgecolor="black",linewidth=1, alpha=1)

centers36 = 0.5 * (edges36[:-1] + edges36[1:])
mask36=np.logical_or(hist_ch36<60,hist_ch36>110)
data36=np.delete(hist_ch36,np.where(mask36))

p036 = [counts36.max(), np.mean(data36), np.std(data36)]
popt36, pcov36 = curve_fit(G, centers36, counts36, p0=p036,sigma=1)
A_fit36, mu_fit36, sigma_fit36 = popt36
perr36 = np.sqrt(np.diag(pcov36))   

x36 = np.linspace(edges36[0], edges36[-1], 500)
plt.plot(x36, G(x36, *popt36), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.show()

ch48_cleaned=np.delete(ch48,np.where(ch48==0))
T_m_48=np.delete(T_m,np.where(ch48==0))
hist_ch48=ch48_cleaned-T_m_48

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



plt.figure(figsize=(24,12))

plt.subplot(241)
plt.title("CH 48")
counts48, edges48, patches48 = plt.hist(hist_ch48, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers48 = 0.5 * (edges48[:-1] + edges48[1:])
mask48=np.logical_or(hist_ch48<-50,hist_ch48>100)
data48=np.delete(hist_ch48,np.where(mask48))

p048 = [counts48.max(), np.mean(data48), np.std(data48)]
popt48, pcov48 = curve_fit(G, centers48, counts48, p0=p048,sigma=1)
A_fit48, mu_fit48, sigma_fit48 = popt48
perr48 = np.sqrt(np.diag(pcov48))   

x48 = np.linspace(edges48[0], edges48[-1], 500)
plt.plot(x48, G(x48, *popt48), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(242)
plt.title("CH 49")
counts49, edges49, patches49 = plt.hist(hist_ch49, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers49 = 0.5 * (edges49[:-1] + edges49[1:])
mask49=np.logical_or(hist_ch49<-50,hist_ch49>100)
data49=np.delete(hist_ch49,np.where(mask49))

p049 = [counts49.max(), np.mean(data49), np.std(data49)]
popt49, pcov49 = curve_fit(G, centers49, counts49, p0=p049,sigma=1)
A_fit49, mu_fit49, sigma_fit49 = popt49
perr49 = np.sqrt(np.diag(pcov49))   

x49 = np.linspace(edges49[0], edges49[-1], 500)
plt.plot(x49, G(x49, *popt49), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(243)
plt.title("CH 50")
counts50, edges50, patches50 = plt.hist(hist_ch50, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers50 = 0.5 * (edges50[:-1] + edges50[1:])
mask50=np.logical_or(hist_ch50<-50,hist_ch50>100)
data50=np.delete(hist_ch50,np.where(mask50))

p050 = [counts50.max(), np.mean(data50), np.std(data50)]
popt50, pcov50 = curve_fit(G, centers50, counts50, p0=p050,sigma=1)
A_fit50, mu_fit50, sigma_fit50 = popt50
perr50 = np.sqrt(np.diag(pcov50))   

x50 = np.linspace(edges50[0], edges50[-1], 500)
plt.plot(x50, G(x50, *popt50), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(244)
plt.title("CH 51")
counts51, edges51, patches51 = plt.hist(hist_ch51, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers51 = 0.5 * (edges51[:-1] + edges51[1:])
mask51=np.logical_or(hist_ch51<-50,hist_ch51>100)
data51=np.delete(hist_ch51,np.where(mask51))

p051 = [counts51.max(), np.mean(data51), np.std(data51)]
popt51, pcov51 = curve_fit(G, centers51, counts51, p0=p051,sigma=1)
A_fit51, mu_fit51, sigma_fit51 = popt51
perr51 = np.sqrt(np.diag(pcov51))   

x51 = np.linspace(edges51[0], edges51[-1], 500)
plt.plot(x51, G(x51, *popt51), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(245)
plt.title("CH 52")
counts52, edges52, patches52 = plt.hist(hist_ch52, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers52 = 0.5 * (edges52[:-1] + edges52[1:])
mask52=np.logical_or(hist_ch52<-50,hist_ch52>100)
data52=np.delete(hist_ch52,np.where(mask52))

p052 = [counts52.max(), np.mean(data52), np.std(data52)]
popt52, pcov52 = curve_fit(G, centers52, counts52, p0=p052,sigma=1)
A_fit52, mu_fit52, sigma_fit52 = popt52
perr52 = np.sqrt(np.diag(pcov52))   

x52 = np.linspace(edges52[0], edges52[-1], 500)
plt.plot(x52, G(x52, *popt52), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(246)
plt.title("CH 53")
counts53, edges53, patches53 = plt.hist(hist_ch53, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers53 = 0.5 * (edges53[:-1] + edges53[1:])
mask53=np.logical_or(hist_ch53<-50,hist_ch53>100)
data53=np.delete(hist_ch53,np.where(mask53))

p053 = [counts53.max(), np.mean(data53), np.std(data53)]
popt53, pcov53 = curve_fit(G, centers53, counts53, p0=p053,sigma=1)
A_fit53, mu_fit53, sigma_fit53 = popt53
perr53 = np.sqrt(np.diag(pcov53))   

x53 = np.linspace(edges53[0], edges53[-1], 500)
plt.plot(x53, G(x53, *popt53), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(247)
plt.title("CH 54")
counts54, edges54, patches54 = plt.hist(hist_ch54, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers54 = 0.5 * (edges54[:-1] + edges54[1:])
mask54=np.logical_or(hist_ch54<-50,hist_ch54>100)
data54=np.delete(hist_ch54,np.where(mask54))

p054 = [counts54.max(), np.mean(data54), np.std(data54)]
popt54, pcov54 = curve_fit(G, centers54, counts54, p0=p054,sigma=1)
A_fit54, mu_fit54, sigma_fit54 = popt54
perr54 = np.sqrt(np.diag(pcov54))   

x54 = np.linspace(edges54[0], edges54[-1], 500)
plt.plot(x54, G(x54, *popt54), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(248)
plt.title("CH 55")
counts55, edges55, patches55 = plt.hist(hist_ch55, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers55 = 0.5 * (edges55[:-1] + edges55[1:])
mask55=np.logical_or(hist_ch55<-50,hist_ch55>100)
data55=np.delete(hist_ch55,np.where(mask55))

p055 = [counts55.max(), np.mean(data55), np.std(data55)]
popt55, pcov55 = curve_fit(G, centers55, counts55, p0=p055,sigma=1)
A_fit55, mu_fit55, sigma_fit55 = popt55
perr55 = np.sqrt(np.diag(pcov55))   

x55 = np.linspace(edges55[0], edges55[-1], 500)
plt.plot(x55, G(x55, *popt55), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.show()

#####################################################################################################################

hitA=ch48!=0
hitB=ch49!=0
hitC=ch50!=0
hitD=ch51!=0
hitE=ch52!=0
hitF=ch53!=0
hitG=ch54!=0
hitH=ch55!=0

HitSum=hitA.astype(int)+hitB.astype(int)+hitC.astype(int)+hitD.astype(int)+hitE.astype(int)+hitF.astype(int)+hitG.astype(int)+hitH.astype(int)
mask=HitSum>1
Data_matrix=np.delete(Data_matrix,np.where(mask),1)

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

efiiciencyb=analizedb/triggersb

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

plt.figure()
plt.title("Event Counts b")
plt.bar(ch_listb, hit_listb, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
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
popt36b, pcov36b = curve_fit(G, centers36b, counts36b, p0=p036b,sigma=1)
A_fit36b, mu_fit36b, sigma_fit36b = popt36b
perr36b = np.sqrt(np.diag(pcov36b))   

x36b = np.linspace(edges36b[0], edges36b[-1], 500)
plt.plot(x36b, G(x36b, *popt36b), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.show()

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
popt48b, pcov48b = curve_fit(G, centers48b, counts48b, p0=p048b,sigma=1)
A_fit48b, mu_fit48b, sigma_fit48b = popt48b
perr48b = np.sqrt(np.diag(pcov48b))   

x48b = np.linspace(edges48b[0], edges48b[-1], 500)
plt.plot(x48b, G(x48b, *popt48b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(242)
plt.title("CH 49b")
counts49b, edges49b, patches49b = plt.hist(hist_ch49b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers49b = 0.5 * (edges49b[:-1] + edges49b[1:])
mask49b=np.logical_or(hist_ch49b<-50,hist_ch49b>100)
data49b=np.delete(hist_ch49b,np.where(mask49b))

p049b = [counts49b.max(), np.mean(data49b), np.std(data49b)]
popt49b, pcov49b = curve_fit(G, centers49b, counts49b, p0=p049b,sigma=1)
A_fit49b, mu_fit49b, sigma_fit49b = popt49b
perr49b = np.sqrt(np.diag(pcov49b))   

x49b = np.linspace(edges49b[0], edges49b[-1], 500)
plt.plot(x49b, G(x49b, *popt49b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(243)
plt.title("CH 50b")
counts50b, edges50b, patches50b = plt.hist(hist_ch50b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers50b = 0.5 * (edges50b[:-1] + edges50b[1:])
mask50b=np.logical_or(hist_ch50b<-50,hist_ch50b>100)
data50b=np.delete(hist_ch50b,np.where(mask50b))

p050b = [counts50b.max(), np.mean(data50b), np.std(data50b)]
popt50b, pcov50b = curve_fit(G, centers50b, counts50b, p0=p050b,sigma=1)
A_fit50b, mu_fit50b, sigma_fit50b = popt50b
perr50b = np.sqrt(np.diag(pcov50b))   

x50b = np.linspace(edges50b[0], edges50b[-1], 500)
plt.plot(x50b, G(x50b, *popt50b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(244)
plt.title("CH 51b")
counts51b, edges51b, patches51b = plt.hist(hist_ch51b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers51b = 0.5 * (edges51b[:-1] + edges51b[1:])
mask51b=np.logical_or(hist_ch51b<-50,hist_ch51b>100)
data51b=np.delete(hist_ch51b,np.where(mask51b))

p051b = [counts51b.max(), np.mean(data51b), np.std(data51b)]
popt51b, pcov51b = curve_fit(G, centers51b, counts51b, p0=p051b,sigma=1)
A_fit51b, mu_fit51b, sigma_fit51b = popt51b
perr51b = np.sqrt(np.diag(pcov51b))   

x51b = np.linspace(edges51b[0], edges51b[-1], 500)
plt.plot(x51b, G(x51b, *popt51b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(245)
plt.title("CH 52b")
counts52b, edges52b, patches52b = plt.hist(hist_ch52b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers52b = 0.5 * (edges52b[:-1] + edges52b[1:])
mask52b=np.logical_or(hist_ch52b<-50,hist_ch52b>100)
data52b=np.delete(hist_ch52b,np.where(mask52b))

p052b = [counts52b.max(), np.mean(data52b), np.std(data52b)]
popt52b, pcov52b = curve_fit(G, centers52b, counts52b, p0=p052b,sigma=1)
A_fit52b, mu_fit52b, sigma_fit52b= popt52b
perr52b = np.sqrt(np.diag(pcov52b))   

x52b = np.linspace(edges52b[0], edges52b[-1], 500)
plt.plot(x52b, G(x52b, *popt52b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(246)
plt.title("CH 53b")
counts53b, edges53b, patches53b = plt.hist(hist_ch53b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers53b = 0.5 * (edges53b[:-1] + edges53b[1:])
mask53b=np.logical_or(hist_ch53b<-50,hist_ch53b>100)
data53b=np.delete(hist_ch53b,np.where(mask53b))

p053b = [counts53b.max(), np.mean(data53b), np.std(data53b)]
popt53b, pcov53b = curve_fit(G, centers53b, counts53b, p0=p053b,sigma=1)
A_fit53b, mu_fit53b, sigma_fit53b = popt53b
perr53b = np.sqrt(np.diag(pcov53b))   

x53b = np.linspace(edges53b[0], edges53b[-1], 500)
plt.plot(x53b, G(x53b, *popt53b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(247)
plt.title("CH 54b")
counts54b, edges54b, patches54b= plt.hist(hist_ch54b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers54b = 0.5 * (edges54b[:-1] + edges54b[1:])
mask54b=np.logical_or(hist_ch54b<-50,hist_ch54b>100)
data54b=np.delete(hist_ch54b,np.where(mask54b))

p054b = [counts54b.max(), np.mean(data54b), np.std(data54b)]
popt54b, pcov54b = curve_fit(G, centers54b, counts54b, p0=p054b,sigma=1)
A_fit54b, mu_fit54b, sigma_fit54b = popt54b
perr54b = np.sqrt(np.diag(pcov54b))   

x54b = np.linspace(edges54b[0], edges54b[-1], 500)
plt.plot(x54b, G(x54b, *popt54b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(248)
plt.title("CH 55b")
counts55b, edges55b, patches55b = plt.hist(hist_ch55b, 50,range=(-50,100), edgecolor="black",linewidth=1, alpha=1)

centers55b = 0.5 * (edges55b[:-1] + edges55b[1:])
mask55b=np.logical_or(hist_ch55b<-50,hist_ch55b>100)
data55b=np.delete(hist_ch55b,np.where(mask55b))

p055b = [counts55b.max(), np.mean(data55b), np.std(data55b)]
popt55b, pcov55b = curve_fit(G, centers55b, counts55b, p0=p055b,sigma=1)
A_fit55b, mu_fit55b, sigma_fit55b = popt55b
perr55b = np.sqrt(np.diag(pcov55b))   

x55b = np.linspace(edges55b[0], edges55b[-1], 500)
plt.plot(x55b, G(x55b, *popt55b), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.show()

#################################################################################################################

T_mC=(Data_matrix[0]+Data_matrix[1]+Data_matrix[2]+Data_matrix[3])/4


nonZero16=Data_matrix[16]!=0
X16=Data_matrix[16]-T_mC<-20
Y16=Data_matrix[16]-T_mC>40
notInTime16=np.logical_or(X16,Y16)
mask16=np.logical_and(nonZero16,notInTime16)
Data_matrix=np.delete(Data_matrix, np.where(mask16),1)
T_mC=np.delete(T_mC, np.where(mask16))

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

plt.figure()
plt.title("Event Counts c")
plt.bar(ch_listc, hit_listc, width=1,edgecolor="k",linewidth=1)
plt.xlabel("Channel")
plt.ylabel("Counts")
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
popt36c, pcov36c = curve_fit(G, centers36c, counts36c, p0=p036c,sigma=1)
A_fit36c, mu_fit36c, sigma_fit36c = popt36c
perr36c = np.sqrt(np.diag(pcov36c))   

x36c = np.linspace(edges36c[0], edges36c[-1], 500)
plt.plot(x36c, G(x36c, *popt36c), 'r-', lw=2)
plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")
plt.show()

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

plt.subplot(242)
plt.title("CH 49c")
counts49c, edges49c, patches49c = plt.hist(hist_ch49c, 50, edgecolor="black",linewidth=1, alpha=1)

centers49c = 0.5 * (edges49c[:-1] + edges49c[1:])

data49c=hist_ch49c

p049c = [counts49c.max(), np.mean(data49c), np.std(data49c)]
popt49c, pcov49c = curve_fit(G, centers49c, counts49c, p0=p049c,sigma=1)
A_fit49c, mu_fit49c, sigma_fit49c = popt49c
perr49c = np.sqrt(np.diag(pcov49c))   

x49c = np.linspace(edges49c[0], edges49c[-1], 500)
plt.plot(x49c, G(x49c, *popt49c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(243)
plt.title("CH 50c")
counts50c, edges50c, patches50c = plt.hist(hist_ch50c, 50, edgecolor="black",linewidth=1, alpha=1)

centers50c = 0.5 * (edges50c[:-1] + edges50c[1:])

data50c=hist_ch50c

p050c = [counts50c.max(), np.mean(data50c), np.std(data50c)]
popt50c, pcov50c = curve_fit(G, centers50c, counts50c, p0=p050c,sigma=1)
A_fit50c, mu_fit50c, sigma_fit50c = popt50c
perr50c = np.sqrt(np.diag(pcov50c))   

x50c = np.linspace(edges50c[0], edges50c[-1], 500)
plt.plot(x50c, G(x50c, *popt50c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(244)
plt.title("CH 51c")
counts51c, edges51c, patches51c = plt.hist(hist_ch51c, 50, edgecolor="black",linewidth=1, alpha=1)

centers51c = 0.5 * (edges51c[:-1] + edges51c[1:])

data51c=hist_ch51c

p051c = [counts51c.max(), np.mean(data51c), np.std(data51c)]
popt51c, pcov51c = curve_fit(G, centers51c, counts51c, p0=p051c,sigma=1)
A_fit51c, mu_fit51c, sigma_fit51c = popt51c
perr51c = np.sqrt(np.diag(pcov51c))   

x51c = np.linspace(edges51c[0], edges51c[-1], 500)
plt.plot(x51c, G(x51c, *popt51c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(245)
plt.title("CH 52c")
counts52c, edges52c, patches52c = plt.hist(hist_ch52c, 50, edgecolor="black",linewidth=1, alpha=1)


centers52c = 0.5 * (edges52c[:-1] + edges52c[1:])

data52c=hist_ch52c

p052c = [counts52c.max(), np.mean(data52c), np.std(data52c)]
popt52c, pcov52c = curve_fit(G, centers52c, counts52c, p0=p052c,sigma=1)
A_fit52c, mu_fit52c, sigma_fit52c = popt52c
perr52c = np.sqrt(np.diag(pcov52c))   

x52c = np.linspace(edges52c[0], edges52c[-1], 500)
plt.plot(x52c, G(x52c, *popt52c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(246)
plt.title("CH 53c")
counts53c, edges53c, patches53c = plt.hist(hist_ch53c, 50, edgecolor="black",linewidth=1, alpha=1)

centers53c = 0.5 * (edges53c[:-1] + edges53c[1:])

data53c=hist_ch53c

p053c = [counts53c.max(), np.mean(data53c), np.std(data53c)]
popt53c, pcov53c = curve_fit(G, centers53c, counts53c, p0=p053c,sigma=1)
A_fit53c, mu_fit53c, sigma_fit53c = popt53c
perr53c = np.sqrt(np.diag(pcov53c))   

x53c = np.linspace(edges53c[0], edges53c[-1], 500)
plt.plot(x53c, G(x53c, *popt53c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(247)
plt.title("CH 54c")
counts54c, edges54c, patches54c = plt.hist(hist_ch54c, 50, edgecolor="black",linewidth=1, alpha=1)

centers54c = 0.5 * (edges54c[:-1] + edges54c[1:])

data54c=hist_ch54c

p054c = [counts54c.max(), np.mean(data54c), np.std(data54c)]
popt54c, pcov54c = curve_fit(G, centers54c, counts54c, p0=p054c,sigma=1)
A_fit54c, mu_fit54c, sigma_fit54c = popt54c
perr54c = np.sqrt(np.diag(pcov54c))   

x54c = np.linspace(edges54c[0], edges54c[-1], 500)
plt.plot(x54c, G(x54c, *popt54c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(248)
plt.title("CH 55c")
counts55c, edges55c, patches55c = plt.hist(hist_ch55c, 50, edgecolor="black",linewidth=1, alpha=1)

centers55c = 0.5 * (edges55c[:-1] + edges55c[1:])
data55c=hist_ch55c

p055c = [counts55c.max(), np.mean(data55c), np.std(data55c)]
popt55c, pcov55c = curve_fit(G, centers55c, counts55c, p0=p055c,sigma=1)
A_fit55c, mu_fit55c, sigma_fit55c = popt55c
perr55c = np.sqrt(np.diag(pcov55c))   

x55c = np.linspace(edges55c[0], edges55c[-1], 500)
plt.plot(x55c, G(x55c, *popt55c), 'r-', lw=2)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.show()

