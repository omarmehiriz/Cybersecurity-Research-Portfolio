# Cybersecurity Research Portfolio

Investigación académica de Omar Mehiriz sobre seguridad de endpoints, sesiones y protección de secretos. Esta rama contiene demostraciones offline con datos sintéticos, no herramientas de acceso remoto ni extracción de secretos.

| Módulo | Objetivo |
| --- | --- |
| [01](01-C2-Payload-Analysis) | Análisis de telemetría sintética de endpoints |
| [02](02-Chromium-Cookie-Forensics) | Evaluación de políticas de cookies ficticias |
| [03](03-Credential-Extraction-Audit) | Clasificación de observaciones de protección |

Python 3.10+; biblioteca estándar. Ejecutar las pruebas con `python -m unittest discover -s tests -v`.

## Alcance y limitaciones
Los resultados sintéticos no demuestran la eficacia de un EDR, el cifrado de Chrome ni la existencia de una vulnerabilidad real. Las hipótesis requieren validación independiente en un entorno autorizado. No publicar secretos ni datos personales.

## Referencias
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Chrome Security](https://security.googleblog.com/)
- [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
