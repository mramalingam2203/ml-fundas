
"""
Implement a vector and matrix class from scratch
Basic ops: add, subtract, multiply, dot, transpose
Check shapes and handle errors What you learn: Linear algebra foundations that all ML models rely on.
"""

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

    def dotProduct(self, v2):
        if v2.dimension != self.dimension:
            print('dimensions differ--cannot dot')

        else:
            prod = 0
            for i in range(self.dimension):
                prod += self.components[i] * v2.components[i]
            return prod

    def crossProduct(self, Vector v2, Vector v3)

    def scalarMultiply(self, k):
        for i in range(self.checkDim):

        return k*self.components

    def display(self):
        print(self.components)

    def norm(self):
        pass

    def distance(self, Vector v):

    def angle(self, Vector v):

    def projection(self, Vector v):





class Matrix(Vector):
    def __init__(self,cols):
        self.cols = len(cols)
        self.rows = cols[0].checkDim()
        """
        for i in range(self.cols):
            self.cols= self.cols.append(cols[i])
        print()
        """
    def checkDims(self):
        return [nrows, ncols]

    def addMatrix(self, Matrix M):

    def subtractMatrix(self, Matrix M):

    def multiplyCompatible(self, Matrix M):
        if (self.checkDims)[1] == Matrix.checkDims[0]:
            return True
        return false


    def mutliplyMatrix(self, Matrix M):


    def transpose(self):


    def checkSquare(self):


    
v1 = Vector([1, 2, 3])
v2 = Vector([1,4, 3])

print(v1.scalarMultiply(3))


m = Matrix( [v1,v2])
print(v1.dotProd(v2))
