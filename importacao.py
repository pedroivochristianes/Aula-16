import pandas as pd

df = pd.read_excel("Vendas_empresas.xlsx")


df.to_csv("Vendas_empresas.csv", index=False)




""" 
desafios e códigos do query MySQL. Os desafios estão na foto do celular

-- desafio 1 
SELECT COUNT(*) FROM vendas_empresas;
-- dessafio 2
SELECT Salario FROM vendas_empresas ORDER BY Salario DESC LIMIT 5;
-- desafio 3
-- SELECT AVG(Salario) AS media_total FROM vendas_empresas;
-- SELECT Salario FROM vendas_empresas WHERE Salario > 6313;
SELECT Salario FROM vendas_empresas WHERE Salario > (SELECT AVG(Salario) FROM vendas_empresas);
-- desafio 4
SELECT Nome, Departamento FROM vendas_empresas ORDER BY Nome ASC, Departamento ASC; """