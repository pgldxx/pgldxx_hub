from pwn import*

#recv系列

def myrecv(r,n=None,sep=None,mode='all',t=0.5,drop=False):
    if mode=='all':
        try:
            data=r.recvrepeat(t)
            print(f' [+] content:\n{data}')
            return data
        except EOFError:
                data=b''
                print(" [+] EOFError!!!")
                return data
    elif mode=='line':
        try:
            data=r.recvline(timeout=t)
            print(f' [+] content:\n{data}')
            return data
        except EOFError:
            data=b''
            print(" [+] EOFError!!!")
            return data
    elif mode=='n':
        try:
            data=b''
            length=0
            while length<n:
                chunk=r.recv(n-length,timeout=t)
                if not chunk:
                    break
                data+=chunk
                length+=len(chunk)
            if length<n:
                print(f" [+] Do not get enough num.The length is {length},not {n}.") 
            print(f' [+] content:\n{data}')
            return data
        except EOFError:
            data=b''
            print(" [+] EOFError!!!")
            return data
    elif mode=='until':
        try:
            if drop==False:
                data=r.recvuntil(sep,timeout=t)
                print(f' [+] content:\n{data}')
                return data
            elif drop==True:
                data=r.recvuntil(sep,timeout=t,drop=True)
                print(f' [+] content:\n{data}')
                return data
        except EOFError:
            data=b''
            print(" [+] EOFError!!!")
            return data
