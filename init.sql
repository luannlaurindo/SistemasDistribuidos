
CREATE SCHEMA IF NOT EXISTS dw;


CREATE TABLE dw.v_analise_dengue (
    qtd_casos INT DEFAULT 1,
    data_notificacao DATE,
    ano INT,
    uf_notificacao_sigla VARCHAR(2),
    desc_classificacao VARCHAR(100),
    idade_anos INT,
    sexo VARCHAR(1)
);


INSERT INTO dw.v_analise_dengue (
    qtd_casos, 
    data_notificacao, 
    ano, 
    uf_notificacao_sigla, 
    desc_classificacao, 
    idade_anos, 
    sexo
)
SELECT 
    1 AS qtd_casos,
    
    -- Gera uma data aleatória no ano de 2023
    DATE '2023-01-01' + (random() * 364)::INT AS data_notificacao,
    
    2023 AS ano,
    
   
    (ARRAY['SP', 'RJ', 'MG', 'ES', 'BA', 'PR'])[floor(random() * 6 + 1)] AS uf_notificacao_sigla,
    
    
    (ARRAY['Dengue', 'Dengue com sinais de alarme', 'Dengue grave'])[floor(random() * 3 + 1)] AS desc_classificacao,
    
    
    floor(random() * 80 + 1)::INT AS idade_anos,
    
    
    (ARRAY['M', 'F'])[floor(random() * 2 + 1)] AS sexo
    
FROM generate_series(1, 1000);