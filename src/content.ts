export type Language = 'es' | 'en';

export const FLOWPILOT_URL = 'https://www.flowpilotplatform.com';
export const EMAIL = 'maahcodev@gmail.com';
export const GITHUB_URL = 'https://github.com/macodev-82';
export const LINKEDIN_URL = 'https://www.linkedin.com/in/marcos-alvarez-6487b5185';

/** Only what exists and can be shown. Names inside the pictures are invented. */
const es = {
  skip: 'Saltar al contenido',
  nav: { project: 'FlowPilot', services: 'Servicios', process: 'Cómo trabajo', about: 'Sobre mí', contact: 'Contacto' },
  menuOpen: 'Abrir menú',
  menuClose: 'Cerrar menú',
  themeToDark: 'Cambiar a colores oscuros',
  themeToLight: 'Cambiar a colores claros',
  pause: 'Parar el movimiento',
  play: 'Seguir el movimiento',
  hero: {
    lead: 'Páginas web y sistemas',
    title: 'para que tu negocio no pierda',
    endings: ['clientes.', 'llamadas.', 'trabajos.'],
    intro: 'Soy Marcos Alvarez, desarrollador web en Miami. Hago páginas en español e inglés y sistemas sencillos que te avisan cuando llega un cliente.',
    business: 'Quiero algo para mi negocio',
    project: 'Ver lo que hago',
    hire: '¿Buscas un desarrollador para tu equipo?',
    cv: 'Ver mi CV',
    alt: 'Pantalla de FlowPilot con los clientes que esperan una llamada y botones para llamar o escribir por WhatsApp',
    caption: 'FlowPilot, hecho por mí. Los nombres son inventados.',
    story: [
      { who: 'Rosa Medina', what: 'dejó su teléfono en tu enlace' },
      { who: 'Correo nuevo', what: 'Tienes un cliente esperando' },
      { who: 'Llamaste a Rosa', what: 'Trabajo ganado' },
    ],
  },
  trades: ['Limpieza', 'Barberías', 'Uñas', 'Plomería', 'Jardinería', 'Mudanzas', 'Pintura', 'Mecánica', 'Aire acondicionado', 'Restaurantes'],
  project: {
    title: 'FlowPilot ya está funcionando',
    intro: 'Un sistema para que los negocios de servicios no pierdan clientes. Puedes abrirlo ahora mismo.',
    steps: [
      { title: 'El cliente deja sus datos', body: 'Abre tu enlace desde Instagram, WhatsApp o Google y escribe su nombre y teléfono.' },
      { title: 'Te llega un aviso', body: 'Recibes un correo y lo ves en tu lista. Arriba queda el que más lleva esperando.' },
      { title: 'Lo llamas y lo marcas', body: 'Llamas o escribes por WhatsApp con un toque, y apuntas si ganaste el trabajo.' },
    ],
    open: 'Abrir FlowPilot',
    made: 'Next.js, React, TypeScript y PostgreSQL. Hecho con ayuda de herramientas de IA, con 150 pruebas automáticas.',
  },
  services: {
    title: 'Qué puedo hacer por tu negocio',
    items: [
      { title: 'Tu página web', body: 'Una página clara en español e inglés, que se ve bien en el teléfono y tiene botones para llamarte o escribirte.', link: 'Ver páginas de ejemplo', href: '/websites/' },
      { title: 'Un sistema para tus clientes', body: 'Un enlace donde te dejan sus datos, un aviso cuando llegan y una lista para saber a quién falta llamar.', link: 'Conocer FlowPilot', href: FLOWPILOT_URL },
      { title: 'Algo a tu medida', body: 'Dime qué tarea repites todos los días. Miramos juntos si se puede hacer sola y cuánto costaría.', link: 'Contarme tu idea', href: '#contact' },
    ],
  },
  process: {
    title: 'Cómo trabajo',
    steps: [
      { title: 'Hablamos', body: 'Me cuentas qué necesitas y qué te quita más tiempo.' },
      { title: 'Te enseño un ejemplo', body: 'Ves cómo quedaría antes de decidir, con el nombre de tu negocio.' },
      { title: 'Lo construyo', body: 'Te aviso de cada avance y cambias lo que no te guste.' },
      { title: 'Lo publicamos', body: 'Lo probamos juntos en tu teléfono y queda funcionando en internet.' },
    ],
  },
  about: {
    title: 'Sobre mí',
    body: [
      'Aprendí a programar por mi cuenta. Maahcodev es mi trabajo: hacer cosas útiles para negocios pequeños, explicadas sin palabras raras.',
      'Uso herramientas de inteligencia artificial para avanzar más rápido y reviso cada cambio con pruebas antes de publicarlo.',
    ],
    toolsTitle: 'Con qué trabajo',
  },
  tools: ['HTML', 'CSS', 'JavaScript', 'TypeScript', 'React', 'Next.js', 'Tailwind CSS', 'PostgreSQL', 'Python', 'FastAPI', 'Git', 'Linux'],
  contact: {
    title: '¿Qué necesita tu negocio?',
    intro: 'Escríbeme y te respondo a tu correo o tu teléfono.',
    name: 'Tu nombre',
    email: 'Tu correo',
    phone: 'Tu teléfono (opcional)',
    type: 'Qué necesitas',
    types: ['Una página web', 'Un sistema para mis clientes', 'Algo a mi medida', 'Busco un desarrollador'],
    message: 'Cuéntame un poco',
    send: 'Enviar mensaje',
    sending: 'Enviando',
    sent: 'Mensaje enviado. Te respondo pronto.',
    failed: 'No se envió. Revisa tu internet o escríbeme a maahcodev@gmail.com.',
    privacy: 'Uso tus datos solo para responderte.',
    direct: 'También me encuentras aquí',
  },
  cv: {
    title: 'Currículum',
    role: 'Desarrollador web',
    place: 'Miami, Florida',
    summary: 'Desarrollador web autodidacta. Hago páginas en español e inglés y sistemas para negocios de servicios, desde la idea hasta que quedan publicados. Trabajo con ayuda de herramientas de IA y con pruebas automáticas.',
    projectTitle: 'Proyecto principal',
    project: 'Sistema en español e inglés para que los negocios de servicios no pierdan clientes: formulario público, avisos por correo, lista de clientes y permisos. Cada negocio ve solo sus propios datos.',
    toolsTitle: 'Herramientas',
    languagesTitle: 'Idiomas',
    languages: 'Español',
    print: 'Imprimir o guardar en PDF',
    close: 'Cerrar',
  },
  footer: 'Hecho en Miami por Marcos Alvarez',
  top: 'Volver arriba',
};

export type Content = typeof es;

const en: Content = {
  skip: 'Skip to content',
  nav: { project: 'FlowPilot', services: 'Services', process: 'How I work', about: 'About me', contact: 'Contact' },
  menuOpen: 'Open menu',
  menuClose: 'Close menu',
  themeToDark: 'Switch to dark colors',
  themeToLight: 'Switch to light colors',
  pause: 'Stop the movement',
  play: 'Resume the movement',
  hero: {
    lead: 'Websites and simple systems',
    title: 'so your business stops losing',
    endings: ['customers.', 'calls.', 'jobs.'],
    intro: 'I am Marcos Alvarez, a web developer in Miami. I build websites in English and Spanish, and simple systems that tell you when a customer arrives.',
    business: 'I need something for my business',
    project: 'See what I do',
    hire: 'Hiring a developer?',
    cv: 'See my résumé',
    alt: 'FlowPilot screen with the customers waiting for a call and buttons to call or write on WhatsApp',
    caption: 'FlowPilot, built by me. The names are invented.',
    story: [
      { who: 'Rosa Medina', what: 'left her phone number' },
      { who: 'New e-mail', what: 'A customer is waiting for you' },
      { who: 'You called Rosa', what: 'Job won' },
    ],
  },
  trades: ['Cleaning', 'Barbershops', 'Nails', 'Plumbing', 'Landscaping', 'Moving', 'Painting', 'Mechanics', 'Air conditioning', 'Restaurants'],
  project: {
    title: 'FlowPilot is already working',
    intro: 'A system that helps service businesses stop losing customers. You can open it right now.',
    steps: [
      { title: 'The customer leaves their details', body: 'They open your link from Instagram, WhatsApp or Google and write a name and phone number.' },
      { title: 'You get a notice', body: 'You receive an e-mail and see them on your list. Whoever has waited longest stays at the top.' },
      { title: 'You call and mark the result', body: 'Call or write on WhatsApp with one tap, and note whether you won the job.' },
    ],
    open: 'Open FlowPilot',
    made: 'Next.js, React, TypeScript and PostgreSQL. Built with the help of AI tools, with 150 automated tests.',
  },
  services: {
    title: 'What I can do for your business',
    items: [
      { title: 'Your website', body: 'A clear site in English and Spanish that looks right on a phone, with buttons to call or write to you.', link: 'See example websites', href: '/websites/' },
      { title: 'A system for your customers', body: 'A link where they leave their details, a notice when they arrive, and a list of who is still waiting for a call.', link: 'Get to know FlowPilot', href: FLOWPILOT_URL },
      { title: 'Something made for you', body: 'Tell me which task you repeat every day. We look together at whether it can run by itself and what it would cost.', link: 'Tell me your idea', href: '#contact' },
    ],
  },
  process: {
    title: 'How I work',
    steps: [
      { title: 'We talk', body: 'You tell me what you need and what takes most of your time.' },
      { title: 'I show you an example', body: 'You see how it would look before deciding, with the name of your business.' },
      { title: 'I build it', body: 'I tell you about each step and you change what you do not like.' },
      { title: 'We publish it', body: 'We try it together on your phone and it stays working on the internet.' },
    ],
  },
  about: {
    title: 'About me',
    body: [
      'I taught myself to program. Maahcodev is my work: useful things for small businesses, explained without strange words.',
      'I use artificial intelligence tools to move faster, and I check every change with tests before publishing it.',
    ],
    toolsTitle: 'What I work with',
  },
  tools: es.tools,
  contact: {
    title: 'What does your business need?',
    intro: 'Write to me and I will answer by e-mail or phone.',
    name: 'Your name',
    email: 'Your e-mail',
    phone: 'Your phone (optional)',
    type: 'What you need',
    types: ['A website', 'A system for my customers', 'Something made for me', 'I am hiring a developer'],
    message: 'Tell me a little',
    send: 'Send message',
    sending: 'Sending',
    sent: 'Message sent. I will answer soon.',
    failed: 'It was not sent. Check your internet or write to maahcodev@gmail.com.',
    privacy: 'I use your details only to answer you.',
    direct: 'You can also find me here',
  },
  cv: {
    title: 'Résumé',
    role: 'Web developer',
    place: 'Miami, Florida',
    summary: 'Self-taught web developer. I build websites in English and Spanish and systems for service businesses, from the idea until they are published. I work with the help of AI tools and with automated tests.',
    projectTitle: 'Main project',
    project: 'A system in Spanish and English that helps service businesses stop losing customers: public form, e-mail notices, customer list and permissions. Each business sees only its own data.',
    toolsTitle: 'Tools',
    languagesTitle: 'Languages',
    languages: 'Spanish',
    print: 'Print or save as PDF',
    close: 'Close',
  },
  footer: 'Made in Miami by Marcos Alvarez',
  top: 'Back to top',
};

export const CONTENT: Record<Language, Content> = { es, en };
