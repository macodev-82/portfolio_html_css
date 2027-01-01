import React from 'react';

/** An M made of two strokes that cross. It draws itself once, and again under the pointer. `short` leaves only the M on very small screens. */
export const Logo: React.FC<{ className?: string; short?: boolean }> = ({ className = '', short = false }) => (
  <span className={`logo inline-flex items-center gap-2.5 whitespace-nowrap ${className}`}>
    <svg viewBox="0 0 64 48" aria-hidden="true" className="h-[1.45em] w-auto">
      <defs>
        <linearGradient id="logo-a" x1="0" y1="1" x2="0.6" y2="0"><stop stopColor="#ff7a00" /><stop offset="1" stopColor="#ffb640" /></linearGradient>
        <linearGradient id="logo-b" x1="0" y1="0" x2="0.7" y2="1"><stop stopColor="#ffb640" /><stop offset="1" stopColor="#e65f00" /></linearGradient>
        <linearGradient id="logo-c" x1="0" y1="1" x2="0.6" y2="0"><stop stopColor="#1c4f9c" /><stop offset="1" stopColor="#5aa9f5" /></linearGradient>
        <linearGradient id="logo-d" x1="0" y1="0" x2="0.7" y2="1"><stop stopColor="#5aa9f5" /><stop offset="1" stopColor="#2463b8" /></linearGradient>
      </defs>
      <g fill="none" strokeWidth="10.5" strokeLinecap="round">
        <path pathLength="1" d="M32 34L45 8" stroke="url(#logo-c)" style={{ '--i': 2 } as React.CSSProperties} />
        <path pathLength="1" d="M45 8L58 42" stroke="url(#logo-d)" style={{ '--i': 3 } as React.CSSProperties} />
        <path pathLength="1" d="M6 42L19 8" stroke="url(#logo-a)" style={{ '--i': 0 } as React.CSSProperties} />
        <path pathLength="1" d="M19 8L32 34" stroke="url(#logo-b)" style={{ '--i': 1 } as React.CSSProperties} />
      </g>
    </svg>
    <span className={`font-extrabold tracking-[-0.035em] ${short ? 'max-[349px]:hidden' : ''}`}>maah<span className="font-medium">codev</span></span>
  </span>
);
