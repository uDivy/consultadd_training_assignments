class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks")

class GoldenRetriever(Dog):
    def fetch(self):
        print(f"{self.name} is fetching")

class Pet:
    def __init__(self, owner):
        self.owner = owner

class HouseDog(Dog, Pet):
    def __init__(self, name, owner):
        Dog.__init__(self, name)
        Pet.__init__(self, owner)

    def show_info(self):
        print(f"{self.name} is owned by {self.owner}")

if __name__ == "__main__":
    name = input("Enter dog name: ").strip() or "Buddy"
    owner = input("Enter owner name: ").strip() or "Alice"

    print("\n--- Single Inheritance ---")
    dog = Dog(name)
    dog.speak()

    print("\n--- Multilevel Inheritance ---")
    retriever = GoldenRetriever(name)
    retriever.speak()
    retriever.fetch()

    print("\n--- Multiple Inheritance ---")
    house_dog = HouseDog(name, owner)
    house_dog.speak()
    house_dog.show_info()
