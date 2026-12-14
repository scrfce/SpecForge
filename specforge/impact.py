import hashlib
class Impact:
 def __init__(self,store): self.s=store
 def analyze(self,cr):
  row=self.s.db.execute('select target from changes where id=?',(cr,)).fetchone()
  target=row[0] if row else 'R-001'
  tests=self.s.db.execute('select id from tests where req=? or spec=?',(target,target)).fetchall()
  return {'change':cr,'target':target,'tests':[x[0] for x in tests],'regenerate':[],'conflicts':[],'minimal':True}
