import React from 'react';
import { AnimatePresence, motion, useScroll, useTransform } from 'motion/react';
import { ArrowRight, Mail, Pause, PhoneCall, Play, UserPlus } from 'lucide-react';

import { useLanguage } from '../context/LanguageContext';
import { EASE, useLoop, useMovement } from '../motion';

export const rise = (delay: number) => ({
  initial: { opacity: 0, y: 30 },
  animate: { opacity: 1, y: 0 },
  transition: { duration: 0.8, delay, ease: EASE },
});

/** The last word changes; the space for the longest one is always reserved. */
export const Ending: React.FC<{ endings: string[] }> = ({ endings }) => {
  const word = endings[useLoop(endings.length, 3200)];
  const longest = endings.reduce((a, b) => (b.length > a.length ? b : a));
  return (
    <>
      <span className="sr-only">{endings[0]}</span>
      <span aria-hidden="true" className="relative inline-block whitespace-nowrap text-accent">
        <span className="invisible">{longest}</span>
        <span key={word} className="absolute left-0 top-0">
          {[...word].map((letter, index) => (
            <span key={index} className="letter" style={{ '--i': index } as React.CSSProperties}>{letter}</span>
          ))}
        </span>
      </span>
    </>
  );
};

/** Stops and resumes everything that moves by itself. */
export const PauseButton: React.FC = () => {
  const { t } = useLanguage();
  const { moving, setMoving } = useMovement();
  const label = moving ? t.pause : t.play;
  return (
    <button type="button" onClick={() => setMoving(!moving)} aria-label={label} title={label} className="shrink-0 h-11 w-11 grid place-items-center rounded-lg border border-line cursor-pointer hover:text-ink motion-reduce:hidden">
      {moving ? <Pause className="w-4 h-4" aria-hidden="true" /> : <Play className="w-4 h-4" aria-hidden="true" />}
    </button>
  );
};

const STORY_ICONS = [UserPlus, Mail, PhoneCall];

/** The product at work: a customer arrives, you are told, you win the job. */
const Scene: React.FC = () => {
  const { t, language } = useLanguage();
  const step = useLoop(3, 2600);
  const { scrollY } = useScroll();
  const slow = useTransform(scrollY, [0, 700], [0, -36]);
  const fast = useTransform(scrollY, [0, 700], [0, -96]);
  const Icon = STORY_ICONS[step];
  const message = t.hero.story[step];

  return (
    <figure className="min-w-0">
      <div className="tilt relative pr-[14%] pb-20 sm:pb-16">
        <motion.div initial={{ opacity: 0, x: 70, rotate: 2 }} animate={{ opacity: 1, x: 0, rotate: 0 }} transition={{ duration: 1.1, delay: 0.25, ease: EASE }}>
          <motion.img style={{ y: slow }} src={`/assets/demos/flowpilot/today-desktop-${language}.webp`} alt={t.hero.alt} width={1600} height={1000} className="w-full h-auto rounded-xl border border-line shadow-2xl shadow-black/25" />
        </motion.div>
        <motion.div initial={{ opacity: 0, y: 90 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 1.1, delay: 0.55, ease: EASE }} className="absolute right-0 bottom-6 w-[31%]">
          <motion.div style={{ y: fast }}>
            <img src={`/assets/demos/flowpilot/today-phone-${language}.webp`} alt="" width={780} height={1520} className="bob w-full h-auto rounded-[1.1rem] border-4 border-[#101d33] shadow-2xl shadow-black/40" />
          </motion.div>
        </motion.div>

        <div aria-hidden="true" className="absolute left-0 lg:-left-5 bottom-2 w-[min(19rem,66%)] h-20">
          <AnimatePresence mode="popLayout">
            <motion.div key={step} initial={{ opacity: 0, y: 34, scale: 0.9 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -26, scale: 0.94 }} transition={{ duration: 0.55, ease: EASE }}
              className="flex items-center gap-3 p-3 rounded-xl bg-panel border border-line shadow-xl shadow-black/25">
              <span className={`h-11 w-11 shrink-0 grid place-items-center rounded-lg ${step === 2 ? 'bg-[#0b7a52] text-white' : 'bg-[#ff9e1b] text-[#16120a]'}`}>
                <Icon className="w-5 h-5" />
              </span>
              <span className="min-w-0 leading-snug">
                <strong className="block text-sm">{message.who}</strong>
                <span className="block text-sm text-soft">{message.what}</span>
              </span>
            </motion.div>
          </AnimatePresence>
        </div>
      </div>
      <figcaption className="mt-3 flex items-center justify-between gap-4 text-sm text-soft">
        {t.hero.caption}
        <PauseButton />
      </figcaption>
    </figure>
  );
};

export const Hero: React.FC<{ onOpenCv: () => void }> = ({ onOpenCv }) => {
  const { t, language } = useLanguage();
  return (
    <section id="hero" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 sm:pt-14 pb-16 lg:pb-20 grid lg:grid-cols-[1.05fr_1fr] gap-12 lg:gap-14 items-center">
      <div className="min-w-0">
        <h1 key={language} className="text-[2.6rem] sm:text-6xl xl:text-[4.1rem] leading-[1.06] font-extrabold tracking-tight">
          <motion.span {...rise(0.05)} className="block font-serif italic font-normal text-accent text-[min(2.6rem,9.4vw)] sm:text-[1em] lg:text-[0.88em] lg:leading-[1.2] lg:whitespace-nowrap">{t.hero.lead}</motion.span>
          <motion.span {...rise(0.18)} className="block">{t.hero.title} <Ending endings={t.hero.endings} /></motion.span>
        </h1>
        <motion.p {...rise(0.32)} className="mt-6 text-lg leading-relaxed text-soft max-w-xl">{t.hero.intro}</motion.p>
        <motion.div {...rise(0.44)} className="mt-8 flex flex-wrap gap-3">
          <a href="/websites/" className="button button-main w-full sm:w-auto">{t.hero.business}<ArrowRight className="w-5 h-5" aria-hidden="true" /></a>
          <a href="#project" className="button button-plain w-full sm:w-auto">{t.hero.project}</a>
        </motion.div>
        <motion.p {...rise(0.56)} className="mt-6 text-soft">
          {t.hero.hire}{' '}
          <button type="button" onClick={onOpenCv} className="underlined font-bold text-accent cursor-pointer">{t.hero.cv}</button>
        </motion.p>
      </div>
      <Scene />
    </section>
  );
};

/** The list is read once; the second copy only closes the loop. */
export const Trades: React.FC = () => {
  const { t } = useLanguage();
  return (
    <div className="edge border-y border-line bg-band py-5">
      <div className="marquee"><div className="marquee-track">
        {[0, 1].map((copy) => (
          <ul key={copy} aria-hidden={copy === 1} className="flex shrink-0">
            {t.trades.map((trade) => (
              <li key={trade} className="px-7 text-xl sm:text-2xl font-extrabold whitespace-nowrap text-soft">{trade}</li>
            ))}
          </ul>
        ))}
      </div></div>
    </div>
  );
};
