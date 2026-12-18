import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

const pageUrl = (name: string) =>
  pathToFileURL(path.resolve(__dirname, '..', name)).href;

const DEMO = process.env.DEMO ?? 'demo-v1.html';

// Хуучин ID locator
test(`ID locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// AI-ийн санал болгосон text-based locator
test(`AI locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('button').filter({ hasText: 'Нэвтрэх' }).click();
});

// Семантик locator
test(`Role locator — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
