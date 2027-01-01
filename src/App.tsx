import { useState } from 'react';

import { Contact } from './components/Contact';
import { Cv } from './components/Cv';
import { Hero, Trades } from './components/Hero';
import { Layout } from './components/Layout';
import { About, Pages, Process, Project, Services } from './components/Sections';
import { useLanguage } from './context/LanguageContext';

const SECTIONS = ['project', 'pages', 'services', 'process', 'about', 'contact'] as const;

export default function App() {
  const { t } = useLanguage();
  const [cvOpen, setCvOpen] = useState(false);
  const openCv = () => setCvOpen(true);

  return (
    <Layout sections={SECTIONS.map((id) => ({ id, label: t.nav[id] }))} outside={<Cv open={cvOpen} onClose={() => setCvOpen(false)} />}>
      <Hero onOpenCv={openCv} />
      <Trades />
      <Project />
      <Pages />
      <Services />
      <Process />
      <About onOpenCv={openCv} />
      <Contact />
    </Layout>
  );
}
