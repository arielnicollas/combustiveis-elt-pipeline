#  Combustíveis ELT Pipeline

> Pipeline de dados ponta a ponta (GCP + PySpark + dbt + Airflow) com dados de preços
> de combustíveis (ANP) e indicadores econômicos (Banco Central).

 **Status:** em desenvolvimento

## 🎯 Objetivo
Responder: como o preço dos combustíveis varia por estado e bandeira, e qual a relação
com câmbio e inflação?

## Arquitetura
_(diagrama em breve)_

## 🧰 Stack (100% local, custo zero)
Python · PySpark · DuckDB · dbt · Docker · (Airflow e GitHub Actions nas próximas fases)

## 💡 Decisão de projeto
O projeto roda inteiro na máquina, sem conta de nuvem e sem custo.
A migração para BigQuery está prevista apenas como target adicional do dbt.

## 🗺️ Roadmap
- [x] Fase 0: Preparação
- [x] Fase 1: Ingestão
- [ ] Fase 2: Processamento com PySpark
- [ ] Fase 3: Warehouse no BigQuery
- [ ] Fase 4: Transformação com dbt
- [ ] Fase 5: Orquestração com Airflow
- [ ] Fase 6: CI/CD
- [ ] Fase 7: Dashboard e assistente de IA

## Autor
Ariel Nicollas · [LinkedIn](https://www.linkedin.com/in/ariel-nicollas/)