# Dossier Técnico: Expediente #168 (2027) (2027-06-17)

# GAS EN LA ANTORCHA: LA EXPLOSIÓN DE PEMBROKE

**Instalación:** GESTIÓN DE SEGURIDAD DE PROCESOS · REDES DE ALIVIO
**Disciplina:** Integridad de Sistemas de Alivio y Antorchas (Flare Systems)
**Concepto Clave:** ANTORCHA

## 1. Análisis Causal y Contexto del Accidente
La mañana del 17 de junio de 1994, en la refinería Texaco en Pembroke, Gales, una perturbación operativa en la unidad de craqueo catalítico provocó la apertura de una válvula de control de condensado hacia el sistema de antorcha. La válvula quedó mecánicamente trabada en posición abierta al 100%, pero en la sala de control el indicador de posición mostraba erróneamente que estaba cerrada.

Durante horas se bombearon toneladas de hidrocarburos líquidos ligeros directamente a los cabezales de alivio de gas. El tambor de antorcha (knock-out drum) se sobrellenó por completo; el líquido invadió la línea de gas de 30 pulgadas, reventándola por sobrepresión hidrostática.

Una gigantesca nube de vapor inflamable cubrió la planta y detonó con la fuerza de varias toneladas de explosivo, hiriendo a 26 trabajadores y desatando un incendio que ardió durante días. La investigación del Health and Safety Executive (HSE) del Reino Unido sentó jurisprudencia sobre el diseño de sistemas de antorchas: forzó la colocación de sensores de nivel independientes con alarmas sonoras de alto nivel y la separación física entre sistemas de control de proceso y sistemas instrumentados de seguridad (SIS).

## 2. Lecciones Críticas para la Operación
- **Falsa lectura de posición de válvulas de control en sistemas SCADA que induce a error a los operadores de sala.**
- **Sobrellenado de tambores de antorcha (knock-out drums) que no están diseñados para contener fases líquidas continuas.**
- **Falta de alarmas de nivel alto independientes (SIL-rated) con acción de corte automático de emergencia.**
- **Obligatoriedad de mantener la integridad de los cabezales de antorcha como la última barrera de seguridad de una planta química.**

## 3. Pregunta de Reflexión Operativa
> *¿Cuenta el tambor de condensados de su antorcha con sensores de nivel redundantes que disparen la parada de emergencia si se acumula líquido?*

---
**Fuente Oficial de Investigación:** UK Health and Safety Executive (HSE Report: The Chemical Plant Explosion at the Texaco Refinery, Pembroke, 1994)
