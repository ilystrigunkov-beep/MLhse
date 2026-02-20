import sys
def main():
    n = int(input())
    list = [int(x) for x in input().split()]
    vas_s = 0
    mash_su = 0
    for i in range(n):
        if i % 2 == 0:
            mash_su += list[i]
        else:
            vas_s += list[i]
    perv_summa = vas_s - mash_su
    max_sum = perv_summa
    for i in range(0, n, 2):
        for j in range(1, n, 2):
            new_s = vas_s - list[i] + list[j]
            new_su = mash_su - list[j] + list[i]
            new_summa = new_s - new_su
            if new_summa > max_sum:
                max_sum = new_summa
    print(abs(max_sum))
    pass
if __name__ == '__main__':
    main()
