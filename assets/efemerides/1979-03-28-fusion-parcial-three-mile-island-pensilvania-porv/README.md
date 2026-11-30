# Dossier Técnico: Expediente #087 (2027) (2027-03-28)

# LA LUZ QUE ENGAÑÓ: EL ACCIDENTE DE THREE MILE ISLAND

**Instalación:** SEGURIDAD NUCLEAR · FACTOR HUMANO E INTERFAZ
**Disciplina:** Ergonomía de Paneles de Control e Instrumentación Inversa
**Concepto Clave:** LUZ

## 1. Análisis Causal y Contexto del Accidente
El 28 de marzo de 1979, en la central nuclear Three Mile Island (TMI-2) cerca de Harrisburg, Pensilvania, una falla en las bombas de agua de alimentación secundaria provocó la parada automática de la turbina. La válvula de alivio operada por piloto (PORV) se abrió para reducir la presión en el circuito primario, pero al descender la presión, la válvula quedó mecánicamente trabada en posición abierta.

En la sala de control, una luz testigo indicaba que la válvula estaba 'cerrada'. Sin embargo, esa luz solo medía si se había enviado la señal eléctrica al solenoide, no la posición física real del vástago. Creyendo que el sistema estaba presurizado y con exceso de agua, los operadores apagaron manualmente las bombas de inyección de emergencia, perdiendo miles de litros de refrigerante.

Sin enfriamiento, el núcleo se recalentó a más de 2.400 grados Celsius, sufriendo una fusión parcial del 50% del combustible. El accidente paralizó la construcción de reactores en EE. UU. y obligó a la creación del INPO, transformando el diseño de las interfaces hombre-máquina (HMI) para que cada sensor mida el estado físico real y no una señal eléctrica enviada.

## 2. Lecciones Críticas para la Operación
- **Error garrafal de instrumentación: indicar la orden eléctrica enviada en vez del estado físico mecánico del actuador.**
- **Interpretación errónea de parámetros por los operadores debido a alarmas múltiples simultáneas en sala de control.**
- **Desconexión manual no autorizada de sistemas de seguridad de emergencia basados en lecturas ambiguas.**
- **Creación del Instituto de Operaciones de Energía Nuclear (INPO) y análisis ergonómico riguroso de tableros de control.**

## 3. Pregunta de Reflexión Operativa
> *¿Comprueban sus sistemas SCADA o manómetros la posición física real de las válvulas o solo indican si el interruptor fue accionado?*

---
**Fuente Oficial de Investigación:** U.S. President's Commission on the Accident at Three Mile Island (Kemeny Commission Report, 1979) & NRC NUREG-0600
