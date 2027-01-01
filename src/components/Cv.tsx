import React, { useEffect, useRef } from 'react';
import { Printer, X } from 'lucide-react';

import { EMAIL, FLOWPILOT_URL, GITHUB_URL, LINKEDIN_URL } from '../content';
import { useLanguage } from '../context/LanguageContext';

const bare = (url: string) => url.replace(/^https:\/\/(www\.)?/, '');

/** A native dialog: the browser keeps the focus inside and closes it with Escape. */
export const Cv: React.FC<{ open: boolean; onClose: () => void }> = ({ open, onClose }) => {
  const { t } = useLanguage();
  const ref = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) dialog.showModal();
    if (!open && dialog.open) dialog.close();
  }, [open]);

  const heading = 'text-lg font-extrabold text-accent';
  return (
    <dialog ref={ref} onClose={onClose} onClick={(event) => event.target === ref.current && onClose()} aria-labelledby="cv-title" className="cv w-[min(46rem,calc(100vw-2rem))] max-h-[88vh] overflow-auto rounded-2xl bg-panel text-ink border border-line shadow-2xl p-0">
      <div className="p-6 sm:p-10 space-y-7">
        <div className="flex items-start justify-between gap-4">
          <div>
            <h2 id="cv-title" className="text-3xl sm:text-4xl font-extrabold tracking-tight">Marcos Alvarez</h2>
            <p className="mt-1 text-lg text-soft">{t.cv.role}, {t.cv.place}</p>
          </div>
          <button type="button" onClick={onClose} aria-label={t.cv.close} className="no-print h-11 w-11 shrink-0 grid place-items-center rounded-lg border border-line cursor-pointer"><X className="w-5 h-5" aria-hidden="true" /></button>
        </div>
        <ul className="flex flex-wrap gap-x-6 gap-y-1 text-sm">
          {[[EMAIL, `mailto:${EMAIL}`], ['maahcodev.dev', 'https://maahcodev.dev'], [bare(LINKEDIN_URL), LINKEDIN_URL], [bare(GITHUB_URL), GITHUB_URL]].map(([label, href]) => (
            <li key={label}><a href={href} className="inline-block py-1 underline underline-offset-4 break-all">{label}</a></li>
          ))}
        </ul>
        <p className="leading-relaxed">{t.cv.summary}</p>
        <div>
          <h3 className={heading}>{t.cv.projectTitle}</h3>
          <p className="mt-2 font-bold">FlowPilot, <a href={FLOWPILOT_URL} className="underline underline-offset-4">{bare(FLOWPILOT_URL)}</a></p>
          <p className="mt-1 leading-relaxed">{t.cv.project}</p>
          <p className="mt-2 text-soft leading-relaxed">{t.project.made}</p>
        </div>
        <div>
          <h3 className={heading}>{t.cv.toolsTitle}</h3>
          <p className="mt-2 leading-relaxed">{t.tools.join(', ')}.</p>
        </div>
        <div>
          <h3 className={heading}>{t.cv.languagesTitle}</h3>
          <p className="mt-2">{t.cv.languages}</p>
        </div>
        <button type="button" onClick={() => print()} className="no-print button button-main w-full sm:w-auto">{t.cv.print}<Printer className="w-5 h-5" aria-hidden="true" /></button>
      </div>
    </dialog>
  );
};
