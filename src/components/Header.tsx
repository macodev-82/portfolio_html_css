import React, { useEffect, useState } from 'react';
import { AnimatePresence, motion, useScroll, useSpring } from 'motion/react';
import { Menu, Moon, Sun, X } from 'lucide-react';

import { useLanguage } from '../context/LanguageContext';
import { useTheme } from '../context/ThemeContext';
import { EASE } from '../motion';
import { Logo } from './Logo';

export interface HeaderLink {
  id: string;
  label: string;
}

/** Which section is on screen, for the line that slides under the menu. */
function useCurrentSection(ids: string): string {
  const [current, setCurrent] = useState('');
  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => entries.forEach((entry) => entry.isIntersecting && setCurrent(entry.target.id)),
      { rootMargin: '-45% 0px -50% 0px' }
    );
    for (const id of ['hero', ...ids.split(' ')]) {
      const element = document.getElementById(id);
      if (element) observer.observe(element);
    }
    return () => observer.disconnect();
  }, [ids]);
  return current;
}

/** `sections` are on this page; `home` is only given on pages that are not the home page. */
export const Header: React.FC<{ sections: HeaderLink[]; home?: string }> = ({ sections, home }) => {
  const { t, language, setLanguage } = useLanguage();
  const { theme, toggleTheme } = useTheme();
  const [open, setOpen] = useState(false);
  const current = useCurrentSection(sections.map(({ id }) => id).join(' '));
  const progress = useSpring(useScroll().scrollYProgress, { stiffness: 160, damping: 30 });
  const links = [...(home ? [{ id: 'home', label: home, href: '/' }] : []), ...sections.map((section) => ({ ...section, href: `#${section.id}` }))];
  const themeLabel = theme === 'dark' ? t.themeToLight : t.themeToDark;

  return (
    <header className="sticky top-0 z-40 bg-page/90 backdrop-blur-md border-b border-line">
      <div className="max-w-7xl mx-auto h-18 px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-2 sm:gap-4">
        <a href={home ? '/' : '#hero'} className="py-2 text-[clamp(0.9rem,calc(10vw-22px),1.5rem)] leading-none" aria-label="Maahcodev">
          <Logo short />
        </a>

        <nav className="hidden lg:flex items-center gap-1">
          {links.map(({ id, label, href }) => (
            <a key={id} href={href} aria-current={current === id ? 'true' : undefined} className="relative px-3.5 py-3 text-[0.95rem] font-semibold text-soft hover:text-ink transition-colors aria-[current=true]:text-ink">
              {label}
              {current === id && (
                <motion.span layoutId="here" className="absolute inset-x-3.5 bottom-1.5 h-0.5 bg-accent" transition={{ type: 'spring', stiffness: 380, damping: 32 }} />
              )}
            </a>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <div role="group" aria-label={language === 'es' ? 'Idioma' : 'Language'} className="flex rounded-lg border border-line overflow-hidden">
            {(['es', 'en'] as const).map((code) => (
              <button key={code} type="button" lang={code} aria-pressed={language === code} aria-label={code === 'es' ? 'Español' : 'English'} onClick={() => setLanguage(code)}
                className="h-11 w-11 text-sm font-bold uppercase cursor-pointer text-soft hover:text-ink transition-colors aria-pressed:bg-ink aria-pressed:text-page">
                {code}
              </button>
            ))}
          </div>
          <button type="button" onClick={(event) => toggleTheme(event.currentTarget)} aria-label={themeLabel} title={themeLabel}
            className="h-11 w-11 grid place-items-center rounded-lg border border-line cursor-pointer text-soft hover:text-ink transition-colors">
            <AnimatePresence mode="wait" initial={false}>
              <motion.span key={theme} initial={{ rotate: -70, opacity: 0 }} animate={{ rotate: 0, opacity: 1 }} exit={{ rotate: 70, opacity: 0 }} transition={{ duration: 0.2 }}>
                {theme === 'dark' ? <Sun className="w-5 h-5" aria-hidden="true" /> : <Moon className="w-5 h-5" aria-hidden="true" />}
              </motion.span>
            </AnimatePresence>
          </button>
          <button type="button" onClick={() => setOpen(!open)} aria-expanded={open} aria-controls="phone-menu" aria-label={open ? t.menuClose : t.menuOpen}
            className="lg:hidden h-11 w-11 grid place-items-center rounded-lg border border-line cursor-pointer">
            {open ? <X className="w-5 h-5" aria-hidden="true" /> : <Menu className="w-5 h-5" aria-hidden="true" />}
          </button>
        </div>
      </div>
      <motion.div aria-hidden="true" className="absolute left-0 right-0 -bottom-px h-0.5 origin-left bg-[#ff9e1b]" style={{ scaleX: progress }} />

      <AnimatePresence>
        {open && (
          <motion.nav id="phone-menu" initial={{ height: 0 }} animate={{ height: 'auto' }} exit={{ height: 0 }} transition={{ duration: 0.35, ease: EASE }} className="lg:hidden overflow-hidden border-t border-line">
            <div className="px-4 py-3">
              {links.map(({ id, label, href }, index) => (
                <motion.a key={id} href={href} onClick={() => setOpen(false)} initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.06 * index, ease: EASE }} className="block py-3.5 text-lg font-bold border-b border-line last:border-0">
                  {label}
                </motion.a>
              ))}
            </div>
          </motion.nav>
        )}
      </AnimatePresence>
    </header>
  );
};
