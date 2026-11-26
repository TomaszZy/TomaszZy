charsDecDict={c:i for i,c in enumerate("0123456789ABCDEF")}

def Hex2Dec(hex:String)->String:
    d=0
    for h in hex:
        d=d*16+charsDecDict[h]
    #[d*16+charsDecDict[h] for h in hex]
  
    return str(d)

print(Hex2Dec("12D"))