Solución prueba

## Lenguaje y bibliotecas usadas

Python 3.12.12
SQLAlchemy
cryptography 
pymysql 
pandas
openpyxl
python-dotenv

## Estrategia de implementación

Para la implementación se utilizó una base de datos MySQL dockerizada, en la cual se mapearon los 6 archivos a tablas de la base de datos de esta forma se consiguió correr todos los scripts de SQL directamente en el motor de base de datos.


## Pasos para ejecutar la prueba

A continuación se detalla el procedimiento completo para configurar el entorno y ejecutar la solución, desde la preparación de la base de datos con Docker hasta la obtención de los resultados.

### Requisitos previos

- **Docker** instalado y en funcionamiento (versión 20.10 o superior).
- **Python 3.12.12** instalado en el sistema (recomendado usar `pyenv` o el instalador oficial).
- **Git** para clonar el repositorio (opcional, si se parte del código fuente).

### 1. Configuración de la base de datos con Docker

Primero, se debe crear una red Docker para la comunicación entre contenedores (aunque en este caso solo usaremos un contenedor, es una buena práctica) y un volumen persistente para los datos de MySQL.

# Crear la red Docker (si no existe)
docker network create mi-red


# Crear un volumen Docker(si no existe)
docker volume create mysql_data


# Descargar la última imagen de MySQL (opcional, si no se tiene)
docker pull mysql:latest

# Levantar el contenedor
docker run -d --name mysql-db \
  --network mi-red \
  -e MYSQL_ROOT_PASSWORD=root123 \
  -e MYSQL_DATABASE=db-test \
  -e MYSQL_USER=usuario \
  -e MYSQL_PASSWORD=usuario123 \
  -p 3306:3306 \
  -v mysql_data:/var/lib/mysql \
     mysql:latest
Una vez ejecutado, la base de datos estará accesible en localhost:3306 con las credenciales especificadas.
para validar que el contenedor está corriendo ejecuta el comando: docker ps

## 2. Preparación del entorno Python.
Se recomienda utilizar un entorno virtual para aislar las dependencias. Asegúrese de tener Python 3.12.12 instalado.
# Clonar el repositorio (si no se tiene localmente)

git clone <URL_DEL_REPOSITORIO>
cd <NOMBRE_DEL_REPOSITORIO>

# Crear un entorno virtual
python3.12 -m venv entorno-test

# Activar el entorno virtual (Linux/macOS)
source entorno-test/bin/activate

# En Windows (PowerShell)
.\entorno-test\Scripts\Activate.ps1

## 3. Instalación de dependencias
El archivo requirements.txt contiene las librerías necesarias. Instalarlas con pip:
pip install --upgrade pip
pip install -r requirements.txt
las dependencias en el archivo requirements.txt son los siguientes:
SQLAlchemy==2.0.29 – ORM y motor de base de datos.
cryptography==42.0.5 – Soporte para conexiones seguras.
pymysql==1.1.0 – Driver MySQL para Python.
pandas==2.2.2 – Manipulación de datos y exportación.
openpyxl==3.1.2 – Escritura de archivos Excel.
python-dotenv==1.0.1 – Manejo de variables de entorno (opcional).

##  Estructura de archivos
prueba/
├── data/
│   ├── Asignacion.xlsx
│   ├── Demograficos.xlsx
│   ├── PAGOS_AFPNET.xlsx
│   ├── sabana_final.csv
│   ├── DATOS_ADICIONALES_REP_LEGAL_INTELIBPO.xlsx
│   ├── Empresas.csv
│   └── ZONA_GEOGRAFICA_Y_ACTIVIDAD_ECONOMICA.csv
├── src/
│   ├── db_connector.py
│   ├── db_loader.py
│   └── main.py
├── requirements.txt
└── README.md

## 4. Ejecución del script
Con el entorno virtual activado y la base de datos en funcionamiento, ejecuta el script principal:
bash
cd src 
python main.py
El script realizará las siguientes acciones:
Conectarse a la base de datos MySQL.
Crear las tablas a partir de los archivos ubicados en la carpeta data (cargando los datos).
Ejecutar las consultas de transformación y cruce (creando tablas temporales).
Generar la tabla final sabana_final.
Mostrar los primeros registros en consola.
Exportar el resultado completo a ../data/sabana_final_resultado.xlsx

##  Resultados esperados
Al finalizar, en la carpeta data/ encontrará un  archivo llamado sabana_final_resultado.xlsx con el resultado de 500 filas y 31 columnas, cumpliendo con la estructura solicitada.

Notas adicionales
Si se desea cambiar las credenciales de la base de datos, modifica la cadena de conexión en db_connector.py (o utiliza un archivo .env con python-dotenv).
Para detener el contenedor MySQL una vez finalizado: docker stop mysql-db.
Para reiniciarlo más tarde: docker start mysql-db.

## Análisis y Retrospectiva
seleccione Python como el lenguaje para llevar a cabo la realización porque es un lenguaje muy maduro para el tratamiento de data a través de pandas, con una comunidad muy grande que soporta estas tecnologías y en adición cuentan con muy buena bibliografía para aprender y repasar los conceptos inherente al manejo de data y/o análisis de datos. Por otro lado, seleccione docker como herramienta de contenerización para la base de datos porque es fácilmente reproducible e independiente del sistema operativo permitiendo en pocos minutos tener una base de datos lista para el ejercicio.

con respecto a la lógica de cruces segui las indicaciones del documento PasoXPaso.pdf la cual añadi la creacion de una tabla temporal que conservaria el resultado de los cruces y la agregación especial con la creacion de las columnas solicitadas en dicho documento, para manejar los valores nulls de creacion de la columna MONTO_PAGO_ACUMULADO utilice la funcion COALESCE de mysql la cual recibe dos argumentos siendo el segun un valor que reemplazará el valor de la columna en caso de NUll.

el mayor reto que encontré fue a nivel lógico ya que el documento PasoXPaso.pdf menciona que en el archivo Asignacion se encuentran las dos columnas FECHA_CORTE y FECHA_VENCIMIENTO las cuales son útiles para calcular los DIAS_MORA_ACTUAL, sin embargo dichas columnas no se encuentran en el archivo Asignacion, por tanto, tomé la decisión de basarme en el archivo PAGOS_AFPNET.xlsx para calcular los días de mora basandome en la columna Devengue y la columna Fecha de Pago y teniendo en cuenta que la fecha de vencimiento es un mes a partir de la fecha de Devengue pude sacar la resta para calcular los dias de mora.

Si tuviera que empezar de nuevo intentará normalizar las tablas con columnas repetidas, intentaría obtener más información de las columnas que no se presentan en los archivos los cuales fueron afirmados por el documento de guía, o obtener más información del contexto de la data para sacar mejores deducciones al respecto del correcto tratamiento.