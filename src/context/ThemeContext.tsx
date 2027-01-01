import React, { createContext, useContext, useEffect, useState } from 'react';
import { flushSync } from 'react-dom';

import { readChoice, saveChoice } from './LanguageContext';

type Theme = 'light' | 'dark';

const ThemeContext = createContext<{ theme: Theme; toggleTheme: (from: HTMLElement) => void }>({
  theme: 'light',
  toggleTheme: () => {},
});

export const ThemeProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [theme, setTheme] = useState<Theme>(() => {
    const saved = readChoice('maahcodev_theme');
    if (saved === 'light' || saved === 'dark') return saved;
    return matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  });

  useEffect(() => {
    document.documentElement.classList.toggle('dark', theme === 'dark');
    saveChoice('maahcodev_theme', theme);
  }, [theme]);

  /** The new colors open like a circle from the button that was pressed. */
  const toggleTheme = (from: HTMLElement) => {
    const next: Theme = theme === 'dark' ? 'light' : 'dark';
    const apply = () => {
      document.documentElement.classList.toggle('dark', next === 'dark');
      flushSync(() => setTheme(next));
    };
    const doc = document as Document & { startViewTransition?: (update: () => void) => unknown };
    if (!doc.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) {
      apply();
      return;
    }
    const { left, top, width, height } = from.getBoundingClientRect();
    document.documentElement.style.setProperty('--open-x', `${left + width / 2}px`);
    document.documentElement.style.setProperty('--open-y', `${top + height / 2}px`);
    doc.startViewTransition(apply);
  };

  return <ThemeContext.Provider value={{ theme, toggleTheme }}>{children}</ThemeContext.Provider>;
};

export const useTheme = () => useContext(ThemeContext);
