import React, { useState } from 'react';
import { motion } from 'motion/react';
import { ArrowUp, CircleCheck, Github, Linkedin, Mail, Send } from 'lucide-react';

import { EMAIL, GITHUB_URL, LINKEDIN_URL } from '../content';
import { useLanguage } from '../context/LanguageContext';
import { Reveal } from '../motion';

/** Messages arrive at Marcos's own inbox through this form service. */
const FORM_ENDPOINT = 'https://formspree.io/f/xwvzozok';

const fieldClass = 'mt-2 w-full min-h-12 px-4 py-3 rounded-xl bg-page border border-line text-ink text-base transition-[border-color,box-shadow] focus:outline-none focus:border-accent focus:shadow-[0_0_0_4px_var(--glow)]';

export const Contact: React.FC<{ title?: string; intro?: string }> = ({ title, intro }) => {
  const { t } = useLanguage();
  const [state, setState] = useState<'idle' | 'sending' | 'sent' | 'failed'>('idle');

  const send = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const form = event.currentTarget;
    setState('sending');
    try {
      const response = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' },
        signal: AbortSignal.timeout(20_000),
      });
      if (!response.ok) throw new Error(String(response.status));
      form.reset();
      setState('sent');
    } catch {
      setState('failed');
    }
  };

  return (
    <section id="contact" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28 grid lg:grid-cols-[1fr_1.15fr] gap-12 lg:gap-16">
      <div>
        <Reveal><h2 className="text-4xl sm:text-5xl font-extrabold tracking-tight leading-[1.08] text-balance">{title ?? t.contact.title}</h2></Reveal>
        <Reveal delay={0.1} className="mt-5 text-lg text-soft">{intro ?? t.contact.intro}</Reveal>
        <Reveal delay={0.2} className="mt-10">
          <h3 className="font-extrabold">{t.contact.direct}</h3>
          <ul className="mt-3 space-y-1">
            {[
              { icon: Mail, label: EMAIL, href: `mailto:${EMAIL}` },
              { icon: Linkedin, label: 'LinkedIn', href: LINKEDIN_URL },
              { icon: Github, label: 'GitHub', href: GITHUB_URL },
            ].map(({ icon: Icon, label, href }) => (
              <li key={label}>
                <a href={href} {...(href.startsWith('http') ? { target: '_blank', rel: 'noopener noreferrer' } : {})} className="group inline-flex items-center gap-3 min-h-12 text-lg font-semibold">
                  <Icon className="w-5 h-5 text-accent transition-transform group-hover:scale-125" aria-hidden="true" />
                  <span className="underlined break-all">{label}</span>
                </a>
              </li>
            ))}
          </ul>
        </Reveal>
      </div>

      <Reveal from="right">
        <form onSubmit={send} className="spot rounded-2xl bg-panel border border-line p-6 sm:p-9 shadow-2xl shadow-black/15 space-y-5">
          <div className="grid sm:grid-cols-2 gap-5">
            <label className="font-bold">{t.contact.name}<input name="nombre" required maxLength={120} autoComplete="name" className={fieldClass} /></label>
            <label className="font-bold">{t.contact.email}<input name="email" type="email" required maxLength={200} autoComplete="email" className={fieldClass} /></label>
            <label className="font-bold">{t.contact.phone}<input name="telefono" type="tel" maxLength={40} autoComplete="tel" className={fieldClass} /></label>
            <label className="font-bold">{t.contact.type}
              <select name="tipo_proyecto" className={fieldClass}>{t.contact.types.map((type) => <option key={type}>{type}</option>)}</select>
            </label>
          </div>
          <label className="block font-bold">{t.contact.message}<textarea name="mensaje" required rows={5} maxLength={4000} className={fieldClass} /></label>
          <button type="submit" disabled={state === 'sending'} className="button button-main w-full">
            {state === 'sending' ? t.contact.sending : t.contact.send}
            <Send className="w-5 h-5" aria-hidden="true" />
          </button>
          <div role="status" className="empty:hidden">
            {state === 'sent' && (
              <motion.p initial={{ opacity: 0, scale: 0.9 }} animate={{ opacity: 1, scale: 1 }} transition={{ type: 'spring', stiffness: 300, damping: 18 }} className="flex items-center gap-3 font-bold text-good">
                <CircleCheck className="w-6 h-6 shrink-0" aria-hidden="true" />{t.contact.sent}
              </motion.p>
            )}
            {state === 'failed' && <p className="font-bold text-[#9b1c31] dark:text-[#ff9aa8]">{t.contact.failed}</p>}
          </div>
          <p className="text-sm text-soft">{t.contact.privacy}</p>
        </form>
      </Reveal>
    </section>
  );
};

export const Footer: React.FC = () => {
  const { t } = useLanguage();
  return (
    <footer className="border-t border-line bg-band">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 flex flex-wrap items-center justify-between gap-4 text-soft">
        <p><span className="font-mono font-semibold text-ink"><span className="text-accent">~/</span> maahcodev</span><span className="block text-sm mt-1">{t.footer}</span></p>
        <a href="#hero" className="group inline-flex items-center gap-2 min-h-11 font-bold text-ink"><span className="underlined">{t.top}</span><ArrowUp className="w-4 h-4 transition-transform group-hover:-translate-y-1" aria-hidden="true" /></a>
      </div>
    </footer>
  );
};
