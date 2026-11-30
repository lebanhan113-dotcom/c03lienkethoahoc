#!/usr/bin/env python3
"""Local school server for Chemistry 10 WebApp. Python standard library only.
Deploy behind HTTPS with TEACHER_PASSWORD env and a private school network.
"""
import csv
import hmac
import io
import json
import os
import re
import sqlite3
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get('HOA10_DB_PATH', str(ASSETS / 'ket_qua.sqlite3')))
INDEX = ROOT / 'index.html'
PASSWORD = os.environ.get('TEACHER_PASSWORD', '')
MAX_PAYLOAD = 512 * 1024
IDENT = re.compile(r'^[A-Za-z0-9_.:-]{8,130}$')

def db():
    con=sqlite3.connect(DB_PATH, timeout=15)
    con.execute('PRAGMA busy_timeout=15000')
    con.row_factory=sqlite3.Row
    return con

def init():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with db() as con:
        con.executescript('''
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS visits (
          event_id TEXT PRIMARY KEY, visitor_id TEXT NOT NULL, visited_at TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_visit_visitor ON visits(visitor_id);
        CREATE TABLE IF NOT EXISTS starts (
          event_id TEXT PRIMARY KEY,visitor_id TEXT NOT NULL,student_id TEXT NOT NULL,
          student_name TEXT NOT NULL,class_name TEXT NOT NULL,activity TEXT NOT NULL,
          game_id TEXT NOT NULL,started_at TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_start_student ON starts(student_id);
        CREATE TABLE IF NOT EXISTS submissions (
          submission_id TEXT PRIMARY KEY,attempt_id TEXT NOT NULL,visitor_id TEXT NOT NULL,
          student_id TEXT NOT NULL,student_name TEXT NOT NULL,class_name TEXT NOT NULL,
          activity TEXT NOT NULL,game_id TEXT NOT NULL,title TEXT NOT NULL,
          mode TEXT NOT NULL,score INTEGER NOT NULL,max_score INTEGER NOT NULL,
          correct_count INTEGER NOT NULL,total_questions INTEGER NOT NULL,
          details_json TEXT NOT NULL,submitted_at TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS idx_sub_student ON submissions(student_id);
        CREATE INDEX IF NOT EXISTS idx_sub_class ON submissions(class_name);
        ''')

def validate_id(x):
    return isinstance(x,str) and bool(IDENT.fullmatch(x))

def smallstr(x,maxlen=100,minlen=1):
    return isinstance(x,str) and minlen<=len(x.strip())<=maxlen and not any(ord(c)<32 and c not in '\n\t' for c in x)

class Handler(BaseHTTPRequestHandler):
    server_version='Hoa10Server/2.0'
    def log_message(self, fmt, *args):
        # No student response bodies or credentials in logs.
        return
    def send(self, code, data, ctype='application/json; charset=utf-8'):
        if isinstance(data,dict):
            data=json.dumps(data,ensure_ascii=False).encode('utf-8')
        if isinstance(data,str):data=data.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type',ctype)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store' if ctype.startswith('application/json') else 'private, max-age=0')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        try:self.wfile.write(data)
        except BrokenPipeError:pass
    def error(self, status, message):self.send(status,{'error':message})
    def is_teacher(self):
        key=self.headers.get('X-Teacher-Key','')
        return bool(PASSWORD and key and hmac.compare_digest(key.encode('utf8'),PASSWORD.encode('utf8')))
    def get_json(self):
        try:n=int(self.headers.get('Content-Length','-1'))
        except ValueError:n=-1
        if n<=0 or n>MAX_PAYLOAD:raise ValueError('Kích thước yêu cầu không hợp lệ (giới hạn 256 KB).')
        if not self.headers.get('Content-Type','').startswith('application/json'):raise ValueError('Yêu cầu dữ liệu JSON.')
        try:obj=json.loads(self.rfile.read(n))
        except (UnicodeError,json.JSONDecodeError) as exc:raise ValueError('JSON không hợp lệ.') from exc
        if not isinstance(obj,dict):raise ValueError('Dữ liệu cần là một đối tượng JSON.')
        return obj
    def do_GET(self):
        uri=urlsplit(self.path);path=uri.path
        if path in ('/','/index.html'):
            if not INDEX.is_file():return self.error(404,'Chưa có index.html.')
            return self.send(200,INDEX.read_bytes(),'text/html; charset=utf-8')
        if path=='/favicon.ico':return self.send(204,b'','image/x-icon')
        if path=='/DuLieu_WebApp/ngan_hang_3_de.js':
            f=ASSETS/'ngan_hang_3_de.js'
            return self.send(200,f.read_bytes(),'text/javascript; charset=utf-8')
        if path=='/api/health':return self.send(200,{'online':True,'store':'SQLite','api_version':2})
        if path not in ('/api/stats','/api/results','/api/results.csv'):return self.error(404,'Không tìm thấy.')
        if not self.is_teacher():return self.error(403,'Sai mật khẩu quản trị hoặc chưa được cấp quyền.')
        if path=='/api/stats':
            with db() as con:
                return self.send(200,{
                 'visits':con.execute('SELECT COUNT(*) FROM visits').fetchone()[0],
                 'unique_visitors':con.execute('SELECT COUNT(DISTINCT visitor_id) FROM visits').fetchone()[0],
                 'participants_started':con.execute('SELECT COUNT(DISTINCT student_id) FROM starts').fetchone()[0],
                 'starts':con.execute('SELECT COUNT(*) FROM starts').fetchone()[0],
                 'participants_submitted':con.execute('SELECT COUNT(DISTINCT student_id) FROM submissions').fetchone()[0],
                 'exam_participants':con.execute("SELECT COUNT(DISTINCT student_id) FROM starts WHERE activity='exam'").fetchone()[0],
                 'exam_submissions':con.execute("SELECT COUNT(*) FROM submissions WHERE activity='exam'").fetchone()[0],
                 'submissions':con.execute('SELECT COUNT(*) FROM submissions').fetchone()[0],
                 'games':[dict(row) for row in con.execute('SELECT game_id, COUNT(*) as count FROM submissions GROUP BY game_id ORDER BY count DESC')],
                 'classes':[dict(row) for row in con.execute('SELECT class_name, COUNT(*) as count FROM submissions GROUP BY class_name ORDER BY class_name')],
                 'note':'Trình duyệt truy cập duy nhất là ước lượng; cùng một học sinh có thể dùng nhiều thiết bị.'})
        n=parse_qs(uri.query).get('limit',['200'])[0]
        try:limit=min(2000,max(1,int(n)))
        except ValueError:limit=200
        with db() as con:
            rows=[dict(r) for r in con.execute('SELECT submission_id,student_id,student_name,class_name,activity,game_id,title,mode,score,max_score,correct_count,total_questions,submitted_at FROM submissions ORDER BY submitted_at DESC LIMIT ?', (limit,))]
        if path=='/api/results':return self.send(200,{'rows':rows,'count':len(rows)})
        output=io.StringIO();writer=csv.writer(output)
        columns=['submission_id','student_name','class_name','activity','game_id','title','mode','score','max_score','correct_count','total_questions','submitted_at'];writer.writerow(columns)
        def prevent_formula(v):
            s=str(v if v is not None else '')
            return "'"+s if s.lstrip().startswith(('=','+','-','@')) else s
        for row in rows:writer.writerow([prevent_formula(row[k]) for k in columns])
        return self.send(200, '\ufeff'+output.getvalue(),'text/csv; charset=utf-8')
    def do_POST(self):
        path=urlsplit(self.path).path
        if path not in ('/api/visit','/api/start','/api/submit'):return self.error(404,'Không tìm thấy.')
        try:obj=self.get_json()
        except ValueError as e:return self.error(400,str(e))
        stamp=datetime.now(timezone.utc).isoformat(timespec='seconds')
        if path=='/api/visit':
            if not all(validate_id(obj.get(k)) for k in ('visitor_id','event_id')):return self.error(400,'Mã truy cập không hợp lệ.')
            with db() as con:con.execute('INSERT OR IGNORE INTO visits(event_id,visitor_id,visited_at) VALUES (?,?,?)',(obj['event_id'],obj['visitor_id'],stamp))
            return self.send(200,{'ok':True})
        if not all(validate_id(obj.get(k)) for k in ('visitor_id','student_id')):return self.error(400,'Mã người học không hợp lệ.')
        if not (smallstr(obj.get('student_name'),80,2) and smallstr(obj.get('class_name'),40,2)):return self.error(400,'Họ tên hoặc lớp chưa hợp lệ.')
        if path=='/api/start':
            if not validate_id(obj.get('event_id')):return self.error(400,'Mã lượt bắt đầu không hợp lệ.')
            if not (smallstr(obj.get('activity'),40) and smallstr(obj.get('game_id'),50)):return self.error(400,'Chủ đề không hợp lệ.')
            with db() as con:con.execute('''INSERT OR IGNORE INTO starts(event_id,visitor_id,student_id,student_name,class_name,activity,game_id,started_at) VALUES(?,?,?,?,?,?,?,?)''',tuple(obj[k] for k in ['event_id','visitor_id','student_id','student_name','class_name','activity','game_id'])+(stamp,))
            return self.send(200,{'ok':True})
        if not validate_id(obj.get('submission_id')) or not validate_id(obj.get('attempt_id')):return self.error(400,'Mã bài làm không hợp lệ.')
        for k,n in [('activity',40),('game_id',60),('title',180),('mode',30)]:
            if not smallstr(obj.get(k),n):return self.error(400,'Trường '+k+' không hợp lệ.')
        nums=['score','max_score','correct_count','total_questions']
        if any(type(obj.get(k)) is not int for k in nums):return self.error(400,'Điểm số không hợp lệ.')
        score,max_score,correct_count,questions=[obj[x] for x in nums]
        if not(0<=score<=max_score<=1000 and 0<=correct_count<=max_score and 1<=questions<=100):return self.error(400,'Điểm số ngoài phạm vi.')
        details=obj.get('question_details')
        if not isinstance(details,list) or len(details)!=questions:return self.error(400,'Danh sách câu hỏi không khớp số câu.')
        for q in details:
            if not isinstance(q,dict) or not smallstr(q.get('prompt'),1200):return self.error(400,'Câu hỏi có định dạng sai.')
        with db() as con:
            con.execute('''INSERT OR IGNORE INTO submissions(submission_id,attempt_id,visitor_id,student_id,student_name,class_name,activity,game_id,title,mode,score,max_score,correct_count,total_questions,details_json,submitted_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',(
              obj['submission_id'],obj['attempt_id'],obj['visitor_id'],obj['student_id'],obj['student_name'].strip(),obj['class_name'].strip(),obj['activity'],obj['game_id'],obj['title'],obj['mode'],score,max_score,correct_count,questions,json.dumps(details,ensure_ascii=False),stamp))
        return self.send(200,{'ok':True,'submission_id':obj['submission_id'],'note':'Điểm do WebApp gửi lên, phục vụ theo dõi học tập; không dùng làm kết quả thi có bảo mật.'})

def main():
    if len(PASSWORD)<12:raise SystemExit('Thiết lập TEACHER_PASSWORD (ít nhất 12 ký tự) trước khi chạy. Không đặt mật khẩu trong index.html.')
    init();host=os.getenv('HOA10_HOST','127.0.0.1');port=int(os.getenv('HOA10_PORT','8765'))
    print(f'WebApp Hóa học 10: http://{host}:{port}/  (CSDL: {DB_PATH})',flush=True)
    with ThreadingHTTPServer((host,port),Handler) as srv:srv.serve_forever()
if __name__=='__main__':main()
