i = 0
def str_len(str1):
    global i
    try:
        if str1[i]:
            i +=1
    except IndexError:
        return i
    finally:
        print(i)
    return str_len(str1)

print(str_len('gjhgj'))

