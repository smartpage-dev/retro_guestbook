"""Synthetic native staff bridge / persistent storage / event gate checks in actual Chromium.
This does not test Android's PIN dialog, crypto provider, disk or OS permissions.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'dist/RetroBooth_Prototype.html').read_text();checks=[];errors=[]
def check(label,value):
 assert value,label
 checks.append(label);print('PASS',label,flush=True)
fixture='''
window.__allow=false;window.__staff=[];window.__aux={};
window.RetroStaffNative={onmessage:null,postMessage(raw){const m=JSON.parse(raw);__staff.push(m.op);setTimeout(()=>this.onmessage?.({data:JSON.stringify(m.op==='storage'?{id:m.id,freeBytes:2000000000}:m.op==='unlock'&&!__allow?{id:m.id,error:'denied'}:{id:m.id})}),0);}};
BrowserStore.prototype.open=async function(){this.available=true;return true};
BrowserStore.prototype.getSettings=async()=>({value:{eventId:'e'.repeat(32),eventConfirmed:true,production:true,title:'TEST EVENT',showEnabled:true}});
BrowserStore.prototype.setSettings=async v=>{window.__saved=structuredClone(v);};
BrowserStore.prototype.getAux=async k=>__aux[k];BrowserStore.prototype.setAux=async(k,v)=>{__aux[k]=v;};
BrowserStore.prototype.getSequence=async()=>({next:3});
window.__clips=[{id:'a'.repeat(32),eventId:'e'.repeat(32),seq:1,title:'TEST EVENT',kind:'demo',lifecycle:'active',durationMs:10000,createdAt:'2026-12-02T00:00:00Z',thumbnail:'',settings:{},guestPermission:'private',moderation:'pending',sizeBytes:0},{id:'b'.repeat(32),eventId:'f'.repeat(32),seq:2,title:'TEST EVENT',kind:'demo',lifecycle:'active',durationMs:10000,createdAt:'2026-12-02T00:00:00Z',thumbnail:'',settings:{},guestPermission:'private',moderation:'pending',sizeBytes:0}];
BrowserStore.prototype.list=async()=>__clips;BrowserStore.prototype.getClip=async id=>__clips.find(c=>c.id===id);
'''
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1280,'height':720});page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html.replace('(async function () {',fixture+'\n(async function () {',1));page.wait_for_function('window.RetroApp?.status.ready')
 check('Production startup blocks demo capture',page.locator('#touchBtn').is_disabled());check('Production readiness explanation visible','STAFF SETUP REQUIRED' in page.locator('[data-i18n=idle]').inner_text());page.evaluate('RetroApp.go("admin")');page.wait_for_timeout(150);check('Denied staff authorization leaves booth locked',page.locator('#view-booth').is_visible() and not page.locator('#view-admin').is_visible());page.evaluate('__allow=true;RetroApp.go("admin")');page.wait_for_function('!document.querySelector("#view-admin").hidden');check('Authorized staff opens Control Room',page.locator('#opsCard').is_visible());page.evaluate('RetroApp.go("library")');check('Active-event library excludes same-name other event',page.locator('#libraryGrid .clip-card').count()==1 and page.locator('#demoCount').inner_text()=='1');page.locator('#opsLibraryFilter').select_option('all');check('All-event staff review explicitly shows both',page.locator('#demoCount').inner_text()=='2');page.evaluate('RetroApp.go("booth");__allow=false;RetroApp.go("library")');page.wait_for_timeout(150);check('Leaving staff screen relocks Library',page.locator('#view-booth').is_visible() and not page.locator('#view-library').is_visible());check('No uncaught browser errors',not errors);browser.close()
print('TOTAL',len(checks),'PASSED')
