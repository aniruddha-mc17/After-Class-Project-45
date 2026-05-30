class Art_gallery:
    def __init__(self,gallery_name,location):
        self.gallery_name = gallery_name
        self.location = location
        self.artworks = []

        print(f"Welcome to {gallery_name} gallery!")
        print("Location:", location)
        print("Art gallery collection is ready!")

    def Addartwrk(self,name):
        self.artworks.append(name)
        print(f"{name} artwork has been added to the gallery.")
    def Removeartwrk(self,name):
        if name in self.artworks:
            self.artworks.remove(name)
            print(f"{name} has successfully been removed from the gallery.")
        else:
            print("It is not there in the gallery.")
    def displayArt(self):
        print(f"\n----{self.gallery_name}----")
        if len(self.artworks)==0:
            print("There are no artworks in the gallery.")
            return
        index = 1
        for i in self.artworks:
            print(f"{index}. {i}")
            index = index + 1
    def __del__(self):
        print(f"Closing {self.gallery_name}. Thank you for managing the art collection!")
obj = Art_gallery("Woodlifter","Joka")
while True:
    print("\n========ART GALLERY MENU==========")
    print("1. Add artwork")
    print("2. Remove artwork")
    print("3. Display artwork")
    print("4. Exit gallery")
    print("========================")
    choice = input("Enter your choice: ")
    if choice=="1":
        artwrk_name = input("Enter the name of the artwork: ")
        obj.Addartwrk(artwrk_name)
    elif choice=="2":
        artwrk_name = input("Enter the name of the artworkL: ")
        obj.Removeartwrk(artwrk_name)
    elif choice=="3":
        obj.displayArt()
    elif choice=="4":
        print("Exiting the Art Gallery Collection Manager.")
        del obj
        break
    else:
        print("Invalid Input!")