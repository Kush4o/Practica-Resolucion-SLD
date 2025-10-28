# Equipo de leyes - Resolución SLD en Python

## Base de Conocimiento

Para la demostración, se han seleccionado un subconjunto de reglas y hechos relacionados con los tramites seleccionados.

### Hechos:

* Manuel es ciudadano
* Mario es ciudadano
* Pancracio es ciudadano
* Manuel necesita tramitar su constancia de antecedentes penales
* Mario necesita tramitar su acta de matrimonio
* Pancracio necesita tramitar su acta de defunción
* Tramitar la constancia de antedecentes penales tiene un precio $272.91
* Tramitar el acta de matrimonio tiene un precio $476.00
* Tramitar el acta de defuncion tiene un precio de $244.00


### Reglas (Cláusulas de Horn):

Permiten al sistema inferir nuevo conocimiento a partir de los hechos.

1. **Tramite de la constancia de antecedentes penales:**
- Si se va a solicitar una constancia de antecedentes penales, entonces se debe llevar una identificación oficial vigente (credencial de elector, pasaporte mexicano, licencia de conducir del Estado de Baja California, cartilla del servicio militar nacional liberada, cédula profesional con foto, título profesional)
- Si se va a solicitar una constancia de antecedentes penales, entonces se debe realizar el pago de derechos.
- Si se va a solicitar una constancia de antecedentes penales, entonces se debe realizar un pago de $272.91 mxn.


2. **Tramite del acta de matrimonio:**
- Si se solicita el acta de matrimonio en línea, entonces se debe iniciar sesión en la plataforma y proporcionar los datos básicos requeridos.
- Si se solicita el acta de matrimonio de forma física, entonces se debe acudir al Registro Civil donde se realizó el matrimonio.
- Si los datos proporcionados están completos y se realizó el pago correspondiente, entonces se entregará una copia certificada del acta de matrimonio.
- Si el solicitante no recuerda el número de acta, entonces puede buscarla mediante los nombres de los cónyuges y la fecha del matrimonio.
- Si el matrimonio fue celebrado en Ensenada, entonces el trámite debe realizarse en el Registro Civil de Ensenada.


3. **Tramite del acta de defunción:** 
- Si se solicita un acta de defunción, entonces se debe presentar el certificado de defunción original.
- Si la defunción ocurrió de manera violenta o accidental, entonces se requiere un oficio emitido por el Ministerio Público.
- Si el declarante presenta los documentos requeridos y los testigos correspondientes, entonces puede realizar el registro de defunción.
- Si la defunción ya fue registrada, entonces se puede obtener el acta de defunción en formato físico.
- Si el acta de defunción ya fue expedida, entonces se podrán solicitar copias certificadas adicionales realizando el pago correspondiente.