import os,sys,json,sqlite3,uuid,shutil
from pathlib import Path
from PySide6.QtCore import Qt,QTimer
from PySide6.QtWidgets import *
ROOT=Path(__file__).resolve().parent
HOME=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'GameCollectionCommunity'; HOME.mkdir(parents=True,exist_ok=True)
DB=HOME/'desktop.sqlite3'
GROUPS=json.loads((ROOT/'plataformas.json').read_text(encoding='utf8')); PLAT=[p for v in GROUPS.values() for p in v]; MAKER={p:m for m,v in GROUPS.items() for p in v}
class Store:
 def __init__(self):
  self.c=sqlite3.connect(DB); self.c.execute('CREATE TABLE IF NOT EXISTS games(id TEXT PRIMARY KEY, data TEXT NOT NULL)'); self.c.execute('CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY)')
  if not self.c.execute("SELECT 1 FROM meta WHERE key='physical_seed_v23'").fetchone() or not any(g.get('physical')=='Sim' for g in self.all()):
   with sqlite3.connect(str(DB)+'.pre-v23.bak') as backup: self.c.backup(backup)
   with self.c:
    self.add_catalog(json.loads((ROOT/'catalogo.json').read_text(encoding='utf8')))
    self.c.execute("INSERT OR IGNORE INTO meta VALUES ('physical_seed_v23')")
 def add_catalog(self,items):
  existing={(g['console'],g['name'].strip().casefold()):g for g in self.all()}
  for g in items:
   if not isinstance(g,dict) or g.get('console') not in PLAT or not g.get('name') or not g.get('id'): raise ValueError('Registro inválido')
   if g.get('physical')!='Sim': continue
   key=(g['console'],g['name'].strip().casefold())
   if key in existing:
    old=existing[key]; old.update(physical='Sim',source=g.get('source',old.get('source',''))); self.put(old); continue
   if self.c.execute('SELECT 1 FROM games WHERE id=?',(g['id'],)).fetchone(): continue
   g=dict(g); g.update(owned=False,wish=False,price=0,date=''); self.put(g); existing[key]=g
 def all(self): return [json.loads(r[0]) for r in self.c.execute('SELECT data FROM games')]
 def put(self,g): self.c.execute('INSERT OR REPLACE INTO games VALUES (?,?)',(g['id'],json.dumps(g,ensure_ascii=False)))
 def merge(self,changes):
  for k,v in changes.items():
   if v is None: self.c.execute('DELETE FROM games WHERE id=?',(k,)); continue
   row=self.c.execute('SELECT data FROM games WHERE id=?',(k,)).fetchone(); g=json.loads(row[0]) if row else {}; g.update(v); g['id']=k
   if g.get('console') in PLAT+['Nintendo','Outro'] and g.get('name'): self.put(g)
class Editor(QDialog):
 def __init__(self,parent,g):
  super().__init__(parent); self.setWindowTitle('Dados do jogo'); self.g=dict(g); f=QFormLayout(self); self.fields={}
  for k,label in [('name','Nome'),('console','Console'),('region','Região'),('serial','Serial'),('physical','Mídia física'),('release_status','Situação do lançamento'),('release_date','Data de lançamento'),('source','Fonte de confirmação'),('price','Valor pago (R$)'),('date','Data (AAAA-MM-DD)'),('cover','URL da capa'),('notes','Observações'),('owned','Possuo'),('wish','Lista de desejos')]:
   if k in ('owned','wish'): w=QComboBox(); w.addItems(['Não','Sim']); w.setCurrentIndex(1 if g.get(k) else 0)
   elif k in ('console','physical','release_status'): w=QComboBox(); w.addItems(PLAT if k=='console' else ['A verificar','Lançado','Pré-venda','Anunciado'] if k=='release_status' else ['Sim']); val=str(g.get(k,'')); w.setCurrentText(val)
   elif k=='price': w=QDoubleSpinBox(); w.setMaximum(10000000); w.setValue(float(g.get(k) or 0))
   else: w=QLineEdit(str(g.get(k) or ''))
   self.fields[k]=w; f.addRow(label,w)
  b=QDialogButtonBox(QDialogButtonBox.Save|QDialogButtonBox.Cancel); b.button(QDialogButtonBox.Save).setText('Salvar'); b.button(QDialogButtonBox.Cancel).setText('Cancelar'); b.accepted.connect(self.accept); b.rejected.connect(self.reject); f.addRow(b); self.resize(560,540)
 def accept(self):
  for k,w in self.fields.items(): self.g[k]=(w.currentText()=='Sim') if k in ('owned','wish') else w.currentText() if isinstance(w,QComboBox) else w.value() if isinstance(w,QDoubleSpinBox) else w.text().strip()
  if not self.g['name']: QMessageBox.warning(self,'Dados','Informe o nome.'); return
  super().accept()
class Window(QMainWindow):
 def __init__(self):
  super().__init__(); self.s=Store(); self.setWindowTitle('Game Collection Manager — v2.4'); self.resize(1250,800); self.page=0; root=QWidget(); self.setCentralWidget(root); l=QVBoxLayout(root); title=QLabel('GAME COLLECTION MANAGER  /  MÍDIAS FÍSICAS  •  v2.4'); title.setStyleSheet('font-size:25px;font-weight:bold;color:#80b4ff'); l.addWidget(title); self.metrics=QLabel(); self.metrics.setStyleSheet('font-size:20px;padding:18px;background:#17263b;border-radius:10px'); l.addWidget(self.metrics)
  self.progress=QTreeWidget(); self.progress.setHeaderLabels(['Fabricante / console','Adquiridos / catálogo','Progresso']); self.progress.setMaximumHeight(190); self.progress.setColumnWidth(0,300); self.progress.setColumnWidth(1,220); l.addWidget(self.progress)
  bar=QHBoxLayout(); l.addLayout(bar); self.search=QLineEdit(); self.search.setPlaceholderText('Pesquisar nome, região ou serial'); bar.addWidget(self.search,2); self.maker=QComboBox(); self.maker.addItems(['Todos os fabricantes',*GROUPS]); bar.addWidget(self.maker); self.console=QComboBox(); bar.addWidget(self.console); self.status=QComboBox(); self.status.addItems(['Todos','Adquiridos','Faltantes','Desejos','Japão','Pré-venda','Anunciado','Lançado']); bar.addWidget(self.status)
  for label,fn in [('Novo jogo',self.new),('Editar',self.edit),('Excluir',self.delete),('Importar catálogo',self.import_catalog),('Backup',self.backup),('Restaurar',self.restore)]: b=QPushButton(label); b.clicked.connect(fn); bar.addWidget(b)
  self.table=QTableWidget(0,7); self.table.setHorizontalHeaderLabels(['Jogo','Console','Região','Serial','Possuo','Desejo','Valor']); self.table.setSelectionBehavior(QAbstractItemView.SelectRows); self.table.setEditTriggers(QAbstractItemView.NoEditTriggers); self.table.horizontalHeader().setSectionResizeMode(0,QHeaderView.Stretch); self.table.doubleClicked.connect(self.edit); l.addWidget(self.table,1)
  nav=QHBoxLayout(); l.addLayout(nav); prev=QPushButton('Anterior'); nxt=QPushButton('Próxima'); self.info=QLabel(); nav.addWidget(prev); nav.addWidget(self.info,1); nav.addWidget(nxt); prev.clicked.connect(lambda:self.move(-1)); nxt.clicked.connect(lambda:self.move(1)); self.timer=QTimer(self); self.timer.setSingleShot(True); self.timer.timeout.connect(self.filter); self.search.textChanged.connect(lambda:self.timer.start(200)); self.maker.currentTextChanged.connect(self.platforms); self.console.currentTextChanged.connect(self.filter); self.status.currentTextChanged.connect(self.filter); self.platforms(); self.refresh()
 def platforms(self,*a):
  self.console.blockSignals(True); self.console.clear(); self.console.addItems(['Todos os consoles',*GROUPS.get(self.maker.currentText(),PLAT)]); self.console.blockSignals(False)
  if hasattr(self,'games'): self.filter()
 def refresh(self):
  self.games=[g for g in self.s.all() if g.get('physical')=='Sim' and g.get('console') in PLAT]; n=len(self.games); owned=sum(bool(g.get('owned')) for g in self.games); price=sum(float(g.get('price') or 0) for g in self.games if g.get('owned')); self.metrics.setText(f'CATÁLOGO  {n:,}     |     ADQUIRIDOS  {owned:,}     |     FALTANTES  {n-owned:,}     |     INVESTIDO  R$ {price:,.2f}'); self.progress.clear(); counts={}
  for g in self.games:
   p=g['console']; a,b=counts.get(p,(0,0)); counts[p]=(a+bool(g.get('owned')),b+1)
  for m,ps in GROUPS.items():
   a=sum(counts.get(p,(0,0))[0] for p in ps); b=sum(counts.get(p,(0,0))[1] for p in ps)
   if not b: continue
   top=QTreeWidgetItem([m,f'{a} / {b}',f'{100*a/b if b else 0:.1f}%']); self.progress.addTopLevelItem(top)
   for p in ps:
    a,b=counts.get(p,(0,0))
    if not b: continue
    top.addChild(QTreeWidgetItem([p,f'{a} / {b}',f'{100*a/b if b else 0:.1f}%']))
  self.filter()
 def filter(self,*args):
  if not hasattr(self,'games'): return
  q=self.search.text().casefold(); m=self.maker.currentText(); p=self.console.currentText(); s=self.status.currentText(); self.filtered=[g for g in self.games if (m not in GROUPS or MAKER.get(g['console'])==m) and (p not in PLAT or g['console']==p) and q in ' '.join(str(g.get(k,'')) for k in ('name','region','serial')).casefold() and (s=='Todos' or s=='Adquiridos' and g.get('owned') or s=='Faltantes' and not g.get('owned') or s=='Desejos' and g.get('wish') or s in ('Pré-venda','Anunciado','Lançado') and g.get('release_status')==s or s=='Japão' and 'japan' in str(g.get('region','')).lower())]; self.page=0; self.render()
 def move(self,d): self.page=max(0,min(self.page+d,max(0,(len(self.filtered)-1)//100))); self.render()
 def render(self):
  self.visible=self.filtered[self.page*100:(self.page+1)*100]; self.table.setRowCount(len(self.visible)); self.info.setText(f'{len(self.filtered)} resultados • Página {self.page+1} de {max(1,(len(self.filtered)+99)//100)}')
  for i,g in enumerate(self.visible):
   for j,v in enumerate([g['name'],g['console'],g.get('region'),g.get('serial'),'Sim' if g.get('owned') else 'Não','Sim' if g.get('wish') else 'Não',g.get('price',0)]): self.table.setItem(i,j,QTableWidgetItem(str(v or '')))
 def selected(self):
  i=self.table.currentRow(); return self.visible[i] if 0<=i<len(self.visible) else None
 def new(self): self.change({'id':'new-'+str(uuid.uuid4()),'console':self.console.currentText() if self.console.currentText() in PLAT else 'PS1'})
 def edit(self,*a):
  g=self.selected()
  if g: self.change(g)
 def change(self,g):
  d=Editor(self,g)
  if d.exec():
   with self.s.c: self.s.put(d.g)
   self.refresh()
 def delete(self):
  g=self.selected()
  if g and QMessageBox.question(self,'Excluir',f"Excluir {g['name']}?")==QMessageBox.Yes:
   with self.s.c: self.s.c.execute('DELETE FROM games WHERE id=?',(g['id'],))
   self.refresh()
 def import_catalog(self):
  p,_=QFileDialog.getOpenFileName(self,'Importar catálogo','','JSON (*.json)')
  if not p:return
  try:
   items=json.loads(Path(p).read_text(encoding='utf8'))
   if not isinstance(items,list): raise ValueError('Esperada lista JSON de jogos')
   with self.s.c: self.s.add_catalog(items)
   self.refresh()
  except Exception as e: QMessageBox.critical(self,'Erro',str(e))
 def backup(self):
  p,_=QFileDialog.getSaveFileName(self,'Backup','colecao.json','JSON (*.json)')
  if p: Path(p).write_text(json.dumps({'desktop_games':self.s.all()},ensure_ascii=False),encoding='utf8')
 def restore(self):
  p,_=QFileDialog.getOpenFileName(self,'Restaurar','','JSON (*.json)')
  if not p:return
  try:
   data=json.loads(Path(p).read_text(encoding='utf8'))
   with self.s.c:
    if 'desktop_games' in data:
     games=data['desktop_games']; assert isinstance(games,list); assert all(isinstance(g,dict) and g.get('id') and g.get('name') and g.get('console') in PLAT+['Nintendo','Outro'] for g in games); [self.s.put(g) for g in games]
    else: self.s.merge(data.get('changes',data))
   self.refresh()
  except Exception as e: QMessageBox.critical(self,'Erro',str(e))
if __name__=='__main__':
 app=QApplication(sys.argv); app.setStyle('Fusion'); app.setStyleSheet('QWidget{background:#101a2b;color:#e8efff;font-size:13px} QLineEdit,QComboBox,QDoubleSpinBox,QPushButton{background:#20334d;border:1px solid #385171;border-radius:6px;padding:7px} QPushButton:hover{background:#315e99} QHeaderView::section{background:#20334d;color:#e8efff;padding:7px} QTableWidget,QTreeWidget{alternate-background-color:#17263b;gridline-color:#26374f;selection-background-color:#315e99}'); w=Window(); w.show(); sys.exit(app.exec())
