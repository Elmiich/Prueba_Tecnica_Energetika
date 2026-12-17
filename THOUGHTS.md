Debo realizar una prueba técnica en donde tengo 60 minutos para crear una página web que muestre los datos y lecturas de diferentes equipos proporcionados en 2 archivos CSV.

Para empezar reviso cada uno de los archivos que se me entregó, como lo es el enunciado y los CSV con los datos de lectura para poder familiarizarme con los datos a trabajar y poder hacer inspecciones visuales a lo largo del proyecto.

Primero crearé la carpeta raiz y sus subcarpetas frontend, backend y data, esta última contendra los 2 archivos CSV.
Luego creo el archivo AGENTS.md a partir de una plantilla que ajusto a las necesidades de este proyecto y la reviso para comprobar que todo este correcto. 
Luego de revisar y terminar de corregir el archivo AGENTS.md, procedo a redactar el primer prompt, en el cual le detallo el contexto para esta conversación, indicandole los archivos claves que debe revisar a detalle, la metódología de trabajo, las primeras tareas de revisión para contextualizar los datos y un procesado de los datos pidiendo que genere un resumen para comprobar si capto bien el contexto. Adicionalmente le añado reglas para la conversación a modo de guarda raíles.

Luego de revisar su resumen, proposiciones y "dudas" aprovecho para pulir y detallar las ambiguedades, como en este caso que por tener 2 instalaciones de python (porque Microsoft Store genera otra instalación) me confundí en la versión que tenía como intérprete en el entorno donde programo. También decido o reafirmo decisiones técnicas como en el caso de nombres duplicados, eventos abiertos,la presición númerica o la arquitectura.
Aprovecho para definirle mi plan de testing en donde me interesan 2 puntos: Validar las reglas de negocio con casos borde y happy road. Y otro test con los datos del CSV para comprobar las lecturas y los casos reales.

Reviso lo que genera y me centro rapidamente en los contratos JSON que propone de los 3 endpoints y los casos que genero para los tests.
Al revsisar todo, ver que coincide, tiene sentido y cumnple con los requisitos solicitados, ya por fin empiezo con la creación del código, dando luz verde para el primer incremento del proyecto.
Sucesivamente voy revisando y validando los avances e integraciones que genera el agente a lo largo de los incrementos y cersorandome que ejecute los tests y los pase sin problemas.

Una vez completados los 6 incrementos, procedo a volver a revisar todo lo generado y testeado, para luego hacer la validacion y pruebas manuales.

Finalmente corrigo el archivo NOTAS.md y procedo a exportar el chat y crear un repositorio público con el proyecto.