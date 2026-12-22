import { defineConfig } from 'astro/config';
import react from '@astrojs/react';

// GitHub Pages đặt trang ở https://<tên>.github.io/<repo>/, workflow truyền hai giá trị này vào.
export default defineConfig({
  site: process.env.SITE ?? 'http://localhost:4321',
  base: process.env.BASE_PATH ?? '/',
  trailingSlash: 'always',
  integrations: [react()],
  devToolbar: { enabled: false },
  markdown: { shikiConfig: { themes: { light: 'github-light-high-contrast', dark: 'github-dark-high-contrast' } } },
});
