p = int(input("Enter amount of processes:"))
i =0
at_all=[]
bt_all=[]
ct_all=[]
tt_all=[]
wt_all=[]
cbt_all=[]
while p!=i:
    at=int(input(f"Enter at for process {i+1}:"))
    bt=int(input(f"Enter bt for process {i+1}:"))
    at_all.append(at)
    bt_all.append(bt)
    cbt_all.append(bt)
    ct_all.append(i + 1)
    wt_all.append(i + 1)
    tt_all.append(i + 1)
    i+=1
i=0
while i!=p:
    for z in range(0,p-1):
        if at_all[z+1]<at_all[z]:
            at_all[z+1],at_all[z]=at_all[z],at_all[z+1]
            bt_all[z+1],bt_all[z]=bt_all[z],bt_all[z+1]
            cbt_all[z + 1], cbt_all[z] = cbt_all[z], cbt_all[z + 1]
    i+=1
t = int(input('Enter Time Quantum:'))
i = 0
current=at_all[0]
while True:
    for i in range(0,p):
        if current<at_all[i]:
            break
        elif bt_all[i]==0:
            continue
        elif bt_all[i]>t:
            current=current+t #2 4 7
            bt_all[i]=bt_all[i]-t # p1=3 p2 p2=1 p1=1
        elif bt_all[i]<=t:
            current =current+bt_all[i] #5
            bt_all[i]=0
            ct_all[i] = current
    if sum(bt_all)==0:
        break
i = 0
for i in range(0,p):
    tt_all[i]=ct_all[i]-at_all[i]
    wt_all[i]=tt_all[i] - cbt_all[i]
i = 0
for i in range(0,p):
    print(f"AT {i+1} - {at_all[i]}, BT {i+1}- {cbt_all[i]}, CT {i+1} - {ct_all[i]}, TT {i+1} - {tt_all[i]}, WT {i+1} - {wt_all[i]}")
print(f"Average Waiting Time = {round(sum(wt_all)/p,1)}, Average Turnaround Time = {round(sum(tt_all)/p,1)}")

