// The small door between the owner's phone and GitHub (Cloudflare Worker, free plan). It keeps the GitHub key; the phone never sees it.
// POST /app  {cmd}  with x-key = SHA-256(app key + "app")   POST /tg  updates from Telegram (secret header, owner's chat only)
const same=(a,b)=>{if(!a||!b||a.length!=b.length)return false;let r=0;for(let i=0;i<a.length;i++)r|=a.charCodeAt(i)^b.charCodeAt(i);return !r};
const run=(E,w,inputs)=>fetch(`https://api.github.com/repos/wealthwiztamil/new-channels/actions/workflows/${w}/dispatches`,{method:'POST',headers:{Authorization:'Bearer '+E.GH_TOKEN,Accept:'application/vnd.github+json','User-Agent':'my-channels'},body:JSON.stringify({ref:'main',inputs})});
const tg=(E,m,b)=>fetch(`https://api.telegram.org/bot${E.TG_TOKEN}/${m}`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});
export default{async fetch(q,E,x){
  const H={'Access-Control-Allow-Origin':'https://wealthwiztamil.github.io','Access-Control-Allow-Headers':'content-type,x-key','Access-Control-Allow-Methods':'POST'},p=new URL(q.url).pathname,J=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:{...H,'Content-Type':'application/json'}});
  if(q.method=='OPTIONS')return new Response(null,{headers:H});
  if(q.method!='POST')return new Response('ok');
  if(p=='/app'){if(!same(q.headers.get('x-key'),E.APP_KEY))return J({error:'key'},403);const t=await q.text();if(t.length>4000)return J({error:'too long'},400);try{JSON.parse(t)}catch{return J({error:'form'},400)}const r=await run(E,'app.yml',{cmd:t});return r.status==204||r.status==200?J({ok:1}):J({error:'GitHub '+r.status},502)}
  if(p=='/tg'){if(!same(q.headers.get('x-telegram-bot-api-secret-token'),E.TG_SECRET))return new Response('no',{status:403});
    const u=await q.json(),c=u.callback_query,m=u.message||{},who=String(c?c.from?.id:m.chat?.id||'');if(who!==E.ME)return new Response('ok');
    x.waitUntil((async()=>{if(c)await tg(E,'answerCallbackQuery',{callback_query_id:c.id,text:'சரி, வேலை ஆரம்பிச்சாச்சு'});else await tg(E,'sendChatAction',{chat_id:E.ME,action:'typing'});
      const r=await run(E,m.voice||m.audio?'bot.yml':'tg.yml',{update:JSON.stringify(c?{update_id:u.update_id,callback_query:{id:c.id,data:c.data}}:{update_id:u.update_id,message:{text:m.text,voice:m.voice||m.audio}})});if(r.status!=204&&r.status!=200)await tg(E,'sendMessage',{chat_id:E.ME,text:'⚠️ GitHub பதில் சொல்லல ('+r.status+'). Key முடிஞ்சிருக்கலாம், Claude கிட்ட சொல்லுங்க.'})})());
    return new Response('ok')}
  return new Response('no',{status:404})}};
