import React, { useEffect, useState } from 'react';
import { motion, useReducedMotion } from 'motion/react';

export const EASE = [0.22, 1, 0.36, 1] as const;

/** One switch for everything that moves by itself; the visitor can stop it. */
const MovementContext = React.createContext<{ moving: boolean; setMoving: (moving: boolean) => void }>({
  moving: true,
  setMoving: () => {},
});

export const MovementProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const reduced = useReducedMotion();
  const [moving, setMoving] = useState(true);
  const value = { moving: moving && !reduced, setMoving };
  return (
    <MovementContext.Provider value={value}>
      <div data-moving={value.moving}>{children}</div>
    </MovementContext.Provider>
  );
};

export const useMovement = () => React.useContext(MovementContext);

/** 0, 1, 2, 0… every `ms`, while movement is on and the tab is visible. */
export function useLoop(length: number, ms: number): number {
  const { moving } = useMovement();
  const [index, setIndex] = useState(0);
  useEffect(() => {
    if (!moving) return;
    const timer = setInterval(() => {
      if (!document.hidden) setIndex((current) => (current + 1) % length);
    }, ms);
    return () => clearInterval(timer);
  }, [moving, length, ms]);
  return index;
}

/** Comes in once, the first time it is seen. */
export const Reveal: React.FC<{
  children: React.ReactNode;
  className?: string;
  delay?: number;
  from?: 'below' | 'left' | 'right';
}> = ({ children, className, delay = 0, from = 'below' }) => (
  <motion.div
    className={className}
    initial={{ opacity: 0, y: from === 'below' ? 36 : 0, x: from === 'left' ? -56 : from === 'right' ? 56 : 0 }}
    whileInView={{ opacity: 1, x: 0, y: 0 }}
    viewport={{ once: true, amount: 0.25 }}
    transition={{ duration: 0.75, delay, ease: EASE }}
  >
    {children}
  </motion.div>
);

/**
 * Light that follows the pointer over `.spot`, and a slight tilt on `.tilt`.
 * One listener for the page, styles only, mouse only.
 */
export function usePointerEffects(): void {
  const reduced = useReducedMotion();
  useEffect(() => {
    if (reduced || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
    let frame = 0;
    let tilted: HTMLElement | null = null;
    const move = (event: PointerEvent) => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        document.documentElement.style.setProperty('--px', `${event.clientX}px`);
        document.documentElement.style.setProperty('--py', `${event.clientY}px`);
        const target = event.target instanceof Element ? event.target : null;
        const spot = target?.closest<HTMLElement>('.spot');
        if (spot) {
          const box = spot.getBoundingClientRect();
          spot.style.setProperty('--mx', `${event.clientX - box.left}px`);
          spot.style.setProperty('--my', `${event.clientY - box.top}px`);
        }
        const tilt = target?.closest<HTMLElement>('.tilt') ?? null;
        if (tilted && tilted !== tilt) {
          tilted.style.setProperty('--rx', '0deg');
          tilted.style.setProperty('--ry', '0deg');
        }
        tilted = tilt;
        if (tilt) {
          const box = tilt.getBoundingClientRect();
          tilt.style.setProperty('--ry', `${((event.clientX - box.left) / box.width - 0.5) * 7}deg`);
          tilt.style.setProperty('--rx', `${(0.5 - (event.clientY - box.top) / box.height) * 7}deg`);
        }
      });
    };
    addEventListener('pointermove', move, { passive: true });
    return () => {
      removeEventListener('pointermove', move);
      cancelAnimationFrame(frame);
    };
  }, [reduced]);
}
