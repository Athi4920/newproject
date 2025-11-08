l=[11,[22],33,[23,[44,56]]]
def flatten(l):
    fl=[]
    for ele in l:
        if isinstance(ele,int):
            fl.append(ele)
        else:
            fl.extend(flatten(ele))
    return fl
        
print(flatten(l))
