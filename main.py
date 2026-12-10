import os
ENTRY='She kept his wedding ring in a teacup, and every morning it rang softly against the porcelain like a bell for a ship that never came home.'

def main():
    os.makedirs('/output',exist_ok=True)
    open('/output/entry.txt','w').write(ENTRY)

if __name__=='__main__': main()
