import sys,re
findall=re.findall
s=sys.stdin.buffer.read().decode().strip()
sys.stdout.write(''.join(c*int(n) for c,n in findall(r'([a-z])(\d+)',s)))
