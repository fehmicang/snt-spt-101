import json,os,re
D=os.path.dirname(os.path.abspath(__file__));R=D+'/../..'
P={l.split()[0]:[int(x) for x in l.split()[1:]] for l in open(D+'/secim.txt').read().replace(';','\n').split('\n') if l.strip()}
COL={'louvre':'#8a5a2b','orsay':'#2f6f8f','prado':'#a3262a','rijks':'#c96a12','aic':'#2f7d4f','petit':'#b0467a','taipei':'#0f7c74','smk':'#4a56a6'}
CITY={'Kopenhag':['Kopenhag','Copenhague','Copenhagen'],'Madrid':['Madrid']*3}
A={'Leonardo da Vinci':['Leonardo da Vinci','Léonard de Vinci'],'Raphael':['Raffaello','Raphaël'],'Michelangelo':['Michelangelo','Michel-Ange'],'Titian':['Tiziano','Titien'],'Paolo Veronese':['Paolo Veronese','Paul Véronèse'],'El Greco':['El Greco','Le Greco'],'Hieronymus Bosch':['Hieronymus Bosch','Jérôme Bosch'],'Pieter Bruegel the Elder':['Yaşlı Pieter Bruegel','Pieter Brueghel l\'Ancien'],'Jan Brueghel the Elder, Rubens':['Yaşlı Jan Brueghel ve Rubens','Jan Brueghel l\'Ancien et Rubens'],'Peter Paul Rubens':['Peter Paul Rubens','Pierre Paul Rubens'],'Lucas Cranach the Elder':['Yaşlı Lucas Cranach','Lucas Cranach l\'Ancien'],'Diego Velázquez':['Diego Velázquez','Diego Vélasquez'],'Francisco Goya':['Francisco Goya','Francisco de Goya'],'Frans Hals, Pieter Codde':['Frans Hals ve Pieter Codde','Frans Hals et Pieter Codde']}
EN={'Jan Brueghel the Elder, Rubens':'Jan Brueghel the Elder and Rubens','Frans Hals, Pieter Codde':'Frans Hals and Pieter Codde'}
M=[];used=set()
for f in('m1.txt','m2.txt'):
  for l in open(D+'/'+f,encoding='utf8'):
    l=l.rstrip('\n')
    if not l: continue
    p=l.split('|')
    if l[0]=='@':
      i=p[0][1:]; used.add('@'+i); M.append({'id':i,'n':p[1:4],'c':CITY.get(p[4],[p[4]]*3),'y':int(p[5]),'t':p[7:10],'col':COL[i],'im':P['@'+i],'r':[]}); assert len(p)==10,(i,len(p))
    elif l[0]=='#': assert len(p)==3; M[-1]['r'].append({'n':[p[0][1:]]+p[1:],'w':[]})
    else:
      assert len(p)==13,(p[0],len(p)); k=p[0]; used.add(k); a=p[2]
      M[-1]['r'][-1]['w'].append({'k':k,'a':(A.get(a,[a,a])+[EN.get(a,a)]) if a else 0,'y':int(p[3].rstrip('~')),'c':1 if p[3][-1]=='~' else 0,'t':p[4:7],'s':p[7:10],'i':p[10:13],'im':P[k]})
assert used==set(P),(used^set(P))
W=[w for m in M for r in m['r'] for w in r['w']]; assert len({w['k'] for w in W})==len(W)
open(R+'/data/muzeler.js','w',encoding='utf8').write('window.MUZELER='+json.dumps(M,ensure_ascii=False,separators=(',',':'))+';')
print([(m['id'],[len(r['w']) for r in m['r']]) for m in M],len(W),os.path.getsize(R+'/data/muzeler.js'))
