def circuit(A, B, C):
    n1 = A and B        
    n2 = B or C         
    n3 = B and C        
    n4 = n2 and n3      
    q = n1 or n4        
    return q
print(circuit(True,False,True))   
