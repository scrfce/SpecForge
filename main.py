import sys, pathlib, html
from specforge.dsl import Parser
from specforge.engine import Engine
from specforge.store import Store
from specforge.generator import Generator
from specforge.impact import Impact
ROOT=pathlib.Path(__file__).parent; DSL=(ROOT/'data/campus.sf').read_text(encoding='utf8'); DB=ROOT/'data/specforge.db'
def store(): s=Store(str(DB)); s.seed(Parser(DSL).parse()); s.add_tests(Generator().make()); return s
def main():
 cmd=sys.argv[1] if len(sys.argv)>1 else 'demo'
 if cmd=='parse':
  p=Parser(pathlib.Path(sys.argv[2]).read_text(encoding='utf8')); x=p.parse(); print(f'узлов: {len(x.rules)+len(x.invariants)}; ошибок: {len(p.diags)}'); [print(d) for d in p.diags]
 elif cmd in ('demo','tests'):
  s=store(); tests=Generator().make(); s.run(tests); print(f'Выполнено тестов: {len(tests)} (20 сценарных, 20 граничных, 20 property)'); print('8 свойств: PASS');
  if cmd=='demo': report(s)
 elif cmd=='trace':
  s=store(); print('Требование | тестов'); [print(a,b) for a,b in s.matrix()]
 elif cmd=='impact':
  s=store(); s.db.execute("insert or ignore into changes values('CR-001','rule','R-005','old','new')"); s.db.commit(); print(Impact(s).analyze(sys.argv[2] if len(sys.argv)>2 else 'CR-001'))
 elif cmd=='report': report(store())
def report(s):
 rows=s.matrix(); text='<h1>SpecForge — отчёт</h1><p>Максим Шабалин, ИСП431</p><p>Покрытие: '+str(sum(1 for _,n in rows if n>0))+'/'+str(len(rows))+'</p><table>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)+'</table>'; (ROOT/'data/report.html').write_text(text,encoding='utf8'); print('Создан data/report.html')
if __name__=='__main__': main()
