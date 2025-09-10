def write_file(filename,text):
    f=open(filename,"write")
    f.write(text)
    f.close()
def read_file(filename):
    f=open(filename,"r")
    data=f.read()
    f.close()
    return data