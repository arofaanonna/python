class Animal:
    def __init__(self,name,vertebrates,heterotrophy):
        self.name=name
        self.vertebrates=vertebrates
        self.heterotrophy=heterotrophy

def main():
    animal=Animal("Lion","Mammals","carnivores")
    print(animal.name)
    print(animal.vertebrates)
    print(animal.heterotrophy)

main()