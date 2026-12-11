select
    combustivel,
    estado,
    cast(preco as double) as preco
from read_parquet(
    '../data/curated/exemplo_precos/*/*.parquet',
    hive_partitioning = true
)