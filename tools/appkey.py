"""the key by which the app proves itself to the Worker: SHA-256 of the app's own key + 'app'. Printed only into a masked variable."""
import base64,hashlib,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));k=hashlib.pbkdf2_hmac('sha256',os.environ['DASH_PASSWORD'].strip().encode(),base64.b64decode(open(R+'/state/salt').read()),600000,32);print(hashlib.sha256(k+b'app').hexdigest())
