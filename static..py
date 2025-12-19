class data:
    a = "Ram"
    def show(self):
        print(self.a)
    @classmethod
    def change(cls,new):
        cls.a = new
ob = data()
ob.show()
data.change("Shyam")
ob.show()