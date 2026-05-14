const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 8767;
const ROOT = __dirname;

http.createServer((req, res) => {
  let p = req.url === '/' ? '/index.html' : req.url;
  p = decodeURIComponent(p.split('?')[0]);
  const fullPath = path.join(ROOT, p);
  if (!fullPath.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  fs.readFile(fullPath, (err, data) => {
    if (err) { res.writeHead(404); return res.end('not found'); }
    const ext = path.extname(fullPath).toLowerCase();
    const mime = {'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json'}[ext] || 'application/octet-stream';
    res.writeHead(200, {'Content-Type': mime});
    res.end(data);
  });
}).listen(PORT, '127.0.0.1', () => console.log(`Server on http://127.0.0.1:${PORT}`));
