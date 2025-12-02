import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

# Configurações
NUM_LEADS = 2000
DATA_INICIO = datetime(2023, 1, 1)
DATA_FIM = datetime(2023, 12, 31)

np.random.seed(42)
random.seed(42)

print("🚀 Iniciando Geração de Dados V2.0 (Com Churn Explícito)...")

# 1. CRM
canais = ['Google Ads', 'Facebook Ads', 'LinkedIn', 'Orgânico', 'Indicação']
pesos_canais = [0.30, 0.25, 0.15, 0.20, 0.10]
custo_base = {'Google Ads': 15, 'Facebook Ads': 10, 'LinkedIn': 25, 'Orgânico': 0, 'Indicação': 0}

data_leads = []
for i in range(1, NUM_LEADS + 1):
    dias_totais = (DATA_FIM - DATA_INICIO).days
    data_cadastro = DATA_INICIO + timedelta(days=random.randint(0, dias_totais))
    origem = random.choices(canais, weights=pesos_canais, k=1)[0]
    custo = custo_base[origem] * random.uniform(0.8, 1.2) if custo_base[origem] > 0 else 0
    
    score_conversao = random.random()
    convertido = False
    if origem in ['Indicação', 'Orgânico']:
        if score_conversao > 0.7: convertido = True
    else:
        if score_conversao > 0.9: convertido = True

    data_leads.append({
        'id_lead': f'LEAD-{i:04d}',
        'data_cadastro': data_cadastro,
        'origem': origem,
        'custo_aquisicao': round(custo, 2),
        'convertido': convertido
    })

df_crm = pd.DataFrame(data_leads)

# 2. FINANCEIRO
planos = {'Basic': 49.90, 'Pro': 99.90, 'Enterprise': 299.90}
pesos_planos = [0.60, 0.30, 0.10]

transacoes = []
clientes_convertidos = df_crm[df_crm['convertido'] == True].copy()

for index, row in clientes_convertidos.iterrows():
    # CORREÇÃO 1: Usamos o mesmo ID do Lead (sem mudar para CLI)
    id_cliente = row['id_lead'] 
    data_inicio_contrato = row['data_cadastro'] + timedelta(days=random.randint(1, 7))
    
    plano_atual = random.choices(list(planos.keys()), weights=pesos_planos, k=1)[0]
    valor_atual = planos[plano_atual]
    
    data_pagamento = data_inicio_contrato
    ativo = True
    meses_ativo = 0
    
    while data_pagamento <= DATA_FIM and ativo:
        meses_ativo += 1
        
        # Lógica de Churn
        if random.random() < 0.05 and meses_ativo > 1:
            ativo = False
            # CORREÇÃO 2: Registramos o evento de Churn explicitamente
            transacoes.append({
                'id_transacao': f'TRX-{random.randint(100000, 999999)}',
                'id_cliente': id_cliente,
                'data_pagamento': data_pagamento, # Data que cancelou
                'valor': 0, # Não pagou nada
                'plano': plano_atual,
                'tipo_transacao': 'Churn' # Agora existe essa categoria!
            })
            break
            
        transacoes.append({
            'id_transacao': f'TRX-{random.randint(100000, 999999)}',
            'id_cliente': id_cliente,
            'data_pagamento': data_pagamento,
            'valor': valor_atual,
            'plano': plano_atual,
            'tipo_transacao': 'Recorrente' if meses_ativo > 1 else 'Nova Venda'
        })
        
        data_pagamento += relativedelta(months=1)

df_financeiro = pd.DataFrame(transacoes)

# 3. EXPORTAÇÃO
os.makedirs('dados', exist_ok=True)
df_crm.to_csv('dados/crm_leads.csv', index=False)
df_financeiro.to_csv('dados/financeiro_transacoes.csv', index=False)

print("\n🎉 DADOS V2.0 GERADOS COM SUCESSO!")
print("Agora a coluna 'tipo_transacao' contém a palavra 'Churn'.")