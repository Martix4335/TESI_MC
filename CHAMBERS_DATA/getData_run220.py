import numpy as np
import matplotlib.pyplot as plt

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
    
   
Data_copy=np.copy(Data_matrix)
    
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

"""
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[16]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[17]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[18]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[19]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[20]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[21]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[22]>Data_matrix[4]),1)
Data_matrix=np.delete(Data_matrix,np.where(Data_matrix[23]>Data_matrix[4]),1)
"""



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
plt.hist(hist_ch36, bins=100, edgecolor="black", alpha=1)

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
plt.hist(hist_ch48, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(242)
plt.title("CH 49")
plt.hist(hist_ch49, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(243)
plt.title("CH 50")
plt.hist(hist_ch50, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(244)
plt.title("CH 51")
plt.hist(hist_ch51, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(245)
plt.title("CH 52")
plt.hist(hist_ch52, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(246)
plt.title("CH 53")
plt.hist(hist_ch53, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(247)
plt.title("CH 54")
plt.hist(hist_ch54, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.subplot(248)
plt.title("CH 55")
plt.hist(hist_ch55, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")

plt.show()

plt.figure()
plt.title("CH 54")
plt.hist(hist_ch54, 50,(-50,100), edgecolor="black",linewidth=1, alpha=1)

plt.xlabel("Time [$\mu s$]")
plt.ylabel("Counts")