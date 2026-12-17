const fs=require('fs'),vm=require('vm'),assert=require('assert')
const html=fs.readFileSync('index.html','utf8'),nodes={},document={getElementById:id=>nodes[id]??={},createElement:()=>({click(){}})}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0]+`
for(metric=0;metric<3;metric++){page=0;draw();inspectPoint(0);assert(nodes.readout.textContent.includes('D0'));assert(nodes.view.innerHTML.includes('conic-gradient'));assert(nodes.view.innerHTML.includes('pathLength'))};metric=0
for(let kind of ['Formal events','Regional','Conference','Private','Meetup']){
 pick('kind',kind)
 for(page=0;page<10;page++){
  for(let k of [0,1,3,7,21,30]){
   state.k=k;draw()
   assert(!/NaN|undefined|Infinity/.test($('view').innerHTML));assert(exportRows.length)
  }
  $('export').onclick()
 }
 page=0
}
for(let e of data.summary){
 state={kind:e.kind,city:e.city,event:e.name,k:'30'}
 for(page=0;page<10;page++){
  draw();assert(!/NaN|undefined|Infinity/.test($('view').innerHTML),e.id+' '+page)
 }
}
page=0;pick('kind','Meetup');pick('city','London');pick('event',data.summary.filter(x=>x.city=='London').pop().name)
page=4;draw();assert(!$('view').innerHTML.includes('<td>D30</td>'))
page=9;sim=[30000,0,100,0];draw();assert($('estimate').innerHTML.includes('81,521,739'))
sim[3]=100;scenario();assert($('estimate').innerHTML.includes("Unreachable"))
`,{nodes,document,assert,URL,Blob,setTimeout:fn=>fn()})
console.log('All dashboard states passed')
