# 🧩 Pipeline ETL com Delta Live Tables no Databricks

Este repositório contém a criação de um pipeline ETL utilizando **Databricks** e **Delta Live Tables (DLT)** para ingestão, transformação e organização de dados em um fluxo automatizado, rastreável e confiável.

![Pipeline DAG](assets/graph.png)

---

## 🚀 Objetivo do Projeto

O objetivo deste pipeline é:

- Ingerir dados brutos na camada **Bronze**
- Padronizar, limpar e normalizar dados na camada **Prata**
- Gerar tabelas analíticas (dimensões e fato) na camada **Ouro**
- Utilizar recursos de **orquestração**, **qualidade**, **monitoramento** e **lineage** oferecidos pelo Delta Live Tables

---

## 🏗️ Arquitetura do Pipeline

O pipeline segue o padrão de arquitetura do **Delta Lake**, dividido em três camadas:

### **1. Camada Bronze — Dados Brutos**
Armazena os dados exatamente como recebidos, sem transformações.  
Serve como base confiável para auditoria e reprocessamentos.

### **2. Camada Prata — Dados Tratados**
Realiza:
- Padronização de tipos  
- Tratamento de nulos  
- Limpeza e normalização  
- Estruturação inicial dos dados  

Nesta camada ocorre grande parte das transformações aplicadas pelo DLT.

### **3. Camada Ouro — Dados Analíticos**
Contém tabelas prontas para análises, como:
- **dim_local**
- **dim_perfil**
- **tabela_fato**

Essas tabelas são utilizadas para relatórios, KPIs ou integrações com ferramentas analíticas.

---

## 🛠️ Tecnologias Utilizadas

- **Databricks**
- **Delta Live Tables (DLT)**
- **PySpark**
- **Delta Lake**
- **Notebook Workflows**
- **Arquitetura Bronze / Prata / Ouro**

---
