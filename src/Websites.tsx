import React from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Armchair, ArrowRight, ArrowUpRight, Check, Images, Languages, MessageCircle, Phone, Scissors, Type } from 'lucide-react';

import { Contact } from './components/Contact';
import { Ending, PauseButton, rise, Trades } from './components/Hero';
import { Layout } from './components/Layout';
import { Title } from './components/Sections';
import { EXAMPLES, type Language } from './content';
import { useLanguage } from './context/LanguageContext';
import { EASE, Reveal, useLoop, useMovement } from './motion';

/** An invented barbershop, in both languages because the last step translates it. */
const SHOP: Record<Language, { title: string; body: string; call: string }> = {
  es: { title: 'Tu corte, a tu hora', body: 'Barbería en Hialeah, de martes a domingo.', call: 'Llamar' },
  en: { title: 'Your haircut, on time', body: 'Barbershop in Hialeah, Tuesday to Sunday.', call: 'Call' },
};
const STEP_ICONS = [Type, Images, Phone, Languages];

/** A page that builds itself in front of the visitor: words, photos, buttons, second language. */
const Builder: React.FC = () => {
  const { t, language } = useLanguage();
  const { moving } = useMovement();
  const loop = useLoop(STEP_ICONS.length, 2800);
  const step = moving ? loop : STEP_ICONS.length - 1;
  const Icon = STEP_ICONS[step];
  const shown: Language = step === 3 ? (language === 'es' ? 'en' : 'es') : language;
  const shop = SHOP[shown];
  const appear = (from: number) => ({
    animate: step >= from ? { opacity: 1, y: 0, scale: 1 } : { opacity: 0, y: 26, scale: 0.94 },
    initial: false as const,
    transition: { duration: 0.6, ease: EASE },
  });

  return (
    <motion.figure className="min-w-0" initial={{ opacity: 0, x: 70, rotate: 2 }} animate={{ opacity: 1, x: 0, rotate: 0 }} transition={{ duration: 1.1, delay: 0.25, ease: EASE }}>
      <div aria-hidden="true" className="tilt relative pb-14">
        <div className="rounded-2xl border border-line bg-panel shadow-2xl shadow-black/25 overflow-hidden">
          <div className="flex items-center justify-between gap-4 px-5 sm:px-7 h-16 border-b border-line">
            <span className="font-extrabold sm:text-lg">Barbería Brisa</span>
            <span className="relative flex rounded-lg border border-line text-xs font-bold uppercase">
              {(['es', 'en'] as const).map((code) => (
                <span key={code} className={`relative h-8 w-9 grid place-items-center transition-colors ${shown === code ? 'text-page' : 'text-soft'}`}>
                  {shown === code && <motion.span layoutId="shop-language" className="absolute inset-0 rounded-md bg-ink" transition={{ duration: 0.5, ease: EASE }} />}
                  <span className="relative">{code}</span>
                </span>
              ))}
            </span>
          </div>
          <div className="p-5 sm:p-7">
            <motion.div {...appear(0)}>
              <AnimatePresence mode="wait" initial={false}>
                <motion.div key={shown} initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -14 }} transition={{ duration: 0.25 }}>
                  <p className="text-3xl sm:text-4xl font-extrabold tracking-tight leading-tight">{shop.title}</p>
                  <p className="mt-2 text-soft">{shop.body}</p>
                </motion.div>
              </AnimatePresence>
            </motion.div>
            <motion.div {...appear(1)} className="mt-6 grid grid-cols-[1.4fr_1fr_1fr] gap-3 h-32 sm:h-44">
              <span className="rounded-xl bg-[#24589c] grid place-items-center overflow-hidden">
                <span className="grid justify-items-center">
                  <span className="w-10 h-3 rounded-t-full bg-[#dfe7f1]" />
                  <span className="pole w-8 h-16 sm:h-24" />
                  <span className="w-10 h-3 rounded-b-full bg-[#dfe7f1]" />
                </span>
              </span>
              <span className="rounded-xl bg-[#ff9e1b] text-[#16120a] grid place-items-center"><Scissors className="snip w-10 h-10 sm:w-12 sm:h-12" strokeWidth={1.6} /></span>
              <span className="rounded-xl bg-[#0b7a52] text-white grid place-items-center"><Armchair className="w-10 h-10 sm:w-12 sm:h-12" strokeWidth={1.6} /></span>
            </motion.div>
            <motion.div {...appear(2)} className="mt-6 grid grid-cols-2 gap-3 font-bold">
              <span className="h-12 rounded-xl bg-ink text-page flex items-center justify-center gap-2"><Phone className="w-5 h-5" />{shop.call}</span>
              <span className="h-12 rounded-xl bg-[#0b7a52] text-white flex items-center justify-center gap-2"><MessageCircle className="w-5 h-5" />WhatsApp</span>
            </motion.div>
          </div>
        </div>
        <div className="absolute left-3 sm:-left-5 bottom-0 w-[min(21rem,88%)] h-18">
          <AnimatePresence mode="popLayout">
            <motion.div key={step} initial={{ opacity: 0, y: 30, scale: 0.9 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -24, scale: 0.94 }} transition={{ duration: 0.5, ease: EASE }} className="flex items-center gap-3 p-3 rounded-xl bg-panel border border-line shadow-xl shadow-black/25">
              <span className="h-11 w-11 shrink-0 grid place-items-center rounded-lg bg-[#ff9e1b] text-[#16120a]"><Icon className="w-5 h-5" /></span>
              <strong className="text-sm leading-snug">{t.websites.builder.steps[step]}</strong>
            </motion.div>
          </AnimatePresence>
        </div>
      </div>
      <figcaption className="mt-4 flex items-center justify-between gap-4 text-sm text-soft">{t.websites.builder.caption}<PauseButton /></figcaption>
    </motion.figure>
  );
};

const Intro: React.FC = () => {
  const { t, language } = useLanguage();
  return (
    <section id="hero" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 sm:pt-14 pb-16 lg:pb-20 grid lg:grid-cols-[1.05fr_1fr] gap-12 lg:gap-16 items-center">
      <div className="min-w-0">
        <h1 key={language} className="text-[2.6rem] sm:text-6xl xl:text-[4.1rem] leading-[1.06] font-extrabold tracking-tight">
          <motion.span {...rise(0.05)} className="block font-serif italic font-normal text-accent">{t.websites.lead}</motion.span>
          <motion.span {...rise(0.18)} className="block">{t.websites.title} <Ending endings={t.websites.endings} /></motion.span>
        </h1>
        <motion.p {...rise(0.32)} className="mt-6 text-lg leading-relaxed text-soft max-w-xl">{t.websites.intro}</motion.p>
        <motion.div {...rise(0.44)} className="mt-8 flex flex-wrap gap-3">
          <a href="#contact" className="button button-main w-full sm:w-auto">{t.websites.want}<ArrowRight className="w-5 h-5" aria-hidden="true" /></a>
          <a href="#examples" className="button button-plain w-full sm:w-auto">{t.websites.see}</a>
        </motion.div>
      </div>
      <Builder />
    </section>
  );
};

/** Real pages that open, each one scrolling inside a computer and a phone. */
const Examples: React.FC = () => {
  const { t, language } = useLanguage();
  return (
    <section id="examples" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
      <Title>{t.websites.examplesTitle}</Title>
      <Reveal className="mt-5 text-lg text-soft max-w-2xl">{t.websites.examplesIntro}</Reveal>

      <div className="mt-12 space-y-20">
        {EXAMPLES.map((example, index) => (
          <article key={example.name} className="grid lg:grid-cols-[1.5fr_1fr] gap-10 lg:gap-14 items-center">
            <Reveal from={index % 2 ? 'right' : 'left'} className={`min-w-0 ${index % 2 ? 'lg:order-2' : ''}`}>
              <a href={example.url} tabIndex={-1} aria-hidden="true" className="tilt relative block pr-[12%] pb-10">
                <span className="block rounded-2xl border border-line bg-band p-2 sm:p-3 shadow-2xl shadow-black/25">
                  <span className="page-window block rounded-lg aspect-[16/11]">
                    <img src={`${example.pictures}/page-desktop-${language}.webp`} alt="" width={1280} height={2967} loading="lazy" className="page-scroll" />
                  </span>
                </span>
                <span className="absolute right-0 bottom-0 w-[27%] rounded-[1.3rem] border-4 border-[#101d33] bg-[#101d33] shadow-2xl shadow-black/40">
                  <span className="page-window block rounded-[1rem] aspect-[9/18]">
                    <img src={`${example.pictures}/page-phone-${language}.webp`} alt="" width={585} height={4088} loading="lazy" className="page-scroll" />
                  </span>
                </span>
              </a>
            </Reveal>
            <Reveal from={index % 2 ? 'left' : 'right'}>
              <h3 className="text-3xl sm:text-4xl font-extrabold tracking-tight">{example.name}</h3>
              <p className="mt-2 font-bold text-accent">{example.kind[language]}</p>
              <p className="mt-4 text-lg text-soft leading-relaxed">{example.body[language]}</p>
              <ul className="mt-5 space-y-2.5">
                {example.points[language].map((point) => (
                  <li key={point} className="flex items-center gap-3 font-semibold"><Check className="w-5 h-5 shrink-0 text-accent" aria-hidden="true" />{point}</li>
                ))}
              </ul>
              <a href={example.url} className="button button-main mt-8 w-full sm:w-auto">{t.websites.open}<span className="sr-only">: {example.name}</span><ArrowUpRight className="w-5 h-5" aria-hidden="true" /></a>
            </Reveal>
          </article>
        ))}
      </div>

      <Reveal className="mt-20">
        <div className="spot rounded-2xl border border-line bg-panel p-7 sm:p-10 flex flex-wrap items-center justify-between gap-6">
          <div className="max-w-xl">
            <h3 className="text-2xl sm:text-3xl font-extrabold tracking-tight">{t.websites.nextTitle}</h3>
            <p className="mt-2 text-lg text-soft">{t.websites.nextBody}</p>
          </div>
          <a href="#contact" className="button button-plain w-full sm:w-auto">{t.websites.want}<ArrowRight className="w-5 h-5" aria-hidden="true" /></a>
        </div>
      </Reveal>
    </section>
  );
};

const Includes: React.FC = () => {
  const { t } = useLanguage();
  return (
    <section id="includes" className="edge bg-band border-y border-line">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
        <Title>{t.websites.includesTitle}</Title>
        <div className="mt-12 grid lg:grid-cols-[1.7fr_1fr] gap-12 lg:gap-16 items-start">
          <ul className="grid sm:grid-cols-2 gap-x-10">
            {t.websites.includes.map((item, index) => (
              <li key={item} className="border-b border-line">
                <Reveal delay={(index % 2) * 0.1} className="flex gap-4 py-5">
                  <motion.span aria-hidden="true" initial={{ scale: 0, rotate: -90 }} whileInView={{ scale: 1, rotate: 0 }} viewport={{ once: true }} transition={{ type: 'spring', stiffness: 260, damping: 16, delay: 0.15 + (index % 2) * 0.1 }} className="h-8 w-8 shrink-0 grid place-items-center rounded-full bg-[#ff9e1b] text-[#16120a]">
                    <Check className="w-4.5 h-4.5" strokeWidth={3} />
                  </motion.span>
                  <span className="text-lg font-semibold leading-snug pt-0.5">{item}</span>
                </Reveal>
              </li>
            ))}
          </ul>
          <Reveal from="right">
            <div className="spot rounded-2xl border border-line bg-panel p-7">
              <h3 className="text-xl font-extrabold">{t.websites.apartTitle}</h3>
              <ul className="mt-4 space-y-2.5 text-soft">{t.websites.apart.map((item) => <li key={item}>{item}</li>)}</ul>
              <p className="mt-6 pt-5 border-t border-line font-semibold leading-relaxed">{t.websites.scope}</p>
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
};

const SECTIONS = ['examples', 'includes', 'contact'] as const;

export const Websites: React.FC = () => {
  const { t } = useLanguage();
  return (
    <Layout home={t.websites.home} sections={SECTIONS.map((id) => ({ id, label: t.websites.nav[id] }))}>
      <Intro />
      <Trades />
      <Examples />
      <Includes />
      <Contact title={t.websites.contactTitle} intro={t.websites.contactIntro} />
    </Layout>
  );
};
