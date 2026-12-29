#Polymorphism means one interface, multiple forms.
#The same method name can behave differently depending on which object calls it
class Dog:
    def sound(self):
        print("Dog barks")
class Cat:
    def sound(self):
        print("Cat meows")
dog = Dog()
cat = Cat()
dog.sound()
cat.sound()