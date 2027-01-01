import React, { useState } from 'react';

import { Contact, Footer } from './components/Contact';
import { Cv } from './components/Cv';
import { Header } from './components/Header';
import { Hero, Trades } from './components/Hero';
import { About, Process, Project, Services } from './components/Sections';
import { useLanguage } from './context/LanguageContext';
import { MovementProvider, usePointerEffects } from './motion';

export default function App() {
  const { t } = useLanguage();
  const [cvOpen, setCvOpen] = useState(false);
  usePointerEffects();

  return (
    <MovementProvider>
      <div className="site">
        <div className="backdrop" aria-hidden="true" />
        <div className="pointer-glow" aria-hidden="true" />
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:z-50 focus:top-3 focus:left-3 focus:px-5 focus:py-3 focus:rounded-lg focus:bg-ink focus:text-page focus:font-bold">{t.skip}</a>
        <Header />
        <main id="main" tabIndex={-1} className="focus:outline-none">
          <Hero onOpenCv={() => setCvOpen(true)} />
          <Trades />
          <Project />
          <Services />
          <Process />
          <About onOpenCv={() => setCvOpen(true)} />
          <Contact />
        </main>
        <Footer />
      </div>
      <Cv open={cvOpen} onClose={() => setCvOpen(false)} />
    </MovementProvider>
  );
}
