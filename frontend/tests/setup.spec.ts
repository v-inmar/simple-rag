import { test, expect } from '@playwright/test';

const origin = process.env.RAG_TEST_ORIGIN || 'http://127.0.0.1:8000';

test('local library loads without external assets', async ({ page }) => {
  const origins = new Set<string>();
  page.on('request', req => origins.add(new URL(req.url()).origin));
  await page.goto(origin);
  await expect(page).toHaveTitle("Simple RAG · Local library");
  await expect(page.locator("header .logo")).toHaveText("Simple RAG");
  await expect(page.getByRole('heading', {name:'Document library'})).toBeVisible();
  await expect(page.getByText('Local library',{exact:true})).toBeVisible();
  await expect(page.getByText(/OpenAI receives/)).toBeVisible();
  expect([...origins]).toEqual([origin]);
});

test('index, cite, ask independently and remove', async ({page}) => {
  test.skip(origin !== 'http://127.0.0.1:18000', 'Only use the isolated provider and test DB');
  await page.goto(origin);
  const input = page.locator('input[type=file]');
  await input.setInputFiles({name:'invalid.csv',mimeType:'text/csv',buffer:Buffer.from('x')});
  await expect(page.getByText(/Choose a PDF/)).toBeVisible();
  await expect(page.getByRole("button",{name:/Drop files/})).toBeEnabled();
  const file = 'fixture-' + Date.now() + '.md';
  const content = 'April <em>launch</em>';
  await input.setInputFiles({name:file,mimeType:'text/markdown',buffer:Buffer.from(content)});
  await expect(page.getByText(file,{exact:true})).toBeVisible();
  await page.reload();
  await expect(page.getByText(file,{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'Ask',exact:true}).click();
  await page.getByLabel('Question').fill('What begins?');
  await page.getByRole('button',{name:'Ask question'}).click();
  await page.locator('summary').click();
  await expect(page.locator('.excerpt')).toHaveText(content);
  await page.getByLabel('Question').fill('unrelated');
  await page.getByRole('button',{name:'Ask question'}).click();
  await expect(page.locator('.answer')).toContainText('enough evidence');
  await page.getByRole('button',{name:'Documents'}).click();
  const remove = page.getByRole('button',{name:'Delete '+file});
  page.once('dialog',d=>d.dismiss());
  await remove.click();
  await expect(remove).toBeVisible();
  page.once('dialog',d=>d.accept());
  await remove.click();
  await expect(remove).toHaveCount(0);
});

test('keyboard picker and drag and drop at phone width', async ({page}) => {
  test.skip(origin !== 'http://127.0.0.1:18000', 'Test stack only');
  await page.setViewportSize({width:375,height:760});
  await page.goto(origin);
  const target = page.getByRole('button',{name:/Drop files/});
  await target.focus();
  const chooser = page.waitForEvent('filechooser');
  await page.keyboard.press('Enter');
  await (await chooser).setFiles([]);
  const transfer = await page.evaluateHandle(() => {
    const data = new DataTransfer();
    data.items.add(new File(['Synthetic only'], 'dropped.txt',{type:'text/plain'}));
    return data;
  });
  await target.dispatchEvent('drop',{dataTransfer:transfer});
  await expect(page.getByText('dropped.txt',{exact:true})).toBeVisible();
  expect(await page.evaluate(()=>document.body.scrollWidth <= innerWidth)).toBeTruthy();
  page.once('dialog', d=>d.accept());
  await page.getByRole('button',{name:'Delete dropped.txt'}).click();
  await expect(page.getByText('dropped.txt',{exact:true})).toHaveCount(0);
});
