const D = JSON.parse(document.getElementById('board-data').textContent);
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = n => n == null ? '—' : Number(n).toLocaleString('en-US');
const byName = Object.fromEntries(D.skills.map(s => [s.name.toLowerCase(), s]));
const I = D.i18n || {};

// ---- i18n state ----
const ZH_DOM = {};
document.querySelectorAll('[data-i18n]').forEach(el=>ZH_DOM[el.dataset.i18n]=el.textContent);
document.querySelectorAll('[data-i18n-html]').forEach(el=>ZH_DOM[el.dataset.i18nHtml]=el.innerHTML);
document.querySelectorAll('[data-i18n-ph]').forEach(el=>ZH_DOM[el.dataset.i18nPh]=el.getAttribute('placeholder'));
document.querySelectorAll('[data-i18n-aria]').forEach(el=>ZH_DOM[el.dataset.i18nAria]=el.getAttribute('aria-label'));
const ZH_UI = {
 'installedBadge':'已安装','builtinBadge':'内置/插件','githubBadge':'GitHub 未安装',
 'sameCategory':'已有同类','allReady':'全部已具备','installMissing':'一键安装缺失（{n}）',
 'installing':'安装中…','install':'安装','nodeTitle':'点击查看技能详情',
 'nodeMissing':'该节点未收录于当前技能库',
 'summaryLine':'整理摘要 · 原始描述见详情',
 'resultCount':'共 {a} 条；显示 {b} 条。','loadMore':'显示更多',
 'drawerClose':'关闭','drawerGhFile':'GitHub 文件：','drawerCat':'类别：','drawerGroup':'对比组：',
 'drawerScenes':'场景标签：','drawerSource':'来源：','drawerSummary':'功能整理（基于原始描述）',
 'drawerInstall':'一键安装到本机技能目录','drawerCmd':'等效命令行（skills CLI）',
 'copy':'复制','copied':'已复制','drawerRaw':'原始描述（verbatim）',
 'drawerBoundary':'<strong>事实边界：</strong>原始描述直接取自对应 <code>SKILL.md</code> 的 frontmatter；功能整理与分类属于本站归纳。',
 'cmpNoteLabel':'选型判断（整理 / 推测性建议）：','cmpPrefixZh':'选型判断（整理）：',
 'recipeGoal':'目标：','recipeStep':'步骤','recipeSkill':'调用技能','recipeAction':'动作','recipePrompt':'示例提问 / 指令',
 'recipeGithub':'可选 GitHub 技能：','recipeNote':'边界与说明：',
 'lastUpdate':'最近更新：','modeQuick':'仅本机','modeFull':'完整',
 'updating':'正在刷新本机技能与 GitHub 清单…','updateFailed':'更新失败：',
 'updateDone':'内容已更新，正在重新载入…','updatePending':'更新仍在进行，请稍后刷新页面',
 'staticPreview':'当前为静态预览，无法触发更新',
 'staticHint':'静态预览无法直接写文件。请双击运行 <code>update_board.bat</code>，或运行 <code>python server.py</code> 后打开 <code>http://127.0.0.1:8765/</code>。',
 'installToast':'已安装 {n} 项技能，正在刷新页面…',
 'installPartial':'安装结果：成功 {a}/{b}；{err}',
 'installStatic':'静态预览无法写入本机。请运行 <code>python server.py</code> 后打开 http://127.0.0.1:8765/ 再安装，或复制命令：{cmd}',
 'navNote':'TOTAL {n} ENTRIES',
};
let LANG='zh-CN';
try{const saved=localStorage.getItem('skillStationLang'); if(saved==='en'||saved==='zh-CN') LANG=saved;}catch(e){}
const t = k => (LANG==='en' && I.ui && I.ui[k]) || ZH_UI[k] || ZH_DOM[k] || k;
const f = (s, vars) => String(s).replace(/\{(\w+)\}/g,(_,k)=>vars[k] ?? '');
const tr = (map, v) => (LANG==='en' && map && map[v]) || v;
const trCat = c => tr(I.categories, c);
const trCol = c => tr(I.columns, c);
const trScene = s => tr(I.scenes, s);
const trGroup = g => (LANG==='en' && I.groups && I.groups[g]) || tr(I.comparison_titles, g) || g;
const trPhrase = s => tr(I.phrases, s);
const trStatusLabel = v => {
  if(LANG!=='en' || !v) return v;
  if(v.startsWith('GitHub · ')) return 'GitHub · ' + trPhrase(v.slice(9));
  return trPhrase(v) || v;
};

let toastTimer;
function toast(msg, err=false){
  const tEl=$('toast'); tEl.innerHTML=msg; tEl.className='toast on'+(err?' err':'');
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>tEl.classList.remove('on'),5200);
}
function switchView(v){
  [...$('mainNav').querySelectorAll('button')].forEach(x=>x.classList.toggle('active',x.dataset.view===v));
  [...$('dock').querySelectorAll('.dock-item[data-view]')].forEach(x=>x.classList.toggle('active',x.dataset.view===v));
  document.querySelectorAll('section').forEach(s=>s.classList.toggle('active',s.id==='view-'+v));
  window.scrollTo({top:0,behavior:'smooth'});
}
$('mainNav').addEventListener('click', e=>{const b=e.target.closest('button'); if(b) switchView(b.dataset.view);});
$('dock').addEventListener('click', e=>{
  const b=e.target.closest('button'); if(!b) return;
  if(b.id==='dockUpdate') triggerUpdate();
  else if(b.id==='dockLang') setLang(LANG==='en'?'zh-CN':'en');
  else if(b.dataset.view) switchView(b.dataset.view);
});
$('langSwitch').addEventListener('click', e=>{
  const b=e.target.closest('button[data-lang]'); if(b) setLang(b.dataset.lang);
});
document.querySelectorAll('[data-goto]').forEach(b=>b.addEventListener('click',()=>switchView(b.dataset.goto)));

// Glass Dock proximity magnification (#08)
const dockItems=[...$('dock').querySelectorAll('.dock-item')];
$('dock').addEventListener('mousemove', e=>{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches || matchMedia('(max-width:900px)').matches) return;
  dockItems.forEach(it=>{
    const r=it.getBoundingClientRect(), cx=r.left+r.width/2, d=Math.abs(e.clientX-cx);
    const s=d<64 ? 1 + 0.20*(1-d/64) : (d<125 ? 1 + 0.07*(1-(d-64)/61) : 1);
    it.style.transform='scale('+s.toFixed(3)+')';
  });
});
$('dock').addEventListener('mouseleave', ()=>dockItems.forEach(it=>it.style.transform=''));

// Magnetic Button (#05) — hero CTA only
const mag=$('updateBtn');
if(!matchMedia('(prefers-reduced-motion: reduce)').matches && !matchMedia('(max-width:900px)').matches){
  mag.addEventListener('mousemove', e=>{
    const r=mag.getBoundingClientRect(), cx=r.left+r.width/2, cy=r.top+r.height/2;
    const dx=e.clientX-cx, dy=e.clientY-cy, dist=Math.hypot(dx,dy);
    mag.style.transform = dist<100 ? 'translate('+(dx*0.32).toFixed(1)+'px,'+(dy*0.32).toFixed(1)+'px)' : '';
  });
  mag.addEventListener('mouseleave', ()=>mag.style.transform='');
}

// Card Spotlight (#02) on bundles
document.addEventListener('mousemove', e=>{
  const b=e.target.closest('.bundle'); if(!b || matchMedia('(max-width:900px)').matches) return;
  const r=b.getBoundingClientRect();
  b.style.setProperty('--mx',(e.clientX-r.left)+'px');
  b.style.setProperty('--my',(e.clientY-r.top)+'px');
});

// Overview
const m=D.meta;
$('heroInstalled').textContent=m.local_count;
$('heroMissing').textContent=m.github_uninstalled;
$('heroBundles').textContent=D.bundles.length;
const catNotes={
 '文案与表达':'提示词优化、去 AI 味、多语种润色与面向 Agent 的写作规范',
 '视频与音频':'模型生成、确定性渲染、配音口型、剪辑封装与视频下载',
 'PPT 与文档':'PPT/Word/PDF 生成解析、图片转可编辑 PPT、本地与云端 OCR',
 '网页与设计':'品牌 DESIGN.md、动效提示词、设计系统、数据看板与发布',
 '复刻与逆向':'参考视频拆解、同款复刻、社媒二创与已发布软件逆向',
 '工程研发':'需求对齐、规格与工单、TDD、诊断、架构、评审与护栏',
 '知识与阅读':'微信读书、IMA、知识分类、词库维护与实时检索',
 '本地模型与自动化':'本机模型部署、零积分生图、每日积分与用量分析',
 '游戏与 3D':'浏览器游戏、3D 微缩场景与立体绘本'
};
function renderOverview(){
  $('navNote').textContent=f(t('navNote'),{n:m.total});
  $('catSummary').innerHTML = D.categories.map(c=>{
    const fn=arr=>arr.filter(x=>x.category===c).length;
    const note=(LANG==='en' && I.cat_notes && I.cat_notes[c]) || catNotes[c] || '';
    return `<tr><td><strong>${esc(trCat(c))}</strong></td><td>${fn(D.skills.filter(x=>x.status==='installed'))}</td><td>${fn(D.skills.filter(x=>x.status==='builtin'))}</td><td>${fn(D.skills.filter(x=>x.status==='github'&&!x.note))}</td><td class="small">${esc(note)}</td></tr>`;
  }).join('');
  $('repoSummary').innerHTML=m.repo_stats.map(r=>
   `<tr><td><a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.repo)}</a></td><td>${fmt(r.stars)}</td><td>${r.total_skills} / ${r.listed_skills}</td><td>${r.installed_or_equiv}</td><td class="small">${esc(r.pushed_at)} · ${esc((r.description||'').slice(0,100))}</td></tr>`
  ).join('');
}

// Bundles + install
function statusOf(name){ const s=byName[name.toLowerCase()]; return s ? s.status : 'missing'; }
function renderBundles(){
  $('bundlesList').innerHTML=D.bundles.map((b,i)=>{
    const bb=(LANG==='en' && I.bundles && I.bundles[b.id]) ? {...b,...I.bundles[b.id]} : b;
    const chain=bb.chain.map((n,idx)=>{
      const st=statusOf(n), cls=st==='github'?' gh':'';
      const label=(st==='installed'?'● ':st==='builtin'?'◆ ':st==='github'?'○ ':'')+n;
      return (idx?'<span class="chain-arrow">→</span>':'')+`<button class="chain-item${cls}" data-name="${esc(n)}" title="${esc(t('nodeTitle'))}">${esc(label)}</button>`;
    }).join('');
    const btn=bb.install.length
      ? `<button class="btn-install" data-bundle="${esc(bb.id)}">${esc(f(t('installMissing'),{n:bb.install.length}))}</button>`
      : '<span class="badge installed">'+esc(t('allReady'))+'</span>';
    return `<article class="bundle reveal" style="--i:${i}">
      <div class="bundle-head">
        <div style="display:flex;gap:18px;align-items:flex-start">
          <div class="bundle-num">${String(i+1).padStart(2,'0')}</div>
          <div><div class="bundle-tag">${esc(bb.tag)}</div><h3 class="bundle-title" style="margin-top:4px">${esc(bb.title)}</h3></div>
        </div>
        ${btn}
      </div>
      <p class="bundle-synergy">${esc(bb.synergy)}</p>
      <div class="chain">${chain}</div>
    </article>`;
  }).join('');
}
$('bundlesList').addEventListener('click', e=>{
  const inst=e.target.closest('[data-bundle]');
  if(inst){ installList(D.bundles.find(b=>b.id===inst.dataset.bundle).install, inst); return; }
  const node=e.target.closest('[data-name]');
  if(node){ const s=byName[node.dataset.name.toLowerCase()]; if(s) openDrawer(s); else toast(t('nodeMissing'),true); }
});

async function installList(items, btn){
  if(!items || !items.length) return;
  try{
    btn.disabled=true; const old=btn.textContent; btn.textContent=t('installing');
    const r=await fetch('/api/install',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({skills:items})});
    if(!r.ok) throw new Error('endpoint');
    const j=await r.json();
    const ok=j.results.filter(x=>x.ok).length;
    if(ok===items.length){ toast(f(t('installToast'),{n:ok})); setTimeout(()=>location.reload(),700); }
    else{
      btn.disabled=false; btn.textContent=old;
      const bad=j.results.find(x=>!x.ok)||{};
      toast(f(t('installPartial'),{a:ok,b:items.length,err:esc(bad.error||bad.reason||'—')}),true);
    }
  }catch(e){
    btn.disabled=false;
    toast(f(t('installStatic'),{cmd:items.map(x=>'npx skills add '+x.repo+' --skill '+x.name+' -g -y').join(' ; ')}),true);
  }
}
function installOne(s, btn){
  if(!s || s.status!=='github' || !s.install) return;
  const repo=s.source.match(/GitHub:\s*([^\s·]+)/);
  const repoName=repo?repo[1]:'';
  installList([{repo:repoName,path:s.id.replace('gh/'+repoName+'/',''),name:s.name}],btn);
}

// Catalog
const SCENES=['文案','视频','PPT','网页','复刻工具'];
const catSel=$('fCat');
function fillSelects(){
  const curCat=catSel.value, curScene=$('fScene').value;
  catSel.innerHTML='<option value="">'+esc(t('fCatAll'))+'</option>'+D.categories.map(c=>`<option value="${esc(c)}">${esc(trCat(c))}</option>`).join('');
  catSel.value=curCat;
  $('fScene').innerHTML='<option value="">'+esc(t('fSceneAll'))+'</option>'+SCENES.map(s=>`<option value="${esc(s)}">${esc(trScene(s))}</option>`).join('');
  $('fScene').value=curScene;
  $('quickScenes').innerHTML=SCENES.map(s=>`<button class="chip${quickScene===s?' on':''}" data-s="${s}">${esc(trScene(s))}</button>`).join('');
}
let quickScene='', shown=60, filtered=[];
function badge(s){
  if(s.status==='installed') return '<span class="badge installed">'+esc(t('installedBadge'))+'</span>';
  if(s.status==='builtin') return '<span class="badge builtin">'+esc(t('builtinBadge'))+'</span>';
  return '<span class="badge github">'+(s.note?esc(trPhrase(s.note)):esc(t('githubBadge')))+'</span>';
}
function shortText(s){const txt=s.summary||s.desc||'';return txt.length>185?txt.slice(0,185)+'…':txt;}
function applyFilter(){
  const q=$('q').value.trim().toLowerCase(), st=$('fStatus').value, cat=$('fCat').value, sc=$('fScene').value||quickScene;
  filtered=D.skills.filter(s=>{
    if(st&&s.status!==st) return false;
    if(cat&&s.category!==cat) return false;
    if(sc&&!s.scenes.includes(sc)) return false;
    if(q&&!((s.name+' '+s.desc+' '+s.summary+' '+s.source+' '+s.category).toLowerCase().includes(q))) return false;
    return true;
  });
  shown=60; renderCatalog();
}
function renderCatalog(){
  $('resultCount').textContent=f(t('resultCount'),{a:filtered.length,b:Math.min(shown,filtered.length)});
  $('catalogBody').innerHTML=filtered.slice(0,shown).map((s,i)=>{
    const act=(s.status==='github'&&!s.note&&s.install)
      ? `<button class="btn-mini" data-install="${i}">${esc(t('install'))}</button>`
      : (s.status==='github'?'<span class="badge">'+esc(t('sameCategory'))+'</span>':'');
    return `<tr data-i="${i}"><td><span class="mono"><strong>${esc(s.name)}</strong></span></td><td>${badge(s)}</td><td class="small">${esc(trCat(s.category))}</td>
      <td>${esc(shortText(s))}${s.summary?'<span class="summary-line">'+esc(t('summaryLine'))+'</span>':''}</td>
      <td><div class="tagrow">${s.scenes.map(x=>`<span class="badge">${esc(trScene(x))}</span>`).join('')}${act}</div></td></tr>`;
  }).join('');
  $('loadMore').style.display=shown<filtered.length?'':'none';
}
$('catalogBody').addEventListener('click', e=>{
  const ib=e.target.closest('[data-install]');
  if(ib){ e.stopPropagation(); installOne(filtered[Number(ib.dataset.install)],ib); return; }
  const trEl=e.target.closest('tr'); if(trEl) openDrawer(filtered[Number(trEl.dataset.i)]);
});
$('loadMore').addEventListener('click',()=>{shown+=60;renderCatalog();});
['q','fStatus','fCat','fScene'].forEach(id=>$(id).addEventListener('input',applyFilter));
$('quickScenes').addEventListener('click',e=>{
  const b=e.target.closest('button'); if(!b) return;
  quickScene=quickScene===b.dataset.s?'':b.dataset.s;
  [...$('quickScenes').children].forEach(x=>x.classList.toggle('on',x.dataset.s===quickScene));
  $('fScene').value=quickScene; applyFilter();
});

// Drawer
function openDrawer(s){
  if(!s) return;
  const ghLink=s.url?`<div class="kv"><b>${esc(t('drawerGhFile'))}</b><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.url)}</a></div>`:'';
  const canInstall=s.status==='github'&&!s.note&&s.install;
  const instBtn=canInstall?'<button class="btn-install" id="drawerInstall">'+esc(t('drawerInstall'))+'</button>':'';
  const cmd=s.install?`<h3>${esc(t('drawerCmd'))}</h3><div class="cmd"><code>${esc(s.install)}</code><button id="copyCmd">${esc(t('copy'))}</button></div>`:'';
  $('drawerBody').innerHTML=`
    <div class="kicker">${esc(trStatusLabel(s.statusLabel))}</div>
    <h2 style="margin:4px 0 10px"><span class="mono">${esc(s.name)}</span></h2>
    <div class="kv"><b>${esc(t('drawerCat'))}</b>${esc(trCat(s.category))}　<b>${esc(t('drawerGroup'))}</b>${esc(trGroup(s.group) || tr(I.comparison_titles, D.group_names[s.group]||s.group))}</div>
    <div class="kv"><b>${esc(t('drawerScenes'))}</b>${s.scenes.length?s.scenes.map(x=>esc(trScene(x))).join(LANG==='en'?', ':'、'):'—'}</div>
    <div class="kv"><b>${esc(t('drawerSource'))}</b><span class="mono">${esc(s.source)}</span></div>
    ${ghLink}
    ${s.summary?`<h3>${esc(t('drawerSummary'))}</h3><p>${esc(s.summary)}</p>`:''}
    ${instBtn}
    <h3>${esc(t('drawerRaw'))}</h3><div class="raw">${esc(s.desc)}</div>
    ${cmd}
    <div class="note">${t('drawerBoundary')}</div>`;
  const cp=$('copyCmd'); if(cp) cp.addEventListener('click',()=>{navigator.clipboard?.writeText(s.install);cp.textContent=t('copied');});
  const ib=$('drawerInstall'); if(ib) ib.addEventListener('click',()=>installOne(s,ib));
  $('drawer').classList.add('open');$('backdrop').classList.add('on');$('drawer').setAttribute('aria-hidden','false');
}
function closeDrawer(){$('drawer').classList.remove('open');$('backdrop').classList.remove('on');$('drawer').setAttribute('aria-hidden','true');}
$('closeDrawer').addEventListener('click',closeDrawer);
$('backdrop').addEventListener('click',closeDrawer);
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeDrawer();});

// Comparisons
let cmp=D.comparisons[0].id;
function renderCmpNav(){
  $('cmpNav').innerHTML=D.comparisons.map(c=>`<button data-id="${c.id}" class="${c.id===cmp?'on':''}">${esc(tr(I.comparison_titles,c.title))}</button>`).join('');
}
function renderCmp(){
  const c=D.comparisons.find(x=>x.id===cmp);
  const ce=(LANG==='en' && I.comparison_text && I.comparison_text[c.id]) || {};
  [...$('cmpNav').children].forEach(b=>b.classList.toggle('on',b.dataset.id===cmp));
  const takeaway=(ce.takeaway||c.takeaway).replace(/^选型判断（整理）：/,'').replace(/^Selection judgment \(editorial\):\s*/,'');
  $('cmpContent').innerHTML=`<h2 style="font-size:24px">${esc(tr(I.comparison_titles,c.title))}</h2><p class="lead">${esc(ce.lead||c.lead)}</p>
    <table class="three"><thead><tr>${c.columns.map(x=>`<th>${esc(trCol(x))}</th>`).join('')}</tr></thead>
    <tbody>${c.rows.map(r=>'<tr>'+r.map((cell,i)=>`<td class="${i===0?'':'small'}">${i===0?'<span class="mono"><strong>'+esc(cell)+'</strong></span>':esc(cell)}</td>`).join('')+'</tr>').join('')}</tbody></table>
    <div class="note"><strong>${esc(t('cmpNoteLabel'))}</strong>${esc(takeaway)}</div>`;
}
$('cmpNav').addEventListener('click',e=>{const b=e.target.closest('button');if(b){cmp=b.dataset.id;renderCmp();}});

// Recipes
let rec=D.recipes[0].id;
function renderRecNav(){
  $('recipeNav').innerHTML=D.recipes.map(r=>`<button data-id="${r.id}" class="${r.id===rec?'on':''}">${esc(trScene(r.scene))} · ${esc(tr(I.recipe_titles,r.title))}</button>`).join('');
}
function renderRec(){
  const r=D.recipes.find(x=>x.id===rec);
  const re=(LANG==='en' && I.recipe_text && I.recipe_text[r.id]) || {};
  [...$('recipeNav').children].forEach(b=>b.classList.toggle('on',b.dataset.id===rec));
  $('recipeContent').innerHTML=`<h2 style="font-size:24px">${esc(tr(I.recipe_titles,r.title))}</h2><p class="lead">${esc(t('recipeGoal'))}${esc(re.goal||r.goal)}</p>
    <table class="three"><colgroup><col class="col-11"><col class="col-24"><col class="col-30"><col class="col-auto"></colgroup>
    <thead><tr><th>${esc(t('recipeStep'))}</th><th>${esc(t('recipeSkill'))}</th><th>${esc(t('recipeAction'))}</th><th>${esc(t('recipePrompt'))}</th></tr></thead>
    <tbody>${r.steps.map(([n,skill,action,prompt],idx)=>`<tr><td class="small">${esc(n)}</td><td><span class="mono"><strong>${esc(skill)}</strong></span></td><td>${esc(re.steps?.[idx]?.[0]||action)}</td><td class="small"><code>${esc(re.steps?.[idx]?.[1]||prompt)}</code></td></tr>`).join('')}</tbody></table>
    <div class="note"><strong>${esc(t('recipeGithub'))}</strong>${esc(re.github||r.github)}</div>
    <div class="note"><strong>${esc(t('recipeNote'))}</strong>${esc(re.note||r.note)}</div>`;
}
$('recipeNav').addEventListener('click',e=>{const b=e.target.closest('button');if(b){rec=b.dataset.id;renderRec();}});

// Sources
$('cites').innerHTML=D.citations.map(c=>`<li>${esc(c)}</li>`).join('');

// Language switch
let lastStatus=null;
function renderUpdateMsg(s){
  if(!s||!s.finished_at) return;
  $('updateMsg').textContent=f(t('lastUpdate'),{})+' '+s.finished_at.replace('T',' ').slice(0,16)+'（'+t(s.mode==='quick'?'modeQuick':'modeFull')+'）';
}
function setLang(l){
  LANG=(l==='en')?'en':'zh-CN';
  try{localStorage.setItem('skillStationLang',LANG);}catch(e){}
  document.documentElement.lang=LANG;
  document.title=(LANG==='en')?'Skill Station · Skills & Synergy Board':'Skill Station · 技能展示与协同装配板';
  document.querySelectorAll('[data-i18n]').forEach(el=>el.textContent=t(el.dataset.i18n));
  document.querySelectorAll('[data-i18n-html]').forEach(el=>el.innerHTML=t(el.dataset.i18nHtml));
  document.querySelectorAll('[data-i18n-ph]').forEach(el=>el.setAttribute('placeholder',t(el.dataset.i18nPh)));
  document.querySelectorAll('[data-i18n-aria]').forEach(el=>el.setAttribute('aria-label',t(el.dataset.i18nAria)));
  document.querySelectorAll('#langSwitch button').forEach(b=>b.classList.toggle('on',b.dataset.lang===LANG));
  $('dockLang').textContent=(LANG==='en')?'中文':'EN';
  fillSelects(); renderOverview(); renderBundles(); applyFilter(); renderCmpNav(); renderCmp(); renderRecNav(); renderRec();
  closeDrawer(); renderUpdateMsg(lastStatus);
}

// One-click update
(async function showLastUpdate(){
  try{const s=await (await fetch('/api/status',{cache:'no-store'})).json(); lastStatus=s; renderUpdateMsg(s);}catch(e){}
})();
async function triggerUpdate(){
  const btn=$('updateBtn'); if(btn.disabled) return;
  const t0=Date.now(); btn.disabled=true; $('updateMsg').textContent=t('updating');
  try{
    const r=await fetch('/api/update',{method:'POST',headers:{'Content-Type':'application/json'},body:'{"mode":"full"}'});
    if(!r.ok) throw new Error('no-endpoint');
    for(let i=0;i<120;i++){
      await new Promise(res=>setTimeout(res,2000));
      const s=await (await fetch('/api/status',{cache:'no-store'})).json();
      if(s.finished_at&&s.started_at&&Date.parse(s.started_at)>=t0-3000){
        if(s.ok){toast(t('updateDone'));setTimeout(()=>location.reload(),500);return;}
        $('updateMsg').textContent=t('updateFailed')+(s.errors||[]).join('；'); return;
      }
    }
    toast(t('updatePending'),true);
  }catch(e){$('updateMsg').innerHTML=t('staticHint');toast(t('staticPreview'),true);}
  finally{btn.disabled=false;}
}
$('updateBtn').addEventListener('click',triggerUpdate);
setLang(LANG);
