import math
msgA = input('请输入数字A：')
msgB = input('请输入数字B：')
def add(a,b):
    return str(int(a) + int(b))
def sub(a,b):
    return str(int(a) - int(b))
def BigNumMux(inputa, inputb):
    lenA = len(inputa)
    lenB = len(inputb)
    while not (lenA <= 2 or lenB <= 2):
        lenA_1 = math.ceil(len(inputa)/2)
        lenB_1 = math.ceil(len(inputb)/2)
        a = inputa[0:lenA_1]
        b = inputa[lenA_1:]
        c = inputb[0:lenB_1]
        d = inputb[lenB_1:]
        ac = BigNumMux(a,c)
        bd = BigNumMux(b,d)
        apb = add(a,b)
        cpd = add(c,d)
        mid = sub(sub(BigNumMux(apb,cpd), ac), bd)
        return add(add(ac + "0" * (lenA+lenB-lenA_1-lenB_1), mid + "0" * (lenA - lenA_1)), bd)
    else:
        return str(int(inputa) * int(inputb))
print(BigNumMux(msgA, msgB))