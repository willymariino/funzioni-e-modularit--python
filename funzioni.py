x = "globale"

def esterna():
    x = "enclosing"
    def interna():
        x = "locale"
        print(x)
    interna()
    print(x)

esterna()
print(x)