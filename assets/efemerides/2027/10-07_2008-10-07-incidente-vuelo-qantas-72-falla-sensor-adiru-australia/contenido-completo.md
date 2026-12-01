# Dossier Técnico: Expediente #280 (2027) (2027-10-07)

# PICOS EN EL ALGORITMO: EL VUELO QANTAS 72

**Instalación:** AUTOMATIZACIÓN CRÍTICA · SOFTWARE Y SENSORES
**Disciplina:** Integridad de Software, Validación de Sensores y Sistemas Ciberfísicos
**Concepto Clave:** ALGORITMO

## 1. Análisis Causal y Contexto del Accidente
El 7 de octubre de 2008, el vuelo 72 de Qantas, un Airbus A330 con 315 ocupantes sobre Australia, sufrió dos picados violentos e involuntarios a 37.000 pies que lanzaron contra el techo a pasajeros sin cinturón, dejando 119 heridos antes de lograr un aterrizaje de emergencia exitoso en Learmonth.

La investigación de la ATSB descubrió que una de las tres unidades de datos ADIRU emitió picos corruptos imposibles de ángulo de ataque. Una falla sutil en el algoritmo de votación permitió que dos picos consecutivos engañaran al filtro y activaran la protección anti-pérdida.

El incidente obligó a rediseñar el software de filtrado de datos en toda la flota global de Airbus A330/A340 y demostró a la ingeniería de automatización que la triple redundancia de hardware falla si el software no valida la plausibilidad física de las señales.

## 2. Factores Contribuyentes y Lecciones HSE
- Corrupción electrónica intermitente en una unidad inercial ADIRU generando valores físicamente imposibles.
- Vulnerabilidad en el algoritmo de filtrado temporal que permitió a un sensor fallido dominar un sistema redundante.
- Lesiones graves concentradas en ocupantes que circulaban o descansaban sin el cinturón de seguridad abrochado.
- Validación estricta de coherencia física en software de control automático y actualización global de aviónica.

## 3. Reflexión Operativa
> "¿Validan los sistemas automatizados de su planta la coherencia física de los sensores antes de ejecutar acciones bruscas?"

## 4. Guion Técnico Calibrado (Kokoro Audio)
El 7 de octubre de 2008, el vuelo 72 de Qantas, un moderno birreactor Airbus A330-300 con trescientas quince personas a bordo que volaba en crucero tranquilo a treinta y siete mil pies desde Singapur hacia Perth, Australia, sufrió súbitamente uno de los incidentes más aterradores de falla de software e ingeniería de sensores en la historia de la aviación digital. Sin ninguna advertencia meteorológica ni maniobra de los pilotos, el piloto automático se desconectó de golpe y la aeronave inició un picado violento e incontrolado hacia abajo con una aceleración negativa extrema que arrojó contra el techo de la cabina a decenas de pasajeros y tripulantes que no llevaban el cinturón abrochado. Apenas tres minutos después de que el capitán Kevin Sullivan lograra nivelar el avión manualmente, el sistema de vuelo por cable repitió una segunda maniobra brusca de picado involuntario, dejando un saldo de ciento diecinueve ocupantes heridos, doce de ellos con fracturas craneales y espinales graves. Demostrando una sangre fría excepcional frente a una cascada confusa de alarmas contradictorias de pérdida y exceso de velocidad simultáneas, la tripulación declaró emergencia Mayday y realizó un aterrizaje perfecto en la remota base aérea militar de Learmonth, salvando las trescientas quince vidas a bordo. La investigación exhaustiva de la Oficina Australiana de Seguridad en el Transporte, ATSB, descubrió una falla algorítmica oculta sumamente sutil en la arquitectura informática del avión. Una de las tres unidades de referencia inercial y datos de aire, conocidas como ADIRU, sufrió una corrupción electrónica intermitente que envió picos de datos falsos imposibles al computador primario de control de vuelo, indicando que la nariz del avión apuntaba más de cincuenta grados hacia arriba. Aunque el software contaba con algoritmos de votación entre tres sensores para filtrar valores erróneos, un fallo en la lógica de tiempo de muestreo permitió que dos picos corruptos consecutivos engañaran al filtro, activando la protección automática anti-pérdida que empujó el avión violentamente hacia abajo. El incidente de Qantas 72 marcó un hito en la seguridad de sistemas ciberfísicos y automatización industrial: obligó a rediseñar los algoritmos de filtrado de sensores en toda la flota global de Airbus A330 y A340, consagró la regla de llevar siempre el cinturón abrochado en vuelo y demostró que incluso sistemas con triple redundancia pueden fallar si el software no valida la coherencia física de los datos.

## 5. Referencia Oficial
Australian Transport Safety Bureau (ATSB Transport Safety Report AO-2008-070, In-flight Upset Qantas Flight 72, A330-303)
