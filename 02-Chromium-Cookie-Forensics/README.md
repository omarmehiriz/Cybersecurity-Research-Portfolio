# Cookie policy research

Evaluación offline de atributos Secure, HttpOnly y SameSite sobre registros ficticios. No lee perfiles de navegador ni valores de sesión.

Desde este directorio: `python audit_agent.py | python audit_server.py`.

Resultado esperado: dos registros y un incumplimiento de la política ilustrativa. SameSite=None puede ser legítimo en determinados escenarios; esta política no es un estándar universal. Los atributos no demuestran protección frente a malware local.
