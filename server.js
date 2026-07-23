const http = require('http');
const fs = require('fs');
const path = require('path');
const url = require('url');

const questions = [
  {
    id: 1,
    title: '一元二次方程的解法',
    content: '已知方程 x^2 - 5x + 6 = 0，求解。',
    answer: 'x = 2 或 x = 3',
    tags: ['数学', '一元二次方程']
  },
  {
    id: 2,
    title: '三角形内角和',
    content: '三角形三个内角的和是多少？',
    answer: '180度',
    tags: ['数学', '几何']
  },
  {
    id: 3,
    title: '酸碱中和反应',
    content: '酸和碱发生中和反应后会生成什么？',
    answer: '盐和水',
    tags: ['化学', '酸碱']
  },
  {
    id: 4,
    title: '光合作用',
    content: '植物进行光合作用的主要场所是什么？',
    answer: '叶绿体',
    tags: ['生物', '植物']
  },
  {
    id: 5,
    title: '数据库索引作用',
    content: '数据库中索引的主要作用是什么？',
    answer: '加快数据检索速度',
    tags: ['计算机', '数据库']
  }
];

function searchQuestions(keyword) {
  const normalized = keyword.trim().toLowerCase();
  if (!normalized) {
    return questions.slice(0, 10);
  }

  return questions.filter((item) => {
    const haystack = [
      item.title,
      item.content,
      item.answer,
      item.tags.join(' ')
    ]
      .join(' ')
      .toLowerCase();

    return haystack.includes(normalized);
  });
}

function sendJson(res, statusCode, payload) {
  res.writeHead(statusCode, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(payload));
}

function serveStaticFile(res, filePath, contentType) {
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Not Found');
      return;
    }

    res.writeHead(200, { 'Content-Type': contentType });
    res.end(data);
  });
}

const server = http.createServer((req, res) => {
  const parsedUrl = url.parse(req.url, true);
  const pathname = parsedUrl.pathname;

  if (pathname === '/api/search') {
    const keyword = parsedUrl.query.keyword || '';
    const results = searchQuestions(keyword);
    sendJson(res, 200, { keyword, count: results.length, results });
    return;
  }

  if (pathname === '/api/questions') {
    sendJson(res, 200, { count: questions.length, results: questions });
    return;
  }

  if (pathname === '/') {
    serveStaticFile(res, path.join(__dirname, 'public', 'index.html'), 'text/html; charset=utf-8');
    return;
  }

  const publicPath = path.join(__dirname, 'public', pathname);
  if (pathname.startsWith('/')) {
    const ext = path.extname(pathname);
    const contentTypeMap = {
      '.css': 'text/css; charset=utf-8',
      '.js': 'application/javascript; charset=utf-8',
      '.json': 'application/json; charset=utf-8',
      '.png': 'image/png',
      '.jpg': 'image/jpeg'
    };

    if (contentTypeMap[ext]) {
      serveStaticFile(res, publicPath, contentTypeMap[ext]);
      return;
    }
  }

  res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
  res.end('Not Found');
});

const port = process.env.PORT || 3000;
server.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});
