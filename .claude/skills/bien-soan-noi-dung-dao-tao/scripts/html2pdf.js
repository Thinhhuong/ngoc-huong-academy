// Xuất HTML thành PDF A4 + ảnh xem trước. Dùng: node html2pdf.js <file.html> <out.pdf>
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [html,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(html),{waitUntil:'networkidle'}).catch(()=>{});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true,margin:{top:'16mm',bottom:'16mm',left:'15mm',right:'15mm'}});
await b.close();console.log('Đã xuất',out,'— xem trước: pdftoppm -r 60 -png',out,'preview');})();
