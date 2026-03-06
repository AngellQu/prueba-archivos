from db_loader import load_csv_to_sql, load_xlsx_to_sql, execute_query, execute_query_to_dataframe

archivos_xlsx= [
        ('../data/Asignacion.xlsx', 'Asignacion'),
        ('../data/Demograficos.xlsx', 'Demograficos'),
        ('../data/PAGOS_AFPNET.xlsx', 'PAGOS_AFPNET'),
        ('../data/DATOS_ADICIONALES_REP_LEGAL_INTELIBPO.xlsx', 'DATOS_ADICIONALES_REP_LEGAL_INTELIBPO')
    ]

archivos_csv= [
        ('../data/Empresas.csv', 'Empresas'),
        ('../data/ZONA_GEOGRAFICA_Y_ACTIVIDAD_ECONOMICA.csv', 'ZONA_GEOGRAFICA_Y_ACTIVIDAD_ECONOMICA'),
    ]

query_cruces_transformacion="""
CREATE TEMPORARY TABLE sabana_base AS
SELECT
    a.*,
    d.`Razon Social` AS Demograficos_RazonSocial,
    d.`Asignado` AS Demograficos_Asignado,
    d.`Fecha Actualización`,
    d.`Direccion_Ubigeo`,
    d.`Direccion_Tipo_Via`,
    d.`Direccion_Calle`,
    d.`Direccion_Numero`,
    d.`DIRECCION_INTERIOR`,
    d.`DIRECCION_KILOMETRO`,
    d.`DIRECCION_DEPARTAMENTO`,
    d.`DIRECCION_MANZANA`,
    d.`DIRECCION_LOTE`,
    d.`DIRECCION_TIPO_LOCALIDAD`,
    d.`Direccion_Urbanizacion`,
    d.`DIRECCION_REFERENCIA`,
    d.`Direccion Departamento`,
    d.`Direccion Provincia`,
    d.`Direccion Distrito`,
    d.`CELULAR_EMPRESA`,
    d.`PREFIJO_EMPRESA`,
    d.`Telefono_Empresa`,
    d.`Rpte. Legal Tipo Doc.`,
    d.`Rpte. Legal Num. Doc.`,
    d.`REPRESENTANTE LEGAL`,
    d.`Rpte. Legal Celular`,
    d.`Rpte. Pre_fijo Telefono`,
    d.`Rpte. Legal Telefono`,
    d.`Rpte. Legal Correo`,
    d.`Rpte. Legal Cargo`,
    d.`Adm. Tipo Doc.`,
    d.`Adm. Num. Doc.`,
    d.`ADMINISTRADOR`,
    d.`Adm. Celular`,
    d.`Adm_pre_fijo Telefono`,
    d.`Adm. Telefono`,
    d.`Adm. Correo`,
    d.`Contacto_tipo_Doc` AS Demograficos_contacto_tipo_Doc,
    d.`Contacto_Num_Doc`,
    d.`CONTACTO`,
    d.`Contacto_Celular`,
    d.`Contacto_pre_fijo_Telefono`,
    d.`Contacto_Telefono` AS Demograficos_contacto_telefono,
    d.`Contacto_Correo` AS Demograficos_Contacto_Correo,
    d.`Contacto_Cargo`,
    e.`RAZON SOCIAL`,
    e.NAME_SOUND,
    e.sadsad,
    da.tercero,
    da.Razon_Social AS RepLegal_RazonSocial,
    da.REP_LEGAL_TIPO_REPRESENTANTE,
    da.REP_NOMBRE_COMPLETO,
    da.REP_TIPO_DOC,
    da.REP_DOC,
    da.REP_CORREO,
    da.REP_TELEFONO,
    da.REP_PUESTO,
    da.REP_TELF_PRIMA,
    da.REP_CORREO_PRIMA,
    da.REP_TELF_BCP,
    da.REP_CORREO_BCP,
    da.CONSENTIMIENTO_PRIMA_REPRESENTANTE,
    da.CONSENTIMIENTO_BCP_REPRESENTANTE,
    da.REP_LEGAL_TIPO_ADMINISTRADOR,
    da.ADM_NOMBRE_COMPLETO,
    da.ADM_TIPO_DOC,
    da.ADM_DOC,
    da.ADM_CORREO,
    da.ADM_TELEFONO,
    da.ADM_PUESTO,
    da.ADM_TELF_PRIMA,
    da.ADM_CORREO_PRIMA,
    da.ADM_TELF_BCP,
    da.ADM_CORREO_BCP,
    da.CONSENTIMIENTO_PRIMA_ADMINISTRADOR,
    da.CONSENTIMIENTO_BCP_ADMINISTRADOR,
    da.REP_LEGAL_TIPO_CONTACTO,
    da.CONTACTO_NOMBRE_COMPLETO,
    da.CONTACTO_TIPO_DOC,
    da.CONTACTO_DOC,
    da.CONTACTO_CORREO,
    da.CONTACTO_TELEFONO,
    da.CONTACTO_PUESTO,
    da.CONTACTO_TELF_PRIMA,
    da.CONTACTO_CORREO_PRIMA,
    da.CONTACTO_TELF_BCP,
    da.CONTACTO_CORREO_BCP,
    da.CONSENTIMIENTO_PRIMA_CONTACTO,
    da.CONSENTIMIENTO_BCP_CONTACTO,
    z.RAZON_SOCIAL AS Zona_RazonSocial,
    z.TERCEROS,
    z.COD_CIIU,
    z.ZONA,
    z.PAIS,
    z.SEGMENTO,
    z.RUBRO,
    COALESCE(p.MONTO_PAGO_ACUMULADO, 0) AS MONTO_PAGO_ACUMULADO,
    COALESCE(p.DIAS_MORA_ACTUAL, 0) AS DIAS_MORA_ACTUAL,
    p.FECHA_CORTE,
    p.FECHA_VENCIMIENTO,
    CASE
        WHEN  COALESCE(p.MONTO_PAGO_ACUMULADO, 0) > 0 AND COALESCE(p.DIAS_MORA_ACTUAL, 0) <= 30 THEN 'AL DIA'
        WHEN  COALESCE(p.MONTO_PAGO_ACUMULADO, 0) = 0 OR  COALESCE(p.DIAS_MORA_ACTUAL, 0) > 30 THEN 'EN MORA'
        ELSE 'REVISION'
    END AS ESTADO_OBLIGACION
FROM Asignacion AS a
LEFT JOIN Demograficos AS d USING(RUC)
LEFT JOIN Empresas AS e USING(RUC)
LEFT JOIN DATOS_ADICIONALES_REP_LEGAL_INTELIBPO AS da USING(RUC)
LEFT JOIN ZONA_GEOGRAFICA_Y_ACTIVIDAD_ECONOMICA AS z USING(RUC)
LEFT JOIN (
    SELECT 
        RUC,
        SUM(Total) AS MONTO_PAGO_ACUMULADO,
        MAX(DATEDIFF(`Fecha de Pago`, LAST_DAY(DATE(CONCAT(Devengue, '-01'))))) AS DIAS_MORA_ACTUAL,
        MAX(`Fecha de Pago`) AS FECHA_CORTE,
        MAX(LAST_DAY(DATE(CONCAT(Devengue, '-01')))) AS FECHA_VENCIMIENTO
    FROM PAGOS_AFPNET
    GROUP BY RUC
) AS p ON a.RUC = p.RUC"""

query_sabana_final = """
CREATE TEMPORARY TABLE sabana_final AS
SELECT 
    RUC AS NUMERO_IDENTIFICACION,
    CONCAT('OBLIGACION_', RUC) AS OBLIGACION,
    DIAS_MORA_ACTUAL,
    MONTO_PAGO_ACUMULADO AS MONTO_PAGO_ACUMULADO,
    ESTADO_OBLIGACION,
    FECHA_CORTE,
    FECHA_VENCIMIENTO,
    RAZON_SOCIAL AS NOMBRE_CLIENTE,
    `Total general` AS SALDO_TOTAL,
    CARTERA AS TIPO_DEUDA,
    ASIGNADO AS ENCARGADO,
    SEGMENTO AS DESC_SEGMENTO,
    ZONA AS DES_REGION,
    CELULAR_EMPRESA AS TEL_CLIE_1,
    Telefono_Empresa AS TEL_CLIE_2,
    `Rpte. Legal Celular` AS TEL_CLIE_3,
    `Adm. Celular` AS TEL_CLIE_4,
    Contacto_Celular AS TEL_CLIE_5,
    `Rpte. Legal Correo` AS EMAIL_1,
    `Adm. Correo` AS EMAIL_2,
    Contacto_Correo AS EMAIL_3,
    `Direccion Distrito` AS DES_CIUDAD,
    `Direccion Departamento` AS DES_DEPARTAMENTO,
    PAIS,
    NAME_SOUND AS V1,
    `RAZON SOCIAL` AS V2,
    `202505` AS VALOR_OFERTA1,
    `202506` AS VALOR_OFERTA2,
    `202507` AS VALOR_OFERTA3,
    `202508` AS VALOR_OFERTA4,
    `202509` AS VALOR_OFERTA5
FROM sabana_base;"""

def load_all_xlsx(archivos):
 for ruta, nombre in archivos:
  load_xlsx_to_sql(ruta, nombre)

def load_all_csv(archivos):
 for ruta, nombre in archivos:
  load_csv_to_sql(ruta, nombre)
 
if __name__ == "__main__":
  print("INICIANDO PROCESO")
  print("=" * 100)

  print("\n Cargando archivos CSV...")
  load_all_csv(archivos_csv)

  print("\n Cargando archivos Excel...")
  load_all_xlsx(archivos_xlsx)

  execute_query("ALTER TABLE Demograficos CHANGE `Ruc` `RUC` BIGINT;")

  print("\n Creando sabana_base...")
  execute_query(query_cruces_transformacion)

  print("\n Creando sabana_final...")
  execute_query(query_sabana_final)

  print("\n Obteniendo resultados...")
  df_resultado = execute_query_to_dataframe("SELECT * FROM sabana_final")

  print(f"{len(df_resultado)} registros obtenidos")
  print("\n")
  print(df_resultado.head(500))

  df_resultado.to_excel('../data/sabana_final_resultado.xlsx', index=False)
  print("\n Archivo guardado como 'sabana_final_resultado.xlsx' en la carpeta data")