// copies the web app from the repo root into www/ for the Android build
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), www = path.join(__dirname, 'www');
fs.rmSync(www, { recursive: true, force: true }); fs.mkdirSync(path.join(www, 'img'), { recursive: true });
for (const f of ['index.html', 'manifest.webmanifest', 'notices.json']) fs.copyFileSync(path.join(root, f), path.join(www, f));
for (const f of fs.readdirSync(path.join(root, 'img'))) fs.copyFileSync(path.join(root, 'img', f), path.join(www, 'img', f));
console.log('www ready');
