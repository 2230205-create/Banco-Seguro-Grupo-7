import os, json, time, random, getpass
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import mysql.connector as db
from pathlib import Path

def conectar():
 return db.connect(host=os.getenv('DB_HOST','localhost'),user=os.getenv('DB_USER','root'),password=os.environ['DB_PASSWORD'],database='banco_g7',autocommit=True)
def ejecutar(i):
 a,b=(1,2) if i%2 else (2,1)
 errores=0
 for intento in range(15):
  c=conectar(); q=c.cursor()
  try:
   q.execute('SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED')
   q.callproc('transferir',(a,b,Decimal('10.00'),['Choloma','Tegucigalpa'][i%3==0],True))
   return True,errores
  except db.Error as e:
   if e.errno not in (1213,1205): return False,errores
   errores+=1
  finally: q.close();c.close()
  time.sleep(random.uniform(.02,.2))
 return False,errores

def medir():
 c=conectar();q=c.cursor();q.execute('SELECT SUM(saldo),MIN(saldo) FROM cuentas');total,minimo=q.fetchone();q.execute('SELECT COUNT(*) FROM transacciones');n=q.fetchone()[0];q.close();c.close();return total,minimo,n
if __name__=='__main__':
 if not os.getenv("DB_PASSWORD"): os.environ["DB_PASSWORD"]=getpass.getpass("Clave MySQL: ")
 antes,_,n=medir();inicio=time.time()
 with ThreadPoolExecutor(max_workers=24) as pool: r=list(pool.map(ejecutar,range(300)))
 despues,minimo,final=medir();ok=sum(x[0] for x in r)
 resultado=dict(inicial=str(antes),final=str(despues),confirmadas=ok,fallidas=300-ok,reintentos=sum(x[1] for x in r),registros=final-n,saldo_minimo=str(minimo),segundos=round(time.time()-inicio,2),integridad=antes==despues and minimo>=0 and final-n==ok)
 print(json.dumps(resultado,indent=2));Path(__file__).with_name('resultado.json').write_text(json.dumps(resultado),encoding='utf8')
