#Duck Typing: Python focuses on what an 
#object can do rather than its actual class or inheritance
#Remember: Focus on the object's behavior, not its class or inheritance.
class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("Meow")
def make_sound(animal):
    animal.sound()
make_sound(Dog())
make_sound(Cat())