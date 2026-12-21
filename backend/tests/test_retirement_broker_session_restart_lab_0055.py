import sqlite3
import subprocess
import sys
from pathlib import Path

from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, sign, authenticate_session

def run_child(db_path, issued, counter, now, key):
    code = r'''
import sqlite3, sys
from worker.retirement_broker_session_auth_lab_0055 import CLIENT_ID, sign, authenticate_session
db, issued, counter, now = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
key=b"k"*32
payload=b"payload"
conn=sqlite3.connect(db)
sig=sign(CLIENT_ID,issued,counter,payload,key)
try:
    authenticate_session(conn,client_id=CLIENT_ID,issued_at=issued,counter=counter,payload=payload,signature=sig,key=key,now=now)
except Exception as exc:
    print(type(exc).__name__+":"+str(exc))
    raise
else:
    print("AUTH_OK")
'''
    return subprocess.run([sys.executable,"-c",code,str(db_path),str(issued),str(counter),str(now)],capture_output=True,text=True)

def test_replay_survives_process_restart(tmp_path):
    db=tmp_path/"session.db"
    first=run_child(db,1000,1,1000,b"k"*32)
    assert first.returncode==0
    assert "AUTH_OK" in first.stdout
    second=run_child(db,1001,1,1001,b"k"*32)
    assert second.returncode!=0
    assert "PermissionError:replay" in (second.stdout+second.stderr)

def test_next_counter_after_restart_is_accepted(tmp_path):
    db=tmp_path/"session.db"
    first=run_child(db,1000,1,1000,b"k"*32)
    assert first.returncode==0
    second=run_child(db,1001,2,1001,b"k"*32)
    assert second.returncode==0
    assert "AUTH_OK" in second.stdout
