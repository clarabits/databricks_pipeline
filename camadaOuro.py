from pyspark.sql.functions import monotonically_increasing_id, when, col

@dlt.table(
    name = "dim_local"
)
def criar_dimLocal():
    prata = dlt.read("camada_prata")

    df_local = (prata
        .select("country")
        .distinct()
        .withColumn("pk_local", monotonically_increasing_id())
    )

    return df_local

@dlt.table(
    name = "dim_perfil"
)
def criar_dimPerfil():
    prata = dlt.read("camada_prata")

    df_perfil = (prata
        .select("gender", "Age")
        .withColumn(
            "faixa_etaria",
            when(col("Age") <= 25, "Jovem")
            .when((col("Age") > 25) & (col("Age") <= 40), "Adulto")
            .when((col("Age") > 40) & (col("Age") <= 60), "Meia idade")
            .otherwise("Idoso")
        )
        .select("gender", "faixa_etaria")
        .distinct()
        .withColumn("pk_perfil", monotonically_increasing_id())
    )

    return df_perfil

@dlt.table(
    name = "tabela_fato"
)
def criar_tabelaFato():
    prata = dlt.read("camada_prata")
    dimLocal = dlt.read("dim_local")
    dimPerfil = dlt.read("dim_perfil")

    df_fato = (
        prata.alias("s")
        .join(dimLocal.alias("l"), col("s.country") == col("l.country"))
        .join(
            dimPerfil.alias("p"),
            (col("s.gender") == col("p.gender")) &
            (col("s.Age").between(0, 25) & (col("p.faixa_etaria") == "Jovem") |
             col("s.Age").between(26, 40) & (col("p.faixa_etaria") == "Adulto") |
             col("s.Age").between(41, 60) & (col("p.faixa_etaria") == "Meia idade") |
             (col("s.Age") > 60) & (col("p.faixa_etaria") == "Idoso"))
        )
        .select(
            col("l.pk_local"),
            col("p.pk_perfil"),
            col("s.STUDYhours").alias("numHoras")
        )
    )

    return df_fato