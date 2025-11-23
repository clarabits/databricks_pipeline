from pyspark.sql.functions import when, col

@dlt.table(
    name = "camada_prata",
)
def criar_tabela():
    bronze = dlt.read("camada_bronze")

    df = bronze.dropDuplicates()
 
    df = df.withColumn(
        "gender",
        when(col("gender").isin(["M", "male"]), "Male")
        .when(col("gender").isin(["F", "female"]), "Female")
        .otherwise(col("gender"))
    )

    df = df.withColumn(
        "prevEducation",
        when(
            col("prevEducation").isin(["diploma", "DIPLOMA", "Diplomaaa"]),
            "Diploma"
        )
        .when(
            col("prevEducation") == "Barrrchelors",
            "Bachelors"
        )
        .when(
            col("prevEducation") == "HighSchool",
            "High School"
        )
        .otherwise(col("prevEducation"))
    )

    return df
