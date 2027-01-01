const columns = Object.keys(names);
const selectors = [...document.querySelectorAll('select')];
const search = document.querySelector('#query');
const params = new URLSearchParams(location.search);
selectors[1].value = columns.includes(params.get('lang')) ? params.get('lang') : 'es';
const fold = x => x.normalize('NFC').toLowerCase().replace(/[–—]/g,'-').trim();
const keys = rows.map(r=>fold(r.join(' | ')));
function draw(){
 const ids=selectors.map(x=>columns.indexOf(x.value));
 const q=fold(search.value);
 const matches=rows.filter((r,i)=>keys[i].includes(q));
 document.querySelector('#count').textContent=matches.length+' / '+rows.length;
 document.querySelectorAll('th').forEach((el,i)=>{el.textContent=names[columns[ids[i]]];el.lang=columns[ids[i]];el.dir='auto'});
 const fragment=document.createDocumentFragment();
 for(const row of matches){
  const tr=document.createElement('tr');
  for(const index of ids){
   const cell=tr.insertCell();
   cell.lang=columns[index];cell.dir=cell.lang==='ar'?'rtl':'ltr';cell.textContent=row[index];
  }
  fragment.append(tr);
 }
 document.querySelector('tbody').replaceChildren(fragment);
}
document.querySelector('form').addEventListener('input',draw);
draw();
