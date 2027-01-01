import React, { useEffect, useRef, useState } from 'react';
import { motion, useScroll, useTransform } from 'motion/react';
import { ArrowRight, ArrowUpRight, Lightbulb, MonitorSmartphone, UsersRound } from 'lucide-react';

import { EXAMPLES, FLOWPILOT_URL } from '../content';
import { useLanguage } from '../context/LanguageContext';
import { EASE, Reveal, useMovement } from '../motion';

export const Title: React.FC<{ children: string; className?: string }> = ({ children, className = '' }) => (
  <h2 className={`text-4xl sm:text-5xl font-extrabold tracking-tight leading-[1.08] text-balance ${className}`}>
    {children.split(' ').map((word, index) => (
      <span key={`${word}${index}`} className="inline-block overflow-hidden align-bottom pb-1">
        <motion.span className="inline-block" initial={{ y: '105%' }} whileInView={{ y: 0 }} viewport={{ once: true }} transition={{ duration: 0.7, delay: index * 0.06, ease: EASE }}>
          {word}&nbsp;
        </motion.span>
      </span>
    ))}
  </h2>
);

const STEP_MS = 4200;

export const Project: React.FC = () => {
  const { t, language } = useLanguage();
  const { moving } = useMovement();
  const [step, setStep] = useState(0);
  const ref = useRef<HTMLElement>(null);
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start end', 'end start'] });
  const lift = useTransform(scrollYProgress, [0, 1], [24, -24]);

  useEffect(() => {
    if (!moving) return;
    const timer = setTimeout(() => setStep((step + 1) % 3), STEP_MS);
    return () => clearTimeout(timer);
  }, [step, moving]);

  // Where the picture moves to, so the eye goes to the part being explained.
  const view = [
    { scale: 1, x: '0%', y: '0%' },
    { scale: 1.55, x: '12%', y: '16%' },
    { scale: 1.9, x: '20%', y: '2%' },
  ][step];

  return (
    <section id="project" ref={ref} className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
      <Title>{t.project.title}</Title>
      <Reveal className="mt-5 text-lg text-soft max-w-2xl">{t.project.intro}</Reveal>

      <div className="mt-12 grid lg:grid-cols-[1.35fr_1fr] gap-10 lg:gap-14 items-center">
        <Reveal from="left" className="min-w-0">
          <motion.div style={{ y: lift }}>
            <div className="tilt rounded-2xl border border-line bg-band p-2 sm:p-3 shadow-2xl shadow-black/20">
              <div className="rounded-lg overflow-hidden aspect-[16/10]">
                <motion.img src={`/assets/demos/flowpilot/today-desktop-${language}.webp`} alt={t.hero.alt} width={1600} height={1000} loading="lazy" className="w-full h-full object-cover" animate={view} transition={{ duration: 1.2, ease: EASE }} />
              </div>
            </div>
          </motion.div>
        </Reveal>

        <div>
          <ol className="space-y-2">
            {t.project.steps.map((item, index) => (
              <li key={item.title}>
                <Reveal from="right" delay={index * 0.1}>
                  <button type="button" onClick={() => setStep(index)} aria-pressed={step === index} className="spot relative w-full text-left rounded-xl p-5 cursor-pointer border border-transparent transition-colors aria-pressed:bg-panel aria-pressed:border-line overflow-hidden">
                    <span className="flex gap-4">
                      <span className={`h-9 w-9 shrink-0 grid place-items-center rounded-full font-extrabold transition-colors ${step === index ? 'bg-[#ff9e1b] text-[#16120a]' : 'bg-band text-soft ring-1 ring-line'}`}>{index + 1}</span>
                      <span>
                        <strong className="block text-lg leading-9">{item.title}</strong>
                        <span className="block text-soft leading-relaxed">{item.body}</span>
                      </span>
                    </span>
                    {step === index && moving && (
                      <motion.span aria-hidden="true" key={`${step}-bar`} className="absolute left-0 right-0 bottom-0 h-1 origin-left bg-[#ff9e1b]" initial={{ scaleX: 0 }} animate={{ scaleX: 1 }} transition={{ duration: STEP_MS / 1000, ease: 'linear' }} />
                    )}
                  </button>
                </Reveal>
              </li>
            ))}
          </ol>
          <Reveal className="mt-7 space-y-5">
            <a href={FLOWPILOT_URL} target="_blank" rel="noopener noreferrer" className="button button-main w-full sm:w-auto">{t.project.open}<ArrowUpRight className="w-5 h-5" aria-hidden="true" /></a>
            <p className="text-sm text-soft leading-relaxed">{t.project.made}</p>
          </Reveal>
        </div>
      </div>
    </section>
  );
};

/** With an odd number of websites, the newest one takes the whole row. */
const wide = (index: number) => index === 0 && EXAMPLES.length % 2 === 1;

/** Every website made so far, each one moving inside its own window. */
export const Pages: React.FC = () => {
  const { t, language } = useLanguage();
  return (
    <section id="pages" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-20 sm:pb-28">
      <Title>{t.pages.title}</Title>
      <Reveal className="mt-5 text-lg text-soft max-w-2xl text-pretty">{t.pages.intro}</Reveal>
      <div className="mt-12 grid md:grid-cols-2 gap-6 lg:gap-8">
        {EXAMPLES.map((example, index) => (
          <Reveal key={example.name} delay={(index % 2) * 0.12} className={`h-full ${wide(index) ? 'md:col-span-2' : ''}`}>
            <a href={example.url} className="group tilt spot h-full flex flex-col rounded-2xl border border-line bg-panel p-3 hover:border-accent transition-colors">
              <span className={`page-window block rounded-lg aspect-[16/10] ${wide(index) ? 'md:aspect-[2/1]' : ''}`}>
                <img src={`${example.pictures}/page-desktop-${language}.webp`} alt="" width={1280} height={2967} loading="lazy" className="page-scroll" style={{ animationDelay: `${index * 1.5}s` }} />
              </span>
              <span className="flex flex-wrap items-end justify-between gap-x-6 gap-y-4 p-4 pt-6">
                <span>
                  <strong className="block text-3xl font-extrabold tracking-tight">{example.name}</strong>
                  <span className="mt-1 block text-soft">{example.kind[language]}</span>
                </span>
                <span className="inline-flex items-center gap-2 font-bold text-accent"><span className="underlined">{t.pages.open}</span><ArrowUpRight className="w-5 h-5 transition-transform group-hover:-translate-y-1 group-hover:translate-x-1" aria-hidden="true" /></span>
              </span>
            </a>
          </Reveal>
        ))}
      </div>
      <Reveal className="mt-10">
        <a href="/websites/#examples" className="button button-plain w-full sm:w-auto">{t.pages.all}<ArrowRight className="w-5 h-5" aria-hidden="true" /></a>
      </Reveal>
    </section>
  );
};

const SERVICE_ICONS = [MonitorSmartphone, UsersRound, Lightbulb];

export const Services: React.FC = () => {
  const { t } = useLanguage();
  return (
    <section id="services" className="edge bg-band border-y border-line">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
        <Title className="max-w-3xl">{t.services.title}</Title>
        <div className="mt-12 grid md:grid-cols-3 gap-5">
          {t.services.items.map((item, index) => {
            const Icon = SERVICE_ICONS[index];
            const outside = item.href.startsWith('http');
            return (
              <Reveal key={item.title} delay={index * 0.12} className="h-full">
                <a href={item.href} {...(outside ? { target: '_blank', rel: 'noopener noreferrer' } : {})} className="group tilt spot h-full flex flex-col gap-4 p-7 rounded-2xl bg-panel border border-line hover:border-accent transition-colors">
                  <Icon className="w-9 h-9 text-accent transition-transform duration-500 group-hover:-rotate-12 group-hover:scale-125" aria-hidden="true" />
                  <h3 className="text-2xl font-extrabold leading-tight">{item.title}</h3>
                  <p className="text-soft leading-relaxed">{item.body}</p>
                  <span className="mt-auto pt-3 inline-flex items-center gap-2 font-bold text-accent">
                    <span className="underlined">{item.link}</span>
                    <ArrowRight className="w-4 h-4 transition-transform group-hover:translate-x-1.5" aria-hidden="true" />
                  </span>
                </a>
              </Reveal>
            );
          })}
        </div>
      </div>
    </section>
  );
};

export const Process: React.FC = () => {
  const { t } = useLanguage();
  return (
    <section id="process" className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28">
      <Title>{t.process.title}</Title>
      <ol className="relative mt-12 space-y-12 pl-16 sm:pl-24">
        {t.process.steps.map((step, index) => (
          <li key={step.title} className="relative">
            {index < t.process.steps.length - 1 && (
              <span aria-hidden="true" className="absolute -left-[2.56rem] sm:-left-[4.06rem] top-6 -bottom-18 w-0.5 bg-line">
                <motion.span initial={{ scaleY: 0 }} whileInView={{ scaleY: 1 }} viewport={{ once: true, amount: 0.6 }} transition={{ duration: 0.9, delay: 0.25, ease: EASE }} className="block h-full origin-top bg-[#ff9e1b]" />
              </span>
            )}
            <motion.span aria-hidden="true" initial={{ scale: 0, rotate: -90 }} whileInView={{ scale: 1, rotate: 0 }} viewport={{ once: true, amount: 1 }} transition={{ type: 'spring', stiffness: 240, damping: 16 }}
              className="absolute -left-16 sm:-left-24 top-0 h-12 w-12 sm:h-16 sm:w-16 grid place-items-center rounded-full bg-[#ff9e1b] text-[#16120a] text-xl sm:text-2xl font-extrabold">
              {index + 1}
            </motion.span>
            <Reveal from="right">
              <h3 className="text-2xl sm:text-3xl font-extrabold leading-12 sm:leading-16">{step.title}</h3>
              <p className="text-lg text-soft leading-relaxed">{step.body}</p>
            </Reveal>
          </li>
        ))}
      </ol>
    </section>
  );
};

export const About: React.FC<{ onOpenCv: () => void }> = ({ onOpenCv }) => {
  const { t } = useLanguage();
  return (
    <section id="about" className="edge bg-band border-y border-line">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28 grid lg:grid-cols-2 gap-14 items-start">
        <div>
          <Title>{t.about.title}</Title>
          {t.about.body.map((paragraph, index) => (
            <Reveal key={index} delay={index * 0.1} className="mt-6 text-lg leading-relaxed text-soft max-w-xl">{paragraph}</Reveal>
          ))}
          <Reveal className="mt-8">
            <button type="button" onClick={onOpenCv} className="button button-plain">{t.hero.cv}</button>
          </Reveal>
        </div>
        <div>
          <h3 className="text-2xl font-extrabold lg:pt-3">{t.about.toolsTitle}</h3>
          <ul className="mt-6 flex flex-wrap gap-3">
            {t.tools.map((tool, index) => (
              <motion.li key={tool} initial={{ opacity: 0, scale: 0.6, y: 24 }} whileInView={{ opacity: 1, scale: 1, y: 0 }} viewport={{ once: true }} whileHover={{ y: -6, rotate: index % 2 ? 2 : -2 }} transition={{ type: 'spring', stiffness: 260, damping: 18, delay: index * 0.04 }}
                className="px-5 py-3 rounded-xl bg-panel border border-line text-lg font-bold hover:border-accent">
                {tool}
              </motion.li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
};
