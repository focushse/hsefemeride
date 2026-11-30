# Dossier Técnico: Expediente #056 (2027) (2027-02-25)

# EL SEGUNDO PERDIDO: LA FALLA DEL MISIL PATRIOT EN DHARAN

**Instalación:** INGENIERÍA DE SOFTWARE · SISTEMAS CRÍTICOS
**Disciplina:** Software de Seguridad Crítica y Acumulación de Error
**Concepto Clave:** PERDIDO

## 1. Análisis Causal y Contexto del Accidente
El 25 de febrero de 1991, durante la Guerra del Golfo, una batería de misiles antiaéreos Patriot del ejército estadounidense en Dharan, Arabia Saudita, no logró rastrear ni interceptar un misil Scud enemigo entrante. El misil impactó directamente contra un cuartel militar, cobrando la vida de 28 soldados e hiriendo a cerca de un centenar.

La Oficina de Contabilidad General (GAO) descubrió que la causa fue un error de software en la conversión de tiempo: el reloj interno calculaba el tiempo en décimas de segundo usando un registro de coma flotante de 24 bits. El número 1/10 tiene una expansión binaria infinita; al truncarse a 24 bits, se perdía una fracción infinitesimal de segundo en cada ciclo.

La batería había permanecido encendida de forma continua durante más de 100 horas. Tras ese tiempo acumulado, el reloj del sistema se desfasó en 0.34 segundos. A la velocidad de Mach 5 del misil entrante, 0.34 segundos significaron un error de más de 680 metros en la ventana de cálculo del radar, haciendo que el sistema 'mirara' hacia una porción de cielo vacía y considerara al blanco como una señal falsa.

## 2. Lecciones Críticas para la Operación
- **Acumulación progresiva de errores infinitesimales de truncamiento numérico en bucles de tiempo prolongados.**
- **Uso continuo de un sistema diseñado originalmente para operar pocas horas y apagarse.**
- **Falta de coherencia en el código: se corrigió la subrutina de conversión de tiempo en algunas partes del programa, pero no en todas.**
- **Obligatoriedad de pruebas de estrés temporal y auditorías de aritmética de punto flotante en sistemas embebidos de seguridad.**

## 3. Pregunta de Reflexión Operativa
> *¿Se verifican en sus sistemas de control automático (PLC o SCADA) los posibles desbordamientos o desvíos de tiempo tras meses de operación ininterrumpida?*

---
**Fuente Oficial de Investigación:** U.S. General Accounting Office (GAO Report IMTEC-92-26, Patriot Missile Software Problem)
