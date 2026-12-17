// Hook di Kamelia per il motore promo-video (skill /promo-video, repo /lab/video-skill).
// Le persone della demo (.istanze/demo) entrano dal modulo /accesso; l'azione `dialog` risponde all'agente.

// Accesso semplice della demo: la password è il nome (o board.passwords[persona]). La guida di benvenuto (E15)
// non si apre da sola.
export async function signIn(context, board, person) {
  await context.addInitScript(() => {
    try { localStorage.setItem('kamelia.guida.no-proporre', '1'); } catch (e) { /* no storage */ }
  });
  const page = await context.newPage();
  await page.goto(`${board.site}/accesso`);
  await page.fill('input[name=persona]', person);
  await page.fill('input[name=password]', board.passwords?.[person] ?? person);
  await Promise.all([page.waitForURL(/\/app\//, { timeout: 30000 }), page.locator('input[name=password]').press('Enter')]);
  await page.close();
}

export const actions = {
  // {dialog: ["risposta" | {when, text}, ...], until: "testo", approve?, max?, after?, read?, cps?, timeout?}
  // Una conversazione con l'agente: a ogni domanda (il riquadro «La tua risposta») va la prima {when, text} il cui
  // `when` sta nella domanda, altrimenti la risposta semplice successiva, finché compare `until` o sono partite `max`
  // risposte (poi `after` ms ancora). Con `approve` la «Specifica da approvare» riceve il suo «Approva».
  // Segni: question<n>, answer<n>, typed<n>, sent<n>, spec<k>, approve<k>, approved<k>, e alla fine `name` (done).
  async dialog(page, a, api) {
    const deadline = Date.now() + (a.timeout ?? 900000);
    let n = 0, k = 0, specs = 0, last = 0;
    const plain = a.dialog.filter((x) => typeof x === 'string');
    const guided = a.dialog.filter((x) => typeof x === 'object');
    while (Date.now() < deadline) {
      if (a.until && await page.getByText(a.until, { exact: false }).count()) break;
      if (a.max && n >= a.max) { await api.wait(a.after ?? 5000); break; }
      const ask = page.getByPlaceholder('La tua risposta', { exact: false }).first();
      if (await ask.isVisible().catch(() => false)) {
        await api.wait(a.read ?? 2500);                       // la domanda si legge prima
        const question = (await ask.locator('xpath=ancestor::section[1]').textContent().catch(() => '')) || '';
        const hit = guided.find((g) => question.toLowerCase().includes(g.when.toLowerCase()));
        const text = hit ? hit.text : plain[Math.min(k++, plain.length - 1)];
        api.note({ kind: 'mark', name: `question${n}`, box: await api.box(ask.locator('xpath=ancestor::*[3]')) });
        api.note({ kind: 'click', box: await api.box(ask), name: `answer${n}` });
        await api.wait(600);
        await ask.click();
        api.note({ kind: 'type', text, name: `typed${n}` });
        await page.keyboard.type(text, { delay: 1000 / (a.cps ?? 20) });
        await api.wait(400);
        const send = page.getByRole('button', { name: 'Rispondi' }).first();
        api.note({ kind: 'press', box: await api.box(send), name: `sent${n}` });
        await send.click();
        api.log(`answer ${n} at ${api.now().toFixed(0)} s`);
        n++;
        await api.wait(3000);
      }
      const approve = a.approve ? page.getByRole('button', { name: 'Approva', exact: true }).first() : null;
      if (approve && await approve.isVisible().catch(() => false)) {
        await api.wait(a.read ?? 2500);
        const spec = page.getByText('Specifica da approvare', { exact: true }).last();
        await spec.scrollIntoViewIfNeeded().catch(() => {});
        api.note({ kind: 'mark', name: `spec${specs}`, box: await api.box(spec.locator('xpath=ancestor::section[1]')) });
        await api.wait(a.read ?? 2500);
        const b = await api.box(approve);
        api.note({ kind: 'click', box: b, name: `approve${specs}` });
        if (b) await page.mouse.move(b[0] + b[2] / 2, b[1] + b[3] / 2, { steps: 12 });
        await api.wait(650);
        api.note({ kind: 'press', box: b, name: `approved${specs}` });
        await approve.click();
        api.log(`specification ${specs} approved at ${api.now().toFixed(0)} s`);
        specs++;
        await api.wait(3000);
      }
      if (api.now() - last > 30) { last = api.now(); api.log(`… ${api.now().toFixed(0)} s`); }
      await api.wait(1000);
    }
    if (a.until && !(a.max && n >= a.max) && !(await page.getByText(a.until, { exact: false }).count())) throw new Error(`no "${a.until}" in time`);
    api.note({ kind: 'mark', name: a.name || 'done' });
  },
};
