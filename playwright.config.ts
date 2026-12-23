import { defineConfig } from '@playwright/test';
const base = '/tang-duoi/', port = 4329, home = `http://localhost:${port}${base}`;
// Chạy trên bản build thật, cùng dạng đường dẫn như GitHub Pages.
export default defineConfig({
  testDir: 'tests/e2e', timeout: 60_000, workers: process.env.CI ? 4 : 2, fullyParallel: true, reporter: 'line', retries: process.env.CI ? 1 : 0,
  use: {
    baseURL: home, locale: 'vi-VN',
    // Đặt PW_CHROMIUM nếu muốn dùng trình duyệt có sẵn trong máy
    launchOptions: process.env.PW_CHROMIUM ? { executablePath: process.env.PW_CHROMIUM } : {},
  },
  // Cổng riêng và luôn build lại, để không bao giờ test nhầm bản cũ. --ignore-lock giữ server chạy ở tiền cảnh.
  webServer: { command: `npm run build && npx astro preview --ignore-lock --port ${port}`, url: home, env: { BASE_PATH: base }, timeout: 400_000, reuseExistingServer: false },
});
