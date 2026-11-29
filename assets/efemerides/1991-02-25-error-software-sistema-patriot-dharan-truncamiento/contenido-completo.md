# EL SEGUNDO PERDIDO: LA FALLA DEL MISIL PATRIOT EN DHARAN

**Fecha:** 25 FEBRERO
**Expediente:** #056 (2027)
**Tipo de Riesgo:** Software de Seguridad Crítica y Acumulación de Error

## Subtítulo
Truncamiento de punto flotante de 24 bits, desvío de reloj de 0.34 segundos y 28 soldados muertos en Arabia Saudita.

## Descripción de los Hechos
El 25 de febrero de 1991, durante la Guerra del Golfo, una batería de misiles antiaéreos Patriot del ejército estadounidense en Dharan, Arabia Saudita, no logró rastrear ni interceptar un misil Scud enemigo entrante. El misil impactó directamente contra un cuartel militar, cobrando la vida de 28 soldados e hiriendo a cerca de un centenar.

La Oficina de Contabilidad General (GAO) descubrió que la causa fue un error de software en la conversión de tiempo: el reloj interno calculaba el tiempo en décimas de segundo usando un registro de coma flotante de 24 bits. El número 1/10 tiene una expansión binaria infinita; al truncarse a 24 bits, se perdía una fracción infinitesimal de segundo en cada ciclo.

La batería había permanecido encendida de forma continua durante más de 100 horas. Tras ese tiempo acumulado, el reloj del sistema se desfasó en 0.34 segundos. A la velocidad de Mach 5 del misil entrante, 0.34 segundos significaron un error de más de 680 metros en la ventana de cálculo del radar, haciendo que el sistema 'mirara' hacia una porción de cielo vacía y considerara al blanco como una señal falsa.

Este siniestro es el ejemplo por excelencia en ingeniería de software crítico: demostró que los sistemas diseñados para operar de forma intermitente acumulan desviaciones catastróficas cuando se usan en régimen continuo sin reiniciar o corregir la aritmética de redondeo.

## Lecciones Aprendidas Clave
- Acumulación progresiva de errores infinitesimales de truncamiento numérico en bucles de tiempo prolongados.
- Uso continuo de un sistema diseñado originalmente para operar pocas horas y apagarse.
- Falta de coherencia en el código: se corrigió la subrutina de conversión de tiempo en algunas partes del programa, pero no en todas.
- Obligatoriedad de pruebas de estrés temporal y auditorías de aritmética de punto flotante en sistemas embebidos de seguridad.

## Pregunta para el Equipo
> ¿Se verifican en sus sistemas de control automático (PLC o SCADA) los posibles desbordamientos o desvíos de tiempo tras meses de operación ininterrumpida?

**Fuente Técnica:** U.S. General Accounting Office (GAO Report IMTEC-92-26, Patriot Missile Software Problem)
