from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, DoubleType

# 1. A SparkSession é a "porta de entrada" para tudo no Spark
spark = (
    SparkSession.builder
    .appName("hello-spark")
    .master("local[*]")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("WARN")

# 2. Schema explícito: dizemos o tipo de cada coluna, em vez de deixar o Spark adivinhar
schema = StructType([
    StructField("combustivel", StringType(), False),
    StructField("estado", StringType(), False),
    StructField("preco", DoubleType(), False),
])

dados = [
    ("Gasolina", "SP", 6.19),
    ("Gasolina", "SP", 6.29),
    ("Gasolina", "MG", 6.45),
    ("Etanol", "SP", 4.19),
    ("Etanol", "MG", 4.39),
    ("Diesel", "MG", 6.05),
]

df = spark.createDataFrame(dados, schema)
df.printSchema()
df.show()

# 3. Transformação (só o plano) + ação (show executa de verdade)
media = df.groupBy("estado").agg(F.round(F.avg("preco"), 2).alias("preco_medio"))
media.show()

# 4. Gravar em Parquet, dividido em pastas por estado
df.write.mode("overwrite").partitionBy("estado").parquet("data/curated/exemplo_precos")

# 5. Ler de volta, para provar que ficou salvo
lido = spark.read.parquet("data/curated/exemplo_precos")
print("Linhas lidas:", lido.count())
lido.show()

spark.stop()