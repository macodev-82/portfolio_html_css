import React, { useEffect } from 'react';

import { useLanguage } from '../context/LanguageContext';
import { MovementProvider, usePointerEffects } from '../motion';
import { Footer } from './Contact';
import { Header, type HeaderLink } from './Header';

/** The same background, menu and footer on every page. */
export const Layout: React.FC<{ sections: HeaderLink[]; home?: string; children: React.ReactNode; outside?: React.ReactNode }> = ({ sections, home, children, outside }) => {
  const { t } = useLanguage();
  usePointerEffects();

  // A link like /websites/#contact arrives before the section exists, so the browser cannot go there by itself.
  useEffect(() => {
    const target = location.hash && document.getElementById(location.hash.slice(1));
    if (!target) return;
    const go = () => target.scrollIntoView({ behavior: 'instant' });
    go();
    void document.fonts.ready.then(() => requestAnimationFrame(go));
  }, []);

  return (
    <MovementProvider>
      <div className="site">
        <div className="backdrop" aria-hidden="true" />
        <div className="pointer-glow" aria-hidden="true" />
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:z-50 focus:top-3 focus:left-3 focus:px-5 focus:py-3 focus:rounded-lg focus:bg-ink focus:text-page focus:font-bold">{t.skip}</a>
        <Header sections={sections} home={home} />
        <main id="main" tabIndex={-1} className="focus:outline-none">{children}</main>
        <Footer />
      </div>
      {outside}
    </MovementProvider>
  );
};
