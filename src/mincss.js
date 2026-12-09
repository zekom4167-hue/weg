// mincss.js — تصغير app.css → app.min.css باستخدام csso
const path=require('path'), fs=require('fs');
const base='/downloads/weg/tools-min/node_modules/csso';
const csso=require(base);
const src=fs.readFileSync(path.join(__dirname,'app.css'),'utf8');
const out=csso.minify(src).css;
fs.writeFileSync(path.join(__dirname,'app.min.css'),out);
console.log('css', src.length, '->', out.length);
