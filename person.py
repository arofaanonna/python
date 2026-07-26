class Person:
    def __init__(self,name,age,gender,occupation,height,weight):
        self.name=name
        self.age=age
        self.gender=gender
        self.occupation=occupation
        self.height=height
        self.weight=weight
        
def main():
    person=Person("Nitu",25,"Female","Software Engineer","5'6",60)
    print("Name:",person.name, "Age:",person.age,"Gender:",person.gender)


main()