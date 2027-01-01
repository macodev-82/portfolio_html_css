import React, { createContext, useContext, useEffect, useState } from 'react';

import { CONTENT, type Content, type Language } from '../content';

const LanguageContext = createContext<{ language: Language; setLanguage: (language: Language) => void; t: Content }>({
  language: 'es',
  setLanguage: () => {},
  t: CONTENT.es,
});

/** Storage can be blocked (private windows); the page must work without it. */
export function readChoice(key: string): string | null {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
}

export function saveChoice(key: string, value: string): void {
  try {
    localStorage.setItem(key, value);
  } catch {
    // Nothing to do: the choice simply lasts for this visit.
  }
}

export const LanguageProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [language, setLanguage] = useState<Language>(() => {
    const saved = readChoice('maahcodev_lang');
    if (saved === 'es' || saved === 'en') return saved;
    return navigator.language.toLowerCase().startsWith('es') ? 'es' : 'en';
  });

  useEffect(() => {
    saveChoice('maahcodev_lang', language);
    document.documentElement.lang = language;
  }, [language]);

  return <LanguageContext.Provider value={{ language, setLanguage, t: CONTENT[language] }}>{children}</LanguageContext.Provider>;
};

export const useLanguage = () => useContext(LanguageContext);
