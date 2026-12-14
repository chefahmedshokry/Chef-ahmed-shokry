(function(){
'use strict';
var $=function(id){return document.getElementById(id)},form=$('profile'),key='chefCareerCenter.professionalProfile.v1',lang='en',saving=false;
var fields=['name','headline','email','phone','location','link','nationality','availability','summary','experience','cuisines','kitchen','leadership','safety','certifications','education','languages','awards','portfolio'];
var w={
en:{saved:'Saved on this device.',notSaved:'Device saving is off.',saveFail:'Could not save in this browser.',imported:'Profile imported.',badFile:'Invalid profile backup.',cleared:'Profile cleared.',copied:'Profile text copied.',copyFail:'Copy unavailable. Select and copy manually.',confirmClear:'Clear all profile information from this device?',confirmImport:'Replace the current profile with this backup?'},
ar:{saved:'تم الحفظ على هذا الجهاز.',notSaved:'الحفظ على الجهاز غير مفعل.',saveFail:'تعذر الحفظ في هذا المتصفح.',imported:'تم استيراد الملف.',badFile:'نسخة احتياطية غير صالحة.',cleared:'تم مسح الملف.',copied:'تم نسخ نص الملف.',copyFail:'تعذر النسخ. حدد النص وانسخه يدوياً.',confirmClear:'هل تريد مسح جميع المعلومات من هذا الجهاز؟',confirmImport:'هل تريد استبدال الملف الحالي بهذه النسخة؟'}
};
function t(k){return w[lang][k]||k}
function values(){var d={};fields.forEach(function(k){d[k]=form.elements[k].value});return d}
function fill(d){fields.forEach(function(k){if(typeof d[k]==='string')form.elements[k].value=d[k].slice(0,12000)})}
function persist(){if(!saving)return;try{localStorage.setItem(key,JSON.stringify({app:'chef-career-profile',version:1,profile:values()}));$('status').textContent=t('saved')}catch(e){saving=false;$('save').checked=false;$('status').textContent=t('saveFail')}}
function setLang(next){lang=next;document.documentElement.lang=lang;document.documentElement.dir=lang==='ar'?'rtl':'ltr';document.querySelectorAll('[data-i]').forEach(function(n){var k=n.getAttribute('data-i');if(n.hasAttribute('data-i-placeholder'))n.placeholder=n.getAttribute('data-i-placeholder');else if(w[lang][k])n.textContent=n.getAttribute('data-i-'+lang)||n.textContent});$('language').textContent=lang==='ar'?'English':'العربية';}
function profileText(){var d=values(),labels={name:'Name',headline:'Professional headline',email:'Email',phone:'Phone',location:'Location',link:'Portfolio',nationality:'Nationality',availability:'Availability',summary:'Summary',experience:'Experience',cuisines:'Cuisines',kitchen:'Kitchen skills',leadership:'Leadership',safety:'Food safety',certifications:'Certificates',education:'Education',languages:'Languages',awards:'Awards',portfolio:'Portfolio'};return fields.filter(function(k){return d[k].trim()}).map(function(k){return labels[k]+'\n'+d[k].trim()}).join('\n\n')+'\n'}
form.addEventListener('input',persist);
$('language').addEventListener('click',function(){setLang(lang==='en'?'ar':'en')});
$('save').addEventListener('change',function(){saving=this.checked;if(saving)persist();else{try{localStorage.removeItem(key)}catch(e){}$('status').textContent=t('notSaved')}});
$('export').addEventListener('click',function(){var blob=new Blob([JSON.stringify({app:'chef-career-profile',version:1,profile:values()},null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='chef-professional-profile.json';a.click();URL.revokeObjectURL(url)});
$('import').addEventListener('click',function(){$('file').click()});
$('file').addEventListener('change',function(){var f=this.files&&this.files[0];if(!f)return;var reader=new FileReader();reader.onload=function(){try{var x=JSON.parse(String(reader.result));if(x.app!=='chef-career-profile'||x.version!==1||!x.profile||typeof x.profile!=='object')throw Error();if(!window.confirm(t('confirmImport')))return;fill(x.profile);persist();$('status').textContent=t('imported')}catch(e){$('status').textContent=t('badFile')}finally{$('file').value=''}};reader.readAsText(f)});
$('clear').addEventListener('click',function(){if(!window.confirm(t('confirmClear')))return;form.reset();try{localStorage.removeItem(key)}catch(e){}saving=false;$('save').checked=false;$('status').textContent=t('cleared')});
$('copy').addEventListener('click',function(){var txt=profileText();if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(function(){$('status').textContent=t('copied')}).catch(function(){$('status').textContent=t('copyFail')});else{$('status').textContent=t('copyFail')}});
$('download').addEventListener('click',function(){var blob=new Blob([profileText()],{type:'text/plain;charset=utf-8'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='chef-professional-profile.txt';a.click();URL.revokeObjectURL(url)});
try{var old=JSON.parse(localStorage.getItem(key)||'null');if(old&&old.app==='chef-career-profile'&&old.version===1&&old.profile){fill(old.profile);saving=true;$('save').checked=true}}catch(e){}
setLang('en');
})();