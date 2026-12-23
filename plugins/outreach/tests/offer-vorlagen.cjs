// Lokaler Browsertest mit bereits installiertem Playwright und Chromium.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');
const basis = path.resolve(__dirname, '../skills/outreach-offer');
const file = pathToFileURL(path.join(basis, 'assets/vorlagen.html')).href;
const beispiele = [...fs.readFileSync(path.join(basis, 'references/vorlagen.md'), 'utf8').matchAll(/```json\n([^`]+)```/g)].map(m=>JSON.parse(m[1]));

async function pruefen(browser) {
    const kontext = await browser.newContext({offline:true,acceptDownloads:true});
    const tab = await kontext.newPage();
    const fehler = [];
    tab.setDefaultTimeout(4000);
    kontext.on('request', r=>{if (/^https?:/.test(r.url())) fehler.push(r.url())});
    tab.on('pageerror', e=>fehler.push(e.message));
    await tab.goto(file);
    const feld = id=>tab.locator('#'+id);
    const vorschau = tab.frameLocator('iframe');
    const werk = vorschau.locator('main');
    const laden = key=>feld('auswahl').selectOption(key);
    async function speichern(){
        const download = tab.waitForEvent('download');
        await feld('export').click();
        const datei = await download;
        const html = fs.readFileSync(await datei.path(),'utf8');
        assert.doesNotMatch(html,/<script|<form|<iframe|<img|<textarea|https?:\/\//i);
        assert.match(html,/noindex,nofollow/);
        return html;
    }
    await werk.getByText('Was braucht dein Dach?').waitFor();
    await werk.getByText('Schaden melden').click();
    await werk.getByText('Am Dachfenster').click();
    assert.equal(await werk.locator('input:checked').count(),1);
    await werk.getByText('Dach neu eindecken').click();
    assert.equal(await werk.locator('details[open]').count(),1);
    assert.match(await speichern(),/Fiktives Beispiel/);
    await laden('waerme');
    await werk.getByText('Heizung austauschen').waitFor();
    assert.doesNotMatch(await werk.innerText(),/Dachfenster/);
    await laden('tasche');
    await werk.getByText('15 Sekunden · Drehplan').waitFor();
    assert.equal(await werk.locator('article').count(),3);
    assert.equal(await werk.locator('section p').count(),4);
    for(const breite of [1400,960,390,320]){
        await tab.setViewportSize({width:breite,height:860});
        assert.ok(await tab.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`Seitenbreite ${breite}`);
        assert.ok(await werk.evaluate(x=>x.ownerDocument.documentElement.scrollWidth<=x.ownerDocument.defaultView.innerWidth),`Vorschau ${breite}`);
    }
    assert.deepEqual(beispiele.map(x=>x.typ),['web','ads']);
    for(const beispiel of beispiele){
        await laden(beispiel.typ);
        assert.ok(await feld('export').isDisabled());
        await feld('einlesen').locator('summary').click();
        const einsetzen = async daten=>{
            await feld('paket').fill(JSON.stringify(daten));
            await feld('nutzen').click();
        };
        await einsetzen({...beispiel,extrafeld:'Nicht übernehmen'});
        assert.equal(await feld('name').inputValue(),'');
        await einsetzen({...beispiel,name:''});
        assert.equal(await feld('name').inputValue(),'');
        const angriffsprobe = 'Probe <img src=x> & Sonderzeichen';
        await einsetzen({...beispiel,name:angriffsprobe,quelle:'Nur intern 98765'});
        assert.equal(await feld('name').inputValue(),angriffsprobe,await feld('meldung').textContent());
        assert.ok(await feld('export').isDisabled());
        await feld('geprueft').check();
        await feld('name').fill('Firma Alt');
        assert.ok(await feld('export').isDisabled());
        await feld('name').fill(angriffsprobe);
        const variante=beispiel.typ==='web'?'weg':'kopf';
        await feld(variante+'1').fill(beispiel[variante+'0']);
        await feld('geprueft').check();
        assert.ok(await feld('export').isDisabled());
        await feld(variante+'1').fill(beispiel[variante+'1']);
        await feld('geprueft').check();
        const html = await speichern();
        assert.match(html,/Probe &lt;img src=x&gt; &amp; Sonderzeichen/);
        assert.doesNotMatch(html,/98765|Musterbetrieb|Firma Alt|Heiztechnik/);
        if(beispiel.typ==='web')assert.doesNotMatch(html,/Einkaufstasche/);
        else assert.doesNotMatch(html,/Dachfenster/);
        await feld('neu').click();
        await feld('bleiben').click();
        assert.equal(await feld('name').inputValue(),angriffsprobe);
        await feld('neu').click();
        await feld('wechseln').click();
        assert.equal(await tab.locator('#felder input,#felder textarea,#paket').evaluateAll(xs=>xs.every(x=>x.value==='')),true);
        assert.ok(await feld('export').isDisabled());
        assert.doesNotMatch(await tab.locator('iframe').getAttribute('srcdoc'),/98765|Sonderzeichen/);
    }
    assert.deepEqual(fehler,[]);
    await kontext.close();
    console.log('OK: Muster, Auswahlwege, vier Breiten, Import, Export, Quellenprüfung und Firmenwechsel ohne Netz.');
}
(async()=>{const browser=await chromium.launch();try{await pruefen(browser)}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
