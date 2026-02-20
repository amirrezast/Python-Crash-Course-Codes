lexicographic = []
digits = [number for number in range(10)]


n = 1
for a in digits:
    print("gooooooooooooooz")
    permutation = []
    permutation.append(a)
    digits_copy1 = digits[:]
    digits_copy1.remove(a)
    for b in digits_copy1:
        permutation1 = permutation[:]
        permutation1.append(b)
        digits_copy2 = digits_copy1[:]
        digits_copy2.remove(b)
        for c in digits_copy2:
            permutation2 = permutation1[:]
            permutation2.append(c)
            digits_copy3 = digits_copy2[:]
            digits_copy3.remove(c)
            for d in digits_copy3:
                permutation3 = permutation2[:]
                permutation3.append(d)
                digits_copy4 = digits_copy3[:]
                digits_copy4.remove(d)
                for e in digits_copy4:
                    permutation4 = permutation3[:]
                    permutation4.append(e)
                    digits_copy5 = digits_copy4[:]
                    digits_copy5.remove(e)
                    for f in digits_copy5:
                        permutation5 = permutation4[:]
                        permutation5.append(f)
                        digits_copy6 = digits_copy5[:]
                        digits_copy6.remove(f)
                        for g in digits_copy6:
                            permutation6 = permutation5[:]
                            permutation6.append(g)
                            digits_copy7 = digits_copy6[:]
                            digits_copy7.remove(g)
                            for h in digits_copy7:
                                permutation7 = permutation6[:]
                                permutation7.append(h)
                                digits_copy8 = digits_copy7[:]
                                digits_copy8.remove(h)
                                for i in digits_copy8:
                                    permutation8 = permutation7[:]
                                    permutation8.append(i)
                                    digits_copy9 = digits_copy8[:]
                                    digits_copy9.remove(i)
                                    for j in digits_copy9:
                                        permutation9 = permutation8[:]
                                        permutation9.append(j)
                                        digits_copy10 = digits_copy9[:]
                                        digits_copy10.remove(j)
                                        n += 1
                                        
                                        lexicographic.append(permutation9)
                                    if n > 1_000_000:
                                        break
                                if n > 1_000_000:
                                    break
                            if n > 1_000_000:
                                break
                        if n > 1_000_000:
                            break
                    if n > 1_000_000:
                        break
                if n > 1_000_000:
                    break
            if n > 1_000_000:
                break
        if n > 1_000_000:
            break
    if n > 1_000_000:
        break
                                    
print(lexicographic[-1])


exit(input("Press ENTER to exit"))
