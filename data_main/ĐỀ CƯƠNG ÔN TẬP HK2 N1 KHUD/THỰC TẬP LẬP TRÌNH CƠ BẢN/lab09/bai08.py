n = int(input('nhập giá trị n: '))
def de_qui_a(n):
    if n == 1:
        return 1/2
    else:
        return 1/(n*(n+1)) + de_qui_a(n-1)
def de_qui_b(n):
    if n == 1:
        return 1
    else:
        return(1/giai_thua(n))+de_qui_b(n-1)

def giai_thua(n):
    if n == 0:
        return 1
    else:
        return n * giai_thua(n-1)
def de_qui_c(n):
    if n == 0:
        return 0
    if n == 1:
        return 3**0.5
    else:
        return (3 * n)**0.5 + de_qui_c(n-1)

print('giá trị câu a: ',de_qui_a(n))
print('giá trị câu  b: ',de_qui_b(n))
print('giá trị câu c: ',de_qui_c(n))