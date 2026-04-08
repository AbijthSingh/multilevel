class animal:
    def eat(self):
        print("method eat:","pedigree")
class dog(animal):
    def dog(self):
        print("method bark:","bow bow")
class cat(animal):
    def cat(self):
        print("method:","meow")
s=dog()
e=cat()
s.eat()
s.dog()
e.eat()
e.cat()