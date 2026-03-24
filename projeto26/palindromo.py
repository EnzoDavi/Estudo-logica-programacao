def palindromo(s):
    C = 0
    for i in range(0,int(len(s)/2)):
        if s[i] == s[0 - (1 + i)]:
            C += 1
    if C == int(len(s)/2):
        return True
    return False

def verificar(S):
    for i in range(0,len(S)-1):
        for j in range(0,len(S)):
            Ss = list(S)
            Ss[i] = S[j]
            Ss[j] = S[i]
            print("".join(Ss))
            if palindromo("".join(Ss)):
                return True
    return False