class A:
    def show(self):
        print("Method from Class A")

class B(A):
    def show(self):
        print("Method from Class B")

class C(A):
    def show(self):
        print("Method from Class C")

class D(B, C):
    def show(self):
        print("Method from Class D")
        super().show()

d_obj = D()
d_obj.show()
print("Method Resolution Order:", D.mro())