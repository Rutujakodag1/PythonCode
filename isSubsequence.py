s = "abc"
t = "ahbgdc"
for i in range(len(s)):
    if s[i] not in t:
        t = t[:i] + t[i+1:]
        print(t)

