<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#100d1e"><title>Cursed Countdown | Magrathea Move</title>
<style>
:root{--bg:#100d1e;--panel:#211a36;--ink:#f6f1ff;--muted:#b9afcf;--purple:#a78bfa;--pink:#f472b6;--cyan:#67e8f9;--line:rgba(207,190,255,.2);--danger:#fb7185}
*{box-sizing:border-box}body{margin:0;min-height:100vh;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(ellipse at 80% 0%,rgba(124,58,237,.25),transparent 42%),radial-gradient(ellipse at 0% 55%,rgba(14,165,233,.12),transparent 40%),var(--bg)}
.wrap{width:min(980px,calc(100% - 32px));margin:auto;padding:34px 0 48px}header{text-align:center;margin-bottom:26px}.eyebrow{color:var(--cyan);letter-spacing:.24em;text-transform:uppercase;font-size:.72rem;font-weight:800}
h1{margin:10px 0 8px;font-size:clamp(2rem,7vw,4rem);line-height:1;letter-spacing:-.045em;text-shadow:0 0 24px rgba(167,139,250,.45)}h1 span{color:var(--purple)}.subtitle{color:var(--muted);margin:0 auto;max-width:600px}
.seal{display:inline-flex;margin-top:17px;padding:7px 12px;border:1px solid var(--line);border-radius:99px;color:#ddd2ff;background:rgba(36,29,60,.7);font-size:.78rem}.seal:before{content:"✦";color:var(--pink);margin-right:8px}
.grid{display:grid;grid-template-columns:1fr 1.25fr;gap:18px}.card{background:linear-gradient(145deg,rgba(36,29,60,.96),rgba(25,21,43,.96));border:1px solid var(--line);border-radius:20px;padding:22px;box-shadow:0 16px 45px rgba(0,0,0,.24)}
.card h2{margin:0 0 6px;font-size:1.15rem}.kicker{color:var(--muted);font-size:.82rem;margin:0 0 18px}
.countdown{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.timebox{text-align:center;padding:14px 8px;border-radius:14px;background:rgba(12,10,24,.62);border:1px solid rgba(167,139,250,.22)}
.number{display:block;font-size:clamp(1.7rem,5vw,2.5rem);font-weight:850;color:var(--cyan);line-height:1.1}.unit{color:var(--muted);text-transform:uppercase;letter-spacing:.13em;font-size:.68rem}
.target{margin-top:14px;color:#e9ddff;font-size:.86rem;line-height:1.5;padding:11px 12px;border-left:3px solid var(--pink);background:rgba(244,114,182,.07);border-radius:0 10px 10px 0}
.form{display:flex;gap:9px;margin:17px 0 18px}input[type=text]{flex:1;min-width:0;border:1px solid var(--line);border-radius:12px;background:#100d1e;color:var(--ink);padding:12px 13px;font:inherit;outline:none}
input[type=text]:focus{border-color:var(--purple);box-shadow:0 0 0 3px rgba(167,139,250,.15)}button{border:0;border-radius:12px;padding:11px 15px;color:#160f27;background:linear-gradient(135deg,var(--purple),var(--pink));font:inherit;font-weight:800;cursor:pointer}
button:focus-visible,input:focus-visible{outline:2px solid var(--cyan);outline-offset:3px}.progress-head{display:flex;justify-content:space-between;gap:12px;color:var(--muted);font-size:.82rem;margin-bottom:8px}
.progress-track{height:11px;border-radius:99px;overflow:hidden;background:#0e0b19;border:1px solid var(--line)}.progress-fill{height:100%;width:0%;border-radius:inherit;background:linear-gradient(90deg,var(--cyan),var(--purple),var(--pink));transition:width .2s}
.task-list{list-style:none;margin:15px 0 0;padding:0;display:grid;gap:9px}.task{display:flex;align-items:center;gap:10px;padding:11px 12px;border-radius:12px;background:rgba(12,10,24,.55);border:1px solid rgba(207,190,255,.12);min-width:0}
.task input{width:18px;height:18px;accent-color:var(--purple);flex:0 0 auto}.task-text{flex:1;overflow-wrap:anywhere}.task.done .task-text{color:#9389a8;text-decoration:line-through}
.delete{padding:6px 9px;color:#ffdce4;background:rgba(251,113,133,.14);border:1px solid rgba(251,113,133,.25);font-size:.78rem;flex:0 0 auto}
.empty{color:var(--muted);text-align:center;padding:22px 8px;border:1px dashed var(--line);border-radius:12px}.save-note{color:var(--muted);font-size:.75rem;margin:13px 0 0}footer{text-align:center;color:#817895;font-size:.75rem;margin-top:22px}
@media(max-width:700px){.wrap{width:min(calc(100% - 22px),540px);padding-top:24px}.grid{grid-template-columns:1fr}.card{padding:18px;border-radius:16px}}
@media(max-width:360px){.wrap{width:calc(100% - 16px)}.form{flex-direction:column}.form button{width:100%}.task{gap:7px;padding:10px 8px}.delete{padding:6px 7px}}
</style></head>
<body><main class="wrap">
<header><div class="eyebrow">Lumio family relocation protocol</div><h1>CURSED <span>COUNTDOWN</span></h1>
<p class="subtitle">A little cursed energy. A lot of moving boxes. Keep the family mission on track before Magrathea.</p><div class="seal">JUJUTSU-INSPIRED MOVE HQ</div></header>
<section class="grid" aria-label="Move dashboard">
<article class="card"><h2>⏳ The move begins in</h2><p class="kicker">Five weeks from today · 8:00 AM</p>
<div class="countdown"><div class="timebox"><span class="number" id="days">--</span><span class="unit">Days</span></div><div class="timebox"><span class="number" id="hours">--</span><span class="unit">Hours</span></div><div class="timebox"><span class="number" id="minutes">--</span><span class="unit">Minutes</span></div><div class="timebox"><span class="number" id="seconds">--</span><span class="unit">Seconds</span></div></div>
<div class="target"><strong>Target:</strong> Friday, 15 January 2027 at 8:00 AM<br><strong>Destination:</strong> Magrathea</div></article>
<article class="card"><h2>📋 Family mission tasks</h2><p class="kicker">Add tasks, mark them complete, and clear the ones you no longer need.</p>
<form class="form" id="task-form"><input id="task-input" type="text" maxlength="120" placeholder="e.g. Pack the kitchen..." aria-label="New task" required><button type="submit">＋ Add task</button></form>
<div class="progress-head"><span>Mission progress</span><strong id="progress-label">0% · 0/0 complete</strong></div>
<div class="progress-track" role="progressbar" aria-label="Task completion" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="progress"><div class="progress-fill" id="progress-fill"></div></div>
<ul class="task-list" id="task-list"></ul><p class="save-note">✓ Tasks save automatically on this device in this browser.</p></article></section>
<footer>Stay sharp. Stay together. See you on Magrathea.</footer></main>
<script>
"use strict";
// Five weeks after 11 December 2026 = 15 January 2027, at 08:00 local time.
const moveDate=new Date(2027,0,15,8,0,0,0),storageKey="lumio-magrathea-family-tasks-v1";
const el={days:document.getElementById("days"),hours:document.getElementById("hours"),minutes:document.getElementById("minutes"),seconds:document.getElementById("seconds")};
function updateCountdown(){const left=Math.max(0,moveDate.getTime()-Date.now()),n=Math.floor(left/1000);el.days.textContent=Math.floor(n/86400);el.hours.textContent=Math.floor(n%86400/3600);el.minutes.textContent=Math.floor(n%3600/60);el.seconds.textContent=n%60}
function loadTasks(){try{const a=JSON.parse(localStorage.getItem(storageKey)||"[]");return Array.isArray(a)?a.filter(t=>t&&typeof t.text==="string").map(t=>({id:String(t.id||Date.now()+Math.random()),text:t.text.slice(0,120),done:!!t.done})):[]}catch(e){return []}}
let tasks=loadTasks();const list=document.getElementById("task-list"),form=document.getElementById("task-form"),input=document.getElementById("task-input"),fill=document.getElementById("progress-fill"),label=document.getElementById("progress-label"),bar=document.getElementById("progress");
function save(){try{localStorage.setItem(storageKey,JSON.stringify(tasks))}catch(e){}}
function updateProgress(){const done=tasks.filter(t=>t.done).length,pct=tasks.length?Math.round(done/tasks.length*100):0;fill.style.width=pct+"%";label.textContent=`${pct}% · ${done}/${tasks.length} complete`;bar.setAttribute("aria-valuenow",String(pct))}
function render(){list.replaceChildren();if(!tasks.length){const li=document.createElement("li");li.className="empty";li.textContent="No tasks yet. Add the first family mission!";list.append(li)}else tasks.forEach(task=>{const li=document.createElement("li");li.className="task"+(task.done?" done":"");
const cb=document.createElement("input");cb.type="checkbox";cb.checked=task.done;cb.setAttribute("aria-label","Mark "+task.text+" complete");cb.addEventListener("change",()=>{task.done=cb.checked;save();render()});
const text=document.createElement("span");text.className="task-text";text.textContent=task.text;
const del=document.createElement("button");del.type="button";del.className="delete";del.textContent="Delete";del.setAttribute("aria-label","Delete "+task.text);del.addEventListener("click",()=>{tasks=tasks.filter(t=>t.id!==task.id);save();render()});li.append(cb,text,del);list.append(li)});updateProgress()}
form.addEventListener("submit",e=>{e.preventDefault();const text=input.value.trim();if(!text)return;tasks.push({id:(Date.now()+Math.random()).toString(36),text,done:false});save();render();input.value="";input.focus()});
updateCountdown();setInterval(updateCountdown,1000);render();
</script></body></html>