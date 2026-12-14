// Render một file HTML ấn phẩm thành PNG (2x) rồi JPG, và báo phần tử bị tràn/cắt.
// Dùng: node render.js <file.html> <output.jpg> [width=1080] [height=1350]
const {chromium}=require('playwright');const path=require('path');const {execFileSync}=require('child_process');
(async()=>{
  const [html,out,w='1080',h='1350']=process.argv.slice(2);
  if(!html||!out){console.error('node render.js <file.html> <out.jpg> [w] [h]');process.exit(1);}
  const W=+w,H=+h,b=await chromium.launch();
  const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});
  await p.goto('file://'+path.resolve(html),{waitUntil:'networkidle'}).catch(()=>{});
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
  // Kiểm tra: chữ tràn khỏi khung, phần tử ra ngoài canvas, font fallback
  const report=await p.evaluate(([W,H])=>{
    const issues=[];
    document.querySelectorAll('body *').forEach(e=>{
      const r=e.getBoundingClientRect();if(!r.width||!r.height)return;
      const hasText=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!hasText&&e.tagName!=='IMG')return; // bỏ qua hình trang trí
      if(r.right>W+1||r.bottom>H+1)issues.push('Ra ngoài khung: <'+e.tagName.toLowerCase()+' class="'+e.className+'"> bottom='+Math.round(r.bottom)+' right='+Math.round(r.right));
      if(e.scrollHeight>e.clientHeight+2&&getComputedStyle(e).overflow==='hidden')issues.push('Bị cắt chữ: <'+e.tagName.toLowerCase()+' class="'+e.className+'">');
    });
    const fonts=[...new Set([...document.querySelectorAll('body *')].map(e=>getComputedStyle(e).fontFamily.split(',')[0].replace(/"/g,'').trim()))];
    return {issues:issues.slice(0,20),fonts,montserratLoaded:document.fonts.check('16px Montserrat')};
  },[W,H]);
  const png=out.replace(/\.jpe?g$/i,'')+'.png';
  await p.screenshot({path:png});await b.close();
  try{execFileSync('python3',['-c',`import cv2,sys;im=cv2.imread(sys.argv[1]);cv2.imwrite(sys.argv[2],im,[cv2.IMWRITE_JPEG_QUALITY,93])`,png,out]);}catch(e){console.log('Không chuyển được sang JPG (thiếu cv2) — dùng file PNG:',png);}
  console.log(JSON.stringify(report,null,2));console.log('Đã xuất:',out);
})();
