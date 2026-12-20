# 📌 PUNTO DE REANUDACIÓN — ESCUDO CIUDADANO
* **Estado certificado (20/12/2026):** **CERTIFICACIÓN APROBADA (0 riesgos críticos / 0 riesgos altos)** en los 4 perímetros:
  1. **PC Ubuntu + GitHub:** Llave SSH `Ed25519` cifrada con frase de paso AES-256, firma de commits `Verified` y cortafuegos `UFW` activo (`deny incoming`, puerto `8621` P2P/AceStream y Docker/WARP operativos).
  2. **CI/CD Supply Chain:** GitHub Actions fijado por hashes SHA-256 inmutables + `concurrency:` activo.
  3. **Motor de Datos SRE:** Escritura atómica (`os.replace`), auto-sanación, doble respaldo rotativo (`bak1`/`bak2`), límite de 250 ítems y cero registros `0001-01-01`.
  4. **Frontend & PWA (`v17`):** CSP estricta, escudo anti-XSS (`escHtml` + `urlSegura`), buscador sin tildes, honeypot + rate-limit de 60s en Buzón y SW `Stale-While-Revalidate` con validación JSON.
* **Próxima tarea:** Diseño y despliegue de los sub-botones de **Miranda** (Biblioteca, Cultura, Cine, Bandos) tras revisar sus enlaces reales.
