import type { Metadata } from 'next';
import localFont from 'next/font/local';
import { headers } from 'next/headers';

import { Header } from '@/components/header';

import './globals.css';

// Design system fonts (shared/design: Plus Jakarta Sans for headlines, Inter
// for body). The font files come from the pinned @fontsource-variable npm
// packages (SIL Open Font License), so the build never downloads fonts from
// Google: a failed font download used to break the production build. next/font
// still self-hosts them, so the browser never calls a font CDN either.
const jakarta = localFont({
  src: '../../node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2',
  weight: '200 800',
  style: 'normal',
  variable: '--font-jakarta',
  display: 'swap',
});

const inter = localFont({
  src: '../../node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2',
  weight: '100 900',
  style: 'normal',
  variable: '--font-inter',
  display: 'swap',
});

export const metadata: Metadata = {
  title: 'Tasador SD — Tasación de alquileres en Santo Domingo',
  description:
    'Estime el precio mensual de alquiler de una propiedad en Santo Domingo en segundos, con un modelo de machine learning calibrado por sector.',
};

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  // Reading the request headers opts every route into dynamic rendering,
  // which is what lets Next.js tag its inline scripts with the per-request
  // CSP nonce set in middleware. Without this the pages prerender static
  // (no nonce) and the nonce CSP would block hydration.
  await headers();
  return (
    <html lang="es" className={`${jakarta.variable} ${inter.variable}`}>
      <body>
        <Header />
        <main>{children}</main>
        <footer className="site-footer">
          <div className="container">
            Estimación orientativa, no constituye tasación oficial.
            <br />
            Versión demo entrenada con 500 registros sintéticos calibrados al mercado de
            alquileres de Santo Domingo.
          </div>
        </footer>
      </body>
    </html>
  );
}
