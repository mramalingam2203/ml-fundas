class Vector():
    def __init__(self, comps):
        self.dimension = len(comps)
        self.components = []
        for i in range(self.dimension):
            self.components.append(comps[i])
        return

    def checkDim(self):
        return len(self.components)

    def addVec(self, v2):
        if v2.dimension != self.dimension:
            print('dimensions differ--cannot add')

        else:
            temp = [0]*v1.dimension
            v = vector(temp)
            for i in range(self.dimension):
                v.components[i] = self.components[i] + v2.components[i]
            return v


    def subVec(self, v2):
        if v2.dimension != self.dimension:
            print('dimensions differ--cannot sub')

        else:
            temp = [0]*v1.dimension
            v = vector(temp)
            for i in range(self.dimension):
                v.components[i] = self.components[i] + v2.components[i]
            return v

    def dotProd(self, v2):
        if v2.dimension != self.dimension:
            print('dimensions differ--cannot dot')

        else:
            prod = 0
            for i in range(self.dimension):
                prod += self.components[i] * v2.components[i]
            return prod

    def scalarMultiply(self, k):
        for i in range(self.checkDim):
            
        return k*self.components

    def display(self):
        print(self.components)


class Matrix(Vector):
    def __init__(self,cols):
        self.cols = len(cols)
        self.rows = cols[0].checkDim()
        """
        for i in range(self.cols):
            self.cols= self.cols.append(cols[i])
        print()
        """
v1 = Vector([1, 2, 3])
v2 = Vector([1,4, 3])

print(v1.scalarMultiply(3))


m = Matrix( [v1,v2])
print(v1.dotProd(v2))
