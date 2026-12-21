import os,re
g=os.environ.get
s=g("MAKEFUN_INPUT_DIR","/input");n=os.listdir(s)[0]
b=open(s+"/"+n,"rb").read()
t=sum(int(x) for x in re.findall(rb"took=(\d+)ms",b))
open(g("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-2]+"out","w").write(str(t))