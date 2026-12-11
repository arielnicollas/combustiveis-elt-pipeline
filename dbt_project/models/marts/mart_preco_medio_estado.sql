select
    estado,
    combustivel,
    round(avg(preco), 2) as preco_medio,
    count(*) as qtd_registros
from {{ ref('stg_precos_exemplo') }}
group by estado, combustivel