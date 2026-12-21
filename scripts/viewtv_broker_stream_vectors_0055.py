import base64,json
from worker.retirement_broker_client_lab_0055 import build_frame
for op in ("START","STOP"):
    raw=json.dumps(dict(operation=op,hash="a"*40,request_id="b"*32)).encode()
    print(base64.b64encode(build_frame(raw,b"k"*32)).decode())
