import type { Metadata, Viewport } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "FailureLens AI | Business Failure Intelligence | Brajesh Kumar",
  description: "Evidence-driven business failure analysis with financial signals, AI research agents and source-linked reports. Maintained by Brajesh Kumar.",
  authors: [{ name: "Brajesh Kumar", url: "https://brajesh31.com" }],
  robots: { index: false, follow: false },
};

export const viewport: Viewport = { themeColor: "#14243a" };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        {children}
        <footer className="maintainer-footer print-hidden">
          <p>FailureLens AI © 2026 · Evidence-Driven Business Failure Intelligence</p>
          <p>Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev.</p>
          <nav aria-label="Maintainer profiles">
            <a href="https://github.com/brajesh31-dev">GitHub</a>
            <a href="https://brajesh31.com">Portfolio</a>
            <a href="https://www.linkedin.com/in/brajesh-kumar-9b58651a8">LinkedIn</a>
            <a href="https://x.com/lord_Brajesh">X</a>
            <a href="https://www.youtube.com/@lifebetweencommit">YouTube</a>
          </nav>
        </footer>
      </body>
    </html>
  );
}
