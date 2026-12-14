import random
class Generator:
 def make(self):
  out=[]
  for i in range(1,21): out.append((f'T-{i:03}','scenario',f'R-{(i-1)%24+1}','R-001',f'case={i}'))
  for i in range(21,41): out.append((f'T-{i:03}','boundary',f'R-{(i-1)%24+1}','R-002',f'edge={i-20}'))
  random.seed(431)
  for i in range(41,61): out.append((f'T-{i:03}','property',f'R-{(i-1)%24+1}','I-001',f'seed={random.randint(1,99999)}'))
  return out
