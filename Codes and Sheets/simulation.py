import math 
import csv 

# Parâmetros cinéticos: 
MU_MAX = 0.3 
KS = 3.1 
KI = 0.003
XM = 100 
M = 1 
PM = 80 
N = 1.5
YPX = 0.4 
MP = 0.05
YXS = 0.5 
MX = 0.15


# Definindo a função de Monod: 
def monod(X, S, P):
    if X <= 0: X = 0
    if P <= 0: P = 0 

    # Sem substrato, sem reação
    if S <= 0:
        return 0, 0, 0 
    
    # Termos de inibição
    inhibition_X = math.pow(1-X/XM, 2) if X < XM else 0 
    inhibition_P = math.pow(1-P/PM, 2) if P < PM else 0 

    # Equação de Monod:
    MU_X = MU_MAX * (S / (KS + S))*math.exp(-KI*S)*inhibition_X*inhibition_P 

    #Balanço de Massa para a Biomassa: 
    dXdt = MU_X*X

    #Taxa de Formação do produto (rp):
    rp = YPX*MU_X*(X+MP)*X
    dPdt = rp

    #Taxa de Consumo do substrato:
    rs = (MU_X * X/YXS) + MX * X
    dSdt = -rs 

    return dXdt, dSdt, dPdt 

# Condições Iniciais: 
X0 = 0.1 
S0 = 100 
P0 = 0 

#Tempo de simulação: 
t_start = 0 
t_end = 50 
dt = 0.1 
num_steps = int((t_end - t_start)/dt) 

#Gerando listas para guardar o histórico começando pelo valor inicial 
time_list = [t_start]
X_list = [X0]
S_list = [S0]
P_list = [P0] 

# Variáveis atuais (que serão atualizadas no loop)
current_X = X0
current_S = S0
current_P = P0

print("Iniciando a simulação...") 

#Organizando a função:
for i in range(num_steps):
    dX, dS, dP = monod(current_X, current_S, current_P)

    #Atualização dos valores usando euler (valor_novo = valor_velho + taxa * passo)
    current_X += dX*dt
    current_S += dS*dt
    current_P += dP*dt

    # Verificação de segurança
    if current_S < 0: current_S = 0
    if current_X < 0: current_X = 0
    if current_P < 0: current_P = 0
    
    #Cálculo do tempo atual + salvamento nas listas:

    current_time = t_start + (i + 1) * dt 
    X_list.append(current_X)
    S_list.append(current_S)
    P_list.append(current_P) 
    time_list.append(current_time)

# Exportando para CSV:
print("Gerando o csv...")

filename = "fermentation_batch_reactor2.csv"

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)

    # Escreve o cabeçalho
    writer.writerow(["Time", "Biomass", "Substrate", "Product"]) 
    
    #Escrevendo os dados linha a linhas?
    for i in range(len(time_list)):
        writer.writerow([
            f"{time_list[i]:.2f}", 
            f"{X_list[i]:.4f}", 
            f"{S_list[i]:.4f}", 
            f"{P_list[i]:.4f}"
        ])

print(f"Simulação concluída! Dados salvos em '{filename}'")







