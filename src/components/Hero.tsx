import React, { useState } from 'react';
import { useLanguage } from '../context/LanguageContext';
import { useNotifications } from '../context/NotificationContext';
import { ArrowRight, ArrowUpRight, Github, Linkedin, Mail, Check } from 'lucide-react';
import confetti from 'canvas-confetti';
import { SectionGlow } from './Atmosphere';
import { FLOWPILOT_URL } from '../data/translations';

interface HeroProps {
  onOpenResume: () => void;
}

export const Hero: React.FC<HeroProps> = ({ onOpenResume }) => {
  const { t, language } = useLanguage();
  const { addToast } = useNotifications();
  const [copiedEmail, setCopiedEmail] = useState(false);

  const handleCopyEmail = () => {
    navigator.clipboard.writeText('maahcodev@gmail.com');
    setCopiedEmail(true);
    addToast({
      title: t.hero.terminal.emailCopiedTitle,
      message: t.hero.terminal.emailCopiedDesc,
      type: 'success',
    });
    confetti({
      particleCount: 35,
      spread: 60,
      origin: { y: 0.7 }
    });
    setTimeout(() => setCopiedEmail(false), 3000);
  };

  const coreStack = [
    { name: 'Python', primary: true },
    { name: 'FastAPI', primary: true },
    { name: 'HTML', primary: false },
    { name: 'CSS', primary: false },
    { name: 'JavaScript', primary: false },
    { name: 'Git', primary: false },
    { name: 'Linux', primary: false },
  ];

  return (
    <section
      id="hero"
      className="relative isolate pt-24 sm:pt-32 pb-16 sm:pb-24 overflow-hidden"
    >
      {/* Background ambient accents */}
      <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] sm:w-[800px] h-[400px] bg-gradient-to-tr from-amber-500/10 via-sky-500/5 to-emerald-500/10 blur-3xl pointer-events-none -z-10 rounded-full" />
      <div className="absolute inset-0 bg-grid-pattern opacity-40 pointer-events-none -z-10" />
      <SectionGlow variant="hero" />

      {/* Sparse decorative technical marks — abstract, non-factual, pure decoration */}
      <div aria-hidden="true" className="hidden lg:flex absolute top-20 right-10 -z-10 font-mono text-[10px] atmos-mark select-none pointer-events-none items-center gap-1">
        <span>+</span>
        <span className="opacity-70">grid_ref::0x1a</span>
      </div>
      <div aria-hidden="true" className="hidden lg:block absolute bottom-10 left-6 -z-10 font-mono text-[10px] atmos-mark select-none pointer-events-none">
        ~/maahcodev/portfolio
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-8 items-center">

          {/* Left Column: Bio, Title & CTAs */}
          <div className="lg:col-span-7 space-y-6 sm:space-y-8">

            {/* Status and Creator Badge */}
            <div className="inline-flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-medium bg-emerald-50 dark:bg-emerald-950/50 text-emerald-700 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800/60 shadow-2xs">
                <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
                {t.hero.badge}
              </span>
              <span className="text-xs font-mono text-slate-500 dark:text-slate-400">
                {t.hero.sub}
              </span>
            </div>

            {/* Display Title with Serif + Sans Pairing */}
            <div className="space-y-1">
              <h1 className="text-4xl sm:text-5xl xl:text-6xl font-extrabold tracking-tight text-balance text-slate-900 dark:text-slate-50 leading-[1.1]">
                <span className="font-serif italic font-normal text-amber-600 dark:text-amber-400 mr-2 sm:mr-3">
                  {t.hero.titlePrimary}
                </span>{' '}
                <br />
                <span className="font-sans font-extrabold text-slate-900 dark:text-white">
                  {t.hero.titleSecondary}
                </span>
              </h1>
            </div>

            {/* Description */}
            <p className="text-base sm:text-lg text-slate-600 dark:text-slate-300 max-w-2xl leading-relaxed font-normal">
              {t.hero.description}
            </p>

            {/* Two visitors, two ways in: a business first, then whoever is hiring. */}
            <div className="flex flex-wrap items-center gap-3 pt-2">
              <a
                id="hero-btn-business"
                href="/websites/"
                className="btn-sheen inline-flex items-center justify-center gap-2 min-h-12 w-full sm:w-auto px-6 rounded-lg bg-amber-500 hover:bg-amber-400 active:bg-amber-600 text-slate-950 font-bold text-base transition-all shadow-sm hover:shadow-md hover:shadow-amber-500/20 active:scale-[0.98]"
              >
                <span>{t.hero.btnBusiness}</span>
                <ArrowRight className="w-4 h-4" />
              </a>
              <a
                id="hero-btn-view-projects"
                href="#projects"
                className="inline-flex items-center justify-center min-h-12 w-full sm:w-auto px-6 rounded-lg bg-white dark:bg-slate-800 text-slate-800 dark:text-slate-100 hover:bg-slate-100 dark:hover:bg-slate-700 font-bold text-base border border-slate-300 dark:border-slate-700 transition-all active:scale-[0.98]"
              >
                {t.hero.btnViewProjects}
              </a>
            </div>
            <p className="text-sm text-slate-600 dark:text-slate-300">
              {t.hero.hireNote}{' '}
              <button
                id="hero-btn-open-resume"
                onClick={onOpenResume}
                className="inline-block py-1 font-bold text-amber-700 dark:text-amber-400 underline underline-offset-4"
              >
                {t.hero.btnResume}
              </button>
            </p>

            {/* Core Stack Tags & Social Links */}
            <div className="pt-4 border-t border-slate-200 dark:border-slate-800/80 space-y-3">
              <div className="flex items-center justify-between flex-wrap gap-2">
                <span className="text-[11px] font-mono uppercase tracking-widest text-slate-400 dark:text-slate-500 font-semibold">
                  {t.hero.coreStackTitle}
                </span>

                {/* Social Channel Links */}
                <div className="flex items-center gap-2">
                  <a
                    id="hero-social-github"
                    href="https://github.com/macodev-82"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="p-1.5 rounded-md text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                    title="GitHub: macodev-82"
                    aria-label="Perfil de GitHub"
                  >
                    <Github className="w-4 h-4" />
                  </a>
                  <a
                    id="hero-social-linkedin"
                    href="https://www.linkedin.com/in/marcos-alvarez-6487b5185"
                    target="_blank"
                    rel="noopener noreferrer"
                    className="p-1.5 rounded-md text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                    title="LinkedIn: Marcos Alvarez"
                    aria-label="Perfil de LinkedIn"
                  >
                    <Linkedin className="w-4 h-4" />
                  </a>
                  <button
                    id="hero-social-copy-email"
                    onClick={handleCopyEmail}
                    className="flex items-center gap-1 p-1.5 rounded-md text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                    title="Copiar email: maahcodev@gmail.com"
                    aria-label={t.hero.terminal.copyEmailAriaLabel}
                  >
                    {copiedEmail ? <Check className="w-4 h-4 text-emerald-500" /> : <Mail className="w-4 h-4" />}
                  </button>
                </div>
              </div>

              {/* Stack Pills */}
              <div className="flex flex-wrap items-center gap-1.5 sm:gap-2">
                {coreStack.map((item) => (
                  <span
                    key={item.name}
                    className={`px-2.5 py-1 rounded-md text-xs font-mono font-medium transition-colors ${
                      item.primary
                        ? 'bg-amber-500/10 text-amber-700 dark:text-amber-300 border border-amber-500/20'
                        : 'bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 border border-slate-200 dark:border-slate-700/60'
                    }`}
                  >
                    {item.name}
                  </span>
                ))}
              </div>
            </div>

          </div>

          {/* Right column: the product itself, not a drawing of one. */}
          <figure className="lg:col-span-5 min-w-0 space-y-4">
            <div className="relative pb-10 pr-16 sm:pr-24">
              <img
                src={`/assets/demos/flowpilot/today-desktop-${language}.webp`}
                alt={t.hero.showcase.alt}
                width={1600}
                height={1000}
                className="w-full h-auto rounded-xl border border-slate-300 dark:border-slate-700 shadow-xl"
              />
              <img
                src={`/assets/demos/flowpilot/today-phone-${language}.webp`}
                alt=""
                width={780}
                height={1520}
                className="absolute right-0 bottom-0 w-[32%] h-auto rounded-2xl border-4 border-slate-900 shadow-2xl"
              />
            </div>
            <figcaption className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 text-sm text-slate-600 dark:text-slate-300">
              <span>
                <strong className="text-slate-900 dark:text-white">{t.hero.showcase.caption}</strong>
                <span className="block">{t.hero.showcase.note}</span>
              </span>
              <a
                id="hero-open-flowpilot"
                href={FLOWPILOT_URL}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1.5 min-h-11 font-bold text-amber-700 dark:text-amber-400 underline underline-offset-4"
              >
                {t.hero.showcase.open}
                <ArrowUpRight className="w-4 h-4" />
              </a>
            </figcaption>
          </figure>

        </div>
      </div>
    </section>
  );
};
