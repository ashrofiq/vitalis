#!/usr/bin/env python3
"""Server lokal sederhana untuk mencoba Vitalis sebagai PWA. Tidak perlu internet atau akun apa pun.

Pemakaian:  python3 serve.py [port]

Catatan pemasangan:
- Di komputer: buka http://localhost:8080 lalu pasang lewat ikon pasang di bilah alamat.
- Di ponsel Android (kabel USB, mode pengembang): jalankan  adb reverse tcp:8080 tcp:8080
  lalu buka http://localhost:8080 di Chrome ponsel. localhost dianggap aman, jadi bisa dipasang.
- Lewat Wi-Fi (http://IP-komputer:8080) halaman TIDAK bisa dipasang karena bukan https.
  Untuk itu gunakan layanan hosting statis https pilihan Anda.
"""
import http.server,os,socket,sys
PORT=int(sys.argv[1]) if len(sys.argv)>1 else 8080
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.webmanifest':'application/manifest+json','.js':'text/javascript','.svg':'image/svg+xml'}
    def end_headers(self):
        if self.path.split('?')[0].endswith(('sw.js','index.html','/')):
            self.send_header('Cache-Control','no-cache')
        super().end_headers()
    def log_message(self,*a):pass
def lan():
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);s.connect(('10.255.255.255',1));ip=s.getsockname()[0];s.close();return ip
    except Exception:return None
print('Vitalis berjalan di  http://localhost:%d'%PORT)
ip=lan()
if ip:print('Jaringan lokal       http://%s:%d  (tidak bisa dipasang, hanya untuk melihat)'%(ip,PORT))
print('Tekan Ctrl+C untuk berhenti.')
http.server.ThreadingHTTPServer(('',PORT),H).serve_forever()
