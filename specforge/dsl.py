from dataclasses import dataclass, field
import re
@dataclass
class Diagnostic: line:int; col:int; message:str
@dataclass
class Node: kind:str; ident:str; text:str; deps:list[str]=field(default_factory=list)
@dataclass
class Program: name:str; entities:list[Node]=field(default_factory=list); machines:dict=field(default_factory=dict); rules:list[Node]=field(default_factory=list); invariants:list[Node]=field(default_factory=list)
class Lexer:
 def __init__(self,s): self.s=s; self.tokens=[]; self.diags=[]
 def run(self):
  pat=re.compile(r'(?P<ws>\s+)|(?P<comment>#[^\n]*)|(?P<word>[A-Za-z_][\w-]*)|(?P<num>\d+)|(?P<sym>[{}();:,])')
  pos=0; line=1; col=1
  while pos<len(self.s):
   m=pat.match(self.s,pos)
   if not m: self.diags.append(Diagnostic(line,col,'неизвестный символ')); pos+=1; col+=1; continue
   t=m.group();
   if m.lastgroup=='ws':
    n=t.count('\n'); line+=n; col=(len(t.rsplit('\n',1)[-1])+1 if n else col+len(t))
   elif m.lastgroup not in ('comment',): self.tokens.append((m.lastgroup,t,line,col)) ; col+=len(t)
   pos=m.end()
  self.tokens.append(('eof','',line,col)); return self.tokens
class Parser:
 def __init__(self,s): self.ts=Lexer(s); self.t=self.ts.run(); self.i=0; self.diags=self.ts.diags
 def cur(self): return self.t[self.i]
 def take(self): x=self.cur(); self.i+=1; return x
 def accept(self,v):
  if self.cur()[1]==v: return self.take()
  return None
 def need(self,v):
  if self.accept(v): return
  _,_,l,c=self.cur(); self.diags.append(Diagnostic(l,c,f'ожидалось {v}'))
  while self.cur()[0]!='eof' and self.cur()[1] not in (';','}'): self.take()
  self.accept(';')
 def words(self,stop=';'):
  a=[]
  while self.cur()[0]!='eof' and self.cur()[1]!=stop: a.append(self.take()[1])
  return a
 def parse(self):
  self.need('forge'); name=self.take()[1]; p=Program(name); self.need('{')
  while self.cur()[0]!='eof' and self.cur()[1]!='}':
   k=self.take()[1]
   if k=='entity': p.entities.append(self.entity())
   elif k=='machine': self.machine(p)
   elif k in ('rule','invariant'):
    x=self.take(); text=' '.join(self.words()); self.need(';'); n=Node(k,x[1],text); n.deps=re.findall(r'R-\d+|I-\d+|[A-Z][A-Za-z]+\.\w+',text); (p.rules if k=='rule' else p.invariants).append(n)
   else: self.diags.append(Diagnostic(self.cur()[2],self.cur()[3],f'неизвестная конструкция {k}')); self.words(); self.need(';')
  self.accept('}'); return p
 def entity(self):
  name=self.take()[1]; self.need('{'); text='';
  while self.cur()[0]!='eof' and self.cur()[1]!='}': text+=' '.join(self.words())+' '; self.need(';')
  self.accept('}'); return Node('entity',name,text)
 def machine(self,p):
  name=self.take()[1]; self.need('{'); states=[]; trans=[]
  while self.cur()[0]!='eof' and self.cur()[1]!='}':
   k=self.take()[1]
   if k=='state': states.append(self.take()[1]); self.need(';')
   elif k=='from':
    a=self.take()[1]; self.need('to'); b=self.take()[1]; self.need('on'); e=self.take()[1]; self.need(';'); trans.append((a,b,e))
   else: self.words(); self.need(';')
  self.accept('}'); p.machines[name]={'states':states,'transitions':trans}
