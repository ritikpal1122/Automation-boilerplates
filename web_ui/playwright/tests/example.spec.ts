import { test, expect } from '@playwright/test';

test('homepage has Example in title and h1 exists', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/Example/i);
  const h1 = page.locator('h1');
  await expect(h1).toBeVisible();
});
