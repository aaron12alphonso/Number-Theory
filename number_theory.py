import matplotlib 
import matplotlib.pyplot as plt
import numpy as np
import math
import math as mat
import datetime
from functools import lru_cache

@lru_cache(maxsize=100000)
def setOfDivisors(n):# function returns set of divisors of n
    A=[a for a in range(1,mat.floor(mat.sqrt(n))+1) if (n%a)==0]    
    B=[int(n/a) for a in A]
    if mat.floor(mat.sqrt(n))**2==n:
        A=A+[int(mat.sqrt(n))]
    B.reverse()
    C=A+B #function returns value C
    return C

@lru_cache(maxsize=100000)
def isPrime(n):
    a=1
    A=[]
    while a**2<=n:
        if (n % a)==0:
            A=A+[a]
            if len(A)==2:
                break      
        a=a+1
    if n==1:
        return -1# if n=1 function returns -1
    else:
        if len(A)==2:
            return 0# if n is composite function returns 0
        elif len(A)==0:
            return 0# negatives and 0 return 0
        else:
            return 1 # if n is prime function returns 1

def gcd(a,b):#Find GCD of a and b using euclidean algorithm
    r=a%b
    while r>0:
        a=b
        b=r
        r=a%b
    return b

def firstNPrimes(n):
    t0= datetime.datetime.now()
    S=[]
    k=1
    while len(S)<n:
        if (k==1 or k==2):
            S=np.array([2])
            k=k+1
        else:
            for i in S:
                if i**2>k:
                    S=np.append(S,k)
                    k=k+1
                    break
                elif i**2<=k and (k%i)==0:
                    k=k+1
                    break
                else:
                    S=S
    t1=datetime.datetime.now()     
    return S

def primesLessThan(n):
    t0=datetime.datetime.now()
    def multiplesOfKLessThanN(k,n):
        B=np.array([k*t for t in range(2,n,1) if k*t<=n])
        return B
    S=range(1,n,1)
    A=np.array([1]*n)
    A[0]=0

    k=2
    while k**2<=n:
        B=multiplesOfKLessThanN(k,n)
        for i in B:
            A[i-1]=0
        for j in range(k+1,n,1):
            if A[j-1]==1:
                break
            else:
                j=j+1
        k=j
    K=np.array([i for i in range(1,n,1) if A[i-1]==1])
    t1=datetime.datetime.now()
    return K
    
def nthPrime(n):
    return firstNPrimes(n)[n-1]

def setOfPrimeDivisors(n):# set of prime divisors of n
    return [k for k in setOfDivisors(n) if isPrime(k)==1]

    
def highest_power(n,d):#highst power of d that divides n
    a=0
    while n% d**a==0:
        a=a+1
    return a-1

@lru_cache(maxsize=100000)
def primeFactorization(n):#prime factorization of n
    return [[x,highest_power(n,x)] for x in setOfPrimeDivisors(n)]

class arithmeticalFunction:
    def __init__(self,pythonFunction):
        self.function=pythonFunction

#Graph the Arithmetical Function
    def graph(self,startPoint,endPoint):
        a=startPoint
        b=endPoint
        fun=self.function
        X=range(a,b+1)
        Y=[fun(x) for x in X]
        plt.plot(X,Y,'o',markersize=5,color='red')
        
#Create the average of an arithmetical function
    def averageFunction(self):
        def averageOf(x):
            if x<1:
                return 0
            else:
                fun=self.function
                s=0
                n=1
                while n<=x:
                    s=s+fun(n)
                    n=n+1
                return s/x
        return realValuedFunction(averageOf)

class realValuedFunction:
    def __init__(self,pythonFunction):
        self.function=pythonFunction
        
#Graph the Average of an arithmetical function
    def graph(self,startPoint,endPoint,devider):
        a=startPoint
        b=endPoint
        n=devider
        fun=self.function
        h=(b-a)/n
        X=[a+i*h for i in range(0,n+1)]
        Y=[fun(a+i*h) for i in range(0,n+1)]
        plt.plot(X,Y,'o',markersize=1,color='red')     
        

# number theoretic functions##################################################
def mu(n): #returns the value of $\mu(n)$ for any positive integer n
    S=[]# array containing the prime powers in the prime factorization of n
    l=len(primeFactorization(n))
    for A in primeFactorization(n):
        S=S+[A[1]]
    if sum(S)>l:
        return 0
    else:
        return (-1)**l

def lamb(n):# returns the value of $\lambda(n)$ for any positive integer
    S=[]# array containing the prime powers in the prime factorization of n
    for A in primeFactorization(n):
        S=S+[A[1]]
    return (-1)**sum(S)


def mangoldt(n): #returns value of mangoldt function
    A=primeFactorization(n)
    l=len(setOfPrimeDivisors(n))
    if l==1:
        return mat.log(A[0][0])
    else:
        return 0


def divisorFunctionAt(k): # define the kth divisor function
    def kthDivisor(n):#Value of kth divisor function at n
        s=0
        for x in setOfDivisors(n):
            s=s+x**k
        return s
    return kthDivisor   

def averageDivisorFunction(k):# average of kth divisor function
    return arithmeticalFunctions.averageFunction(divisorFunction(k))

def chebychevsThetaFunction(x):
    P=[m for m in range(mat.floor(x)) if isPrime(m)==1]
    s=0
    for m in P:
        s=s+np.log(m)
    return s

def RZ(s):# RZ gives the riemann zeta vale for positive integers other then 1 and Eulers constant at 1
    a=0
    n=1
    b=1000
    while n<b:
        a=a+1/(n**s)
        n=n+1
    if s>1:
        return a
    elif s==1:
        return a-mat.log(b) 
    elif s>0:
        return a-(b**(1-s))/(1-s)
    else:
        return print("no value")
        
def AverageNumberOFPrimesLessThen(x):
    n=2
    s=len(primesLessThan(mat.floor(x)))
    return s/x
        
def PlotAverageNumberOfPrimesLessThen(n):
    a=2
    b=1000
    n=10000
    x=np.linspace(a,b,n)
    y=[AverageNumberOFPrimesLessThen(c) for c in x]
    z=[1/np.log(c) for c in x]
    plt.plot(x,z,'o',markersize=1,color='red')    
    plt.plot(x,y,'o',markersize=1, color='purple')
    plt.show()

mu=arithmeticalFunction(mu)
lamb=arithmeticalFunction(lamb)
mangoldt=arithmeticalFunction(mangoldt)
chebychevsThetaFunction=arithmeticalFunction(chebychevsThetaFunction)



#For 0 divisor function
dn=arithmeticalFunction(divisorFunctionAt(0))
avedn=dn.averageFunction()
log=realValuedFunction(np.log)

#For sigma_1

sigma1=arithmeticalFunction(divisorFunctionAt(1))
avesigma1=sigma1.averageFunction()

def asssigma1(x):
    return RZ(2)*x/2

asssigma1=realValuedFunction(asssigma1)

#For sigma_2

sigma2=arithmeticalFunction(divisorFunctionAt(2))
avesigma2=sigma2.averageFunction()

def asssigma2(x):
    return RZ(3)*(x**2)/3

asssigma2=realValuedFunction(asssigma2)

#For sigma_1/2

sigmahalf=arithmeticalFunction(divisorFunctionAt(1/2))
avesigmahalf=sigmahalf.averageFunction()

def asssigmahalf(x):
    return RZ(3/2)*(x**(1/2))/(3/2)

asssigmahalf=realValuedFunction(asssigmahalf)


#For sigma_-2

sigmam2=arithmeticalFunction(divisorFunctionAt(-2))
avesigmam2=sigmam2.averageFunction()

def asssigmam2(x):
    return RZ(3)

asssigmam2=realValuedFunction(asssigmam2)


#AverageNumberOFPrimesLessThen

ANOPT=realValuedFunction(AverageNumberOFPrimesLessThen)
def assANOPT(x):
    return 1/np.log(x)

assANOPT=realValuedFunction(assANOPT)


    



    
        








