"""Separate Python web frontend. No ORM, database credentials or business mutations here."""
import os
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
from flask import Flask,request,render_template,Response,jsonify

app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=64*1024
BACKEND=os.environ.get('BACKEND_URL','http://127.0.0.1:8000').rstrip('/')
if not BACKEND.startswith(('http://127.0.0.1:','http://localhost:','https://')):
    raise RuntimeError('Use a loopback or HTTPS backend URL')
ALLOWED={'session':{'GET'},'login':{'POST'},'logout':{'POST'},'visits':{'GET'},'report':{'POST'},'prospect':{'POST'}}

@app.after_request
def secure(response):
    response.headers['X-Content-Type-Options']='nosniff'
    response.headers['X-Frame-Options']='DENY'
    response.headers['Referrer-Policy']='same-origin'
    if request.path.startswith('/api/'):response.headers['Cache-Control']='no-store'
    return response

@app.get('/')
def index():return render_template('field.html')

@app.get('/sw.js')
def worker():return app.send_static_file('sw.js')

@app.route('/api/<action>/',methods=['GET','POST'])
def proxy(action):
    if action not in ALLOWED or request.method not in ALLOWED[action]:return jsonify(error='Action non autorisée.'),404
    headers={k:request.headers[k] for k in ['Cookie','Content-Type','X-CSRFToken','Origin','Referer'] if k in request.headers}
    outbound=Request(BACKEND+'/api/field/'+action+'/',data=request.get_data() if request.method=='POST' else None,headers=headers,method=request.method)
    try:
        upstream=urlopen(outbound,timeout=12)
    except HTTPError as exc:upstream=exc
    except URLError:return jsonify(error='Serveur central indisponible. Le brouillon local est conservé.'),503
    with upstream:
        body=upstream.read(2_000_000);response=Response(body,status=upstream.status,content_type=upstream.headers.get('Content-Type','application/json'))
        for cookie in upstream.headers.get_all('Set-Cookie',[]):response.headers.add('Set-Cookie',cookie)
        return response

if __name__=='__main__':
    from waitress import serve
    serve(app,host='127.0.0.1',port=8001)
