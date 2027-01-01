import React, { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { MotionConfig } from 'motion/react';

import './index.css';
import { LanguageProvider } from './context/LanguageContext';
import { ThemeProvider } from './context/ThemeContext';

/** What every page of the site shares: movement settings, colors and language. */
export function mount(page: React.ReactNode): void {
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <MotionConfig reducedMotion="user">
        <ThemeProvider>
          <LanguageProvider>{page}</LanguageProvider>
        </ThemeProvider>
      </MotionConfig>
    </StrictMode>,
  );
}
