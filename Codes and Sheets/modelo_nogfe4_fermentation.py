


import pandas as pd
import numpy as np 
import scipy as scp 
import matplotlib.pyplot as plt 
import seaborn as srn



df = pd.read_csv("fermentation_batch_reactor2.csv")
df.head(11)
df.info()
df.describe()


# Usando o Matplotlib

# Novas variáveis
df['dXdt'] = np.gradient(df['Biomass'],df['Time'])
df['dSdt'] = np.gradient(df['Substrate'],df['Time'])
df['dPdt'] = np.gradient(df['Product'],df['Time'])
df['mu'] = df['dXdt'] / df['Biomass']
df.head(100)

# Gráfico 1
fig = plt.figure(figsize=(12,6))

plt.plot(df['Time'], df['Biomass'], color='blue', label="Biomassa")
plt.plot(df['Time'], df['Substrate'], color='green', label="Substrato") 
plt.plot(df['Time'], df['Product'], color='purple', label="Produto")  
plt.xlabel("Tempo [h] ")
plt.ylabel('Concentração [g/L]')
plt.title("Modelo de Reator Batelada para Fermentação Microbiológica - Fermentação")
plt.grid(True) 
plt.legend()
plt.show()

# Gráfico 2
fig = plt.figure(figsize=(12,6))

plt.plot(df['Time'], df['dXdt'], color='black', label="Range of Biomass")
plt.plot(df['Time'], -df['dSdt'], color='red', label="Taxa de Consumo (-dS/dt)")
plt.plot(df['Time'], df['dPdt'], color='brown', label="Range of products")  
plt.xlabel("Tempo [h] ")
plt.ylabel('Concentração [g/L]')
plt.title("Modelo de Reator Batelada para Fermentação Microbiológica - Fermentação")
plt.grid(True) 
plt.legend()
plt.show()

# Gráfico 3
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

ax1.plot(df['Time'], df['Biomass'], label='Biomassa (X)',  color='green')
ax1.plot(df['Time'], df['Substrate'], label='Substrato (S)',  color='blue', linestyle='--')
ax1.plot(df['Time'], df['Product'], label='Produto (P)',  color='orange')
ax1.set_ylabel('Concentração [g/L]', fontsize=12)
ax1.set_title('Perfil de Fermentação (Concentrações)', fontsize=14)
ax1.legend(loc='center right')
ax1.grid(True, alpha=0.3)
ax2.plot(df['Time'], df['dXdt'], label='Crescimento (dX/dt)', color='green')
ax2.plot(df['Time'], df['dPdt'], label='Produção (dP/dt)', color='orange')
ax2.plot(df['Time'], df['dSdt'], label='Consumo (dS/dt)', color='red') 
ax2.axhline(0, color='black', linewidth=0.8, linestyle='-')
ax2.set_ylabel('Taxa de Reação [g/L/h]', fontsize=12)
ax2.set_xlabel('Tempo [h]', fontsize=12)
ax2.set_title('Cinética do Processo (Taxas)', fontsize=14)
ax2.legend(loc='upper right')
ax2.grid(True, alpha=0.3)

plt.show()

# Gráfico 4:
fig = plt.figure(figsize=(12,6))

plt.scatter(df['Substrate'], df['mu'])
plt.grid(True)
plt.ylabel("Velocidade Específica ")  
plt.xlabel('Substrato [g/L]')         

# Correlação:
df.corr()

# Mapa de Calor
srn.heatmap(df.corr(), annot=True, cmap='icefire')

# Importanto para o Excel:
df.to_excel('Final_Model.xlsx', index=False)


