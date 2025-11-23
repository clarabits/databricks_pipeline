@dlt.table(
    name = "camada_bronze"
)
def criar_tabela():
    df = (spark.read.format("csv")
          .option("header", "true")
          .option("encoding", "latin1")
          .load("/Volumes/workspace/public/volume/bi.csv"))

    return df