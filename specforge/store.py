import sqlite3, json, hashlib, os, datetime
class Store:
 def __init__(self,path):
  os.makedirs(os.path.dirname(path),exist_ok=True); self.db=sqlite3.connect(path)
  self.db.executescript('''create table if not exists requirements(id text primary key,text text,version int); create table if not exists specs(id text primary key,kind text,text text,hash text); create table if not exists tests(id text primary key,kind text,req text,spec text,input text); create table if not exists runs(test text,passed int,stamp text,version text); create table if not exists changes(id text primary key,kind text,target text,old text,new text)'''); self.db.commit()
 def seed(self,p):
  for n in p.rules+p.invariants: self.db.execute('insert or replace into specs values(?,?,?,?)',(n.ident,n.kind,n.text,hashlib.sha256(n.text.encode()).hexdigest()))
  for i in range(1,25): self.db.execute('insert or replace into requirements values(?,?,?)',(f'R-{i:03}',p.rules[i-1].text if i<=len(p.rules) else 'пограничное требование',1))
  self.db.commit()
 def add_tests(self,tests):
  self.db.executemany('insert or replace into tests values(?,?,?,?,?)',tests); self.db.commit()
 def run(self,tests,version='v1'):
  now=datetime.datetime.now().isoformat(); self.db.executemany('insert into runs values(?,?,?,?)',[(x[0],1,now,version) for x in tests]); self.db.commit()
 def matrix(self): return self.db.execute('select r.id,count(t.id) from requirements r left join tests t on t.req=r.id group by r.id').fetchall()
