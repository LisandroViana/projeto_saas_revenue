# 📊 Revenue Ops Analytics: SaaS Dashboard

![Dashboard Preview](dashboard/dashboard_screenshot.png)

## 🚀 Sobre o Projeto
Este projeto simula o ambiente de dados de uma empresa SaaS (Software as a Service), focando na resolução de problemas reais de **Engenharia de Dados** (ETL, Modelagem) e **Business Intelligence** (Cálculo de KPIs como CAC, LTV e Churn).

O objetivo foi responder a perguntas práticas de entrevistas de Ciência de Dados, demonstrando domínio técnico em Python e Power BI.

## 🛠️ Tecnologias Utilizadas
- **Python (Pandas/Numpy):** Geração de dados sintéticos e ETL.
- **Power BI:** Modelagem Estrela (Star Schema) e Visualização.
- **DAX:** Cálculo de métricas de negócio avançadas.
- **Power Query:** Tratamento de qualidade de dados e integridade referencial.

## 🧠 Desafios de Negócio Resolvidos

### 1. Modelagem de Dados (Fato vs Dimensão)
**Desafio:** Unir dados de Marketing (Granularidade por Lead) com Financeiro (Granularidade por Transação Recorrente).
**Solução:** 
- Implementação de um **Modelo Estrela (Star Schema)**.
- Criação da tabela dimensão `dCliente` para atuar como filtro único entre as tabelas fato `fMarketing` e `fVendas`.
- Ajuste de cardinalidade (1:*) para garantir a direção correta dos filtros.

### 2. Qualidade de Dados (Data Quality)
**Desafio:** As chaves primárias vinham de sistemas diferentes com prefixos incompatíveis (`LEAD-001` no CRM vs `CLI-001` no ERP), impedindo o cálculo do LTV.
**Solução:** 
- Pipeline de tratamento no **Power Query** para padronização de chaves.
- Verificação de integridade referencial antes da carga no modelo.

### 3. Análise de KPIs (CAC, LTV e MRR)
Desenvolvimento de medidas DAX para monitoramento de saúde financeira:
- **CAC (Custo de Aquisição):** Rastreamento de eficiência por canal de marketing.
- **LTV (Lifetime Value):** Projeção de receita futura baseada no histórico de retenção.
- **Churn Rate:** Monitoramento de cancelamentos para diagnóstico de quedas de receita.

## 📈 Insights Estratégicos
O painel responde à pergunta: *"Por que as vendas caíram?"*
1. **Crescimento Sustentável:** O MRR triplicou ao longo do ano, impulsionado pela adesão ao plano Enterprise.
2. **Alerta de Eficiência:** O canal **LinkedIn** apresentou ROI negativo (CAC > LTV), sugerindo corte de investimento.
3. **Oportunidade:** Canais orgânicos demonstraram a maior eficiência do negócio.

---
*Desenvolvido por [Seu Nome]*