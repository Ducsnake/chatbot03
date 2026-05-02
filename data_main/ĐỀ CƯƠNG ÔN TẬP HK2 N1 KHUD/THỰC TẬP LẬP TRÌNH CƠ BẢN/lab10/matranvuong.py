def nhapdulieu(a,n):
    for i in range(n):
        print('Chuẩn bị nhập ma trận hàng thứ',i+1,': ')
        b=[]
        for j in range(n):
            x=int(input('Nhập phần tử cột thứ '+str(j+1)+': '))
            b=b+[x]
        a.append(b)
def in_ma_tran(a,n):    
    for i in range(n):
        for j in range(n):
            print(a[i][j],end=' ')
        print()
def mt_chuyen_vi(a,n):
    at=[[0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            at[i][j]=a[j][i]
    return at
def kiem_tra_doi_xung(a,n):
    if mt_chuyen_vi(a,n)==a:
        return True
    else:
        return False