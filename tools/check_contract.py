"""Falla si Django invade public o si los repositorios discrepan en su contrato."""
import json,os,sys,hashlib
from pathlib import Path
import psycopg
system=Path(__file__).resolve().parents[1]
pg=Path(sys.argv[1])
schema=(system/'src/schema.json').read_bytes()
assert schema==(pg/'src/schema.json').read_bytes(), 'Contratos de sistema/PostgreSQL diferentes'
assert schema==(pg/'modelo/schema.json').read_bytes(), 'Modelo y adaptador PostgreSQL diferentes'
data=json.loads(schema)
assert len(data['tables'])==58
assert sum(bool(c['ref']) for t in data['tables'] for c in t['columns'])==90
with psycopg.connect(os.environ['DATABASE_URL']) as db:
    for table in data['tables']:
        cols={r[0] for r in db.execute('SELECT column_name FROM information_schema.columns WHERE table_schema=%s AND table_name=%s',('public',table['name']))}
        assert cols=={c['name'] for c in table['columns']}, (table['name'],cols)
    assert db.execute("SELECT to_regclass('sigd_control.django_migrations')").fetchone()[0]
    assert not db.execute("SELECT to_regclass('public.django_migrations')").fetchone()[0]
    assert 'employee_number' in {r[0] for r in db.execute("SELECT column_name FROM information_schema.columns WHERE table_schema='public' AND table_name='users'")}
print('58 tablas, 90 FK declaradas; contrato idéntico; migraciones Django aisladas de public.')
print('SHA256',hashlib.sha256(schema).hexdigest())
