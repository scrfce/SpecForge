from .dsl import Parser
class Engine:
 def __init__(self,text): self.program=Parser(text).parse()
 def validate(self):
  d=[]
  for m in self.program.machines.values():
   known=set(m['states'])
   for a,b,_ in m['transitions']:
    if a not in known or b not in known: d.append(f'ссылка на неизвестное состояние {a}->{b}')
   incoming={x for _,x,_ in m['transitions']}
   d += [f'недостижимое состояние {x}' for x in known-set(next(iter(known),''))-incoming if x not in {m['transitions'][0][0]}]
  return d
 def transition(self,machine,state,event):
  for a,b,e in self.program.machines[machine]['transitions']:
   if a==state and e==event:return b
  return None
