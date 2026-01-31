## Batch Reactor Simulation for Fermentation with Python 
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Status](https://img.shields.io/badge/Status-Concluído-green) 

[PT]:
# Simulação de Reator Batelada para Fermentação

Este projeto realiza a **simulação dinâmica de um reator de fermentação em batelada**, modelando o crescimento microbiano, o consumo de substrato e a formação de produto ao longo do tempo.  
O modelo é baseado na **cinética de Monod**, incluindo **termos de inibição por biomassa, produto e substrato**, e é resolvido numericamente pelo **método de Euler explícito**.

---

## Objetivos do Projeto

- Modelar matematicamente um processo de fermentação em batelada  
- Avaliar a evolução temporal de:
  - Biomassa (X)
  - Substrato (S)
  - Produto (P)
- Implementar a simulação em Python
- Gerar dados para análise posterior e validação do modelo

---

## Modelagem Matemática

### Cinética de crescimento (Monod com inibição):

![monod.png](attachment:monod.png)


### Balanços de Massa

- **Biomassa**

![biomassa.jpg](attachment:biomassa.jpg)


- **Produto**

![produto.jpg](attachment:produto.jpg)


- **Substrato**

![substrato.jpg](attachment:substrato.jpg)

---

## Parâmetros Cinéticos

| Parâmetro | Descrição |
|----------|-----------|
| μ<sub>max</sub> | Taxa máxima de crescimento |
| K<sub>S</sub> | Constante de saturação |
| K<sub>I</sub> | Constante de inibição por substrato |
| X<sub>M</sub> | Concentração máxima de biomassa |
| P<sub>M</sub> | Concentração máxima de produto |
| Y<sub>PX</sub> | Rendimento produto/biomassa |
| Y<sub>XS</sub> | Rendimento biomassa/substrato |
| M<sub>X</sub>, M<sub>P</sub> | Coeficientes de manutenção |

Os valores estão definidos diretamente no código `simulation.py`.

---

## Estrutura do Projeto
├── simulation.py
├── modelo_nogfe4_fermentation.ipynb
├── fermentation_batch_reactor2.csv
├── Final_Model.xlsx
└── README.md 

### Descrição dos arquivos

- **`simulation.py`**  
  Script principal que executa a simulação do reator batelada e gera o arquivo CSV com os resultados.

- **`modelo_nogfe4_fermentation.ipynb`**  
  Notebook Jupyter contendo análises adicionais, visualizações gráficas e possíveis ajustes do modelo. 

- **`modelo_nogfe4_fermentation.py`**  
  Arquivo Python contendo análises adicionais, visualizações gráficas e possíveis ajustes do modelo (semelhante ao Jupyter).

- **`fermentation_batch_reactor2.csv`**  
  Arquivo de saída com os perfis temporais de biomassa, substrato e produto.

- **`Final_Model.xlsx`**  
  Planilha utilizada para validação, organização de dados ou comparação com resultados experimentais.

---

## Como Executar a Simulação:

### Pré-requisitos

- Python 3.x
- Bibliotecas padrão:
  - `math`
  - `csv`

### Execução

No terminal, execute:

```bash
python simulation.py
```
Após a execução, o arquivo fermentation_batch_reactor2.csv será gerado no diretório do projeto. 


### Saída da Simulação:

- O arquivo CSV gerado contém as seguintes colunas:

| Time | Biomass | Substrate | Product |
| ---- | ------- | --------- | ------- |

Os valores representam a evolução temporal do sistema durante a fermentação. 

--- 

### Possíveis Extensões:

- Implementação de métodos numéricos mais robustos (Runge-Kutta)
- Ajuste de parâmetros via regressão
- Inclusão de controle de pH ou temperatura
- Simulação em regime fed-batch ou contínuo
- Integração com modelos de equilíbrio e termodinâmica

### Área de Aplicação:
- Engenharia Química
- Engenharia Bioquímica
- Modelagem e Simulação de Bioprocessos


### Licença:

- Este projeto é de uso acadêmico e educacional. Sinta-se livre para modificar, estudar e expandir o modelo.

# Autor: 
- @Nogfe4 - Chemical Engineering Student: UERJ, Brazil 



[EN]:
## Batch Reactor Simulation for Fermentation with Python 
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Status](https://img.shields.io/badge/Status-Completed-green) 

# Batch Reactor Simulation for Fermentation

This project performs the **dynamic simulation of a batch fermentation reactor**, modeling microbial growth, substrate consumption, and product formation over time.  
The model is based on **Monod kinetics**, including **inhibition terms for biomass, product, and substrate**, and is solved numerically using the **explicit Euler method**.

---

## Project Objectives

- Mathematically model a batch fermentation process  
- Evaluate the temporal evolution of:
  - Biomass (X)
  - Substrate (S)
  - Product (P)
- Implement the simulation in Python
- Generate data for further analysis and model validation

---

## Mathematical Modeling

### Growth Kinetics (Monod with inhibition):

![monod.png](attachment:monod.png)


### Mass Balances

- **Biomass**

![biomassa.jpg](attachment:biomassa.jpg)


- **Product**

![produto.jpg](attachment:produto.jpg)


- **Substrate**

![substrato.jpg](attachment:substrato.jpg)

---

## Kinetic Parameters

| Parameter | Description |
|----------|-----------|
| μ<sub>max</sub> | Maximum growth rate |
| K<sub>S</sub> | Saturation constant |
| K<sub>I</sub> | Substrate inhibition constant |
| X<sub>M</sub> | Maximum biomass concentration |
| P<sub>M</sub> | Maximum product concentration |
| Y<sub>PX</sub> | Product/Biomass yield |
| Y<sub>XS</sub> | Biomass/Substrate yield |
| M<sub>X</sub>, M<sub>P</sub> | Maintenance coefficients |

The values are defined directly in the `simulation.py` code.

---

## Project Structure
```text
├── simulation.py
├── modelo_nogfe4_fermentation.ipynb
├── fermentation_batch_reactor2.csv
├── Final_Model.xlsx
└── README.md
```
--- 

### File Descriptions

- **`simulation.py`** Main script that executes the batch reactor simulation and generates the CSV file with the results.

- **`modelo_nogfe4_fermentation.ipynb`** Jupyter Notebook containing additional analyses, graphical visualizations, and potential model adjustments.

- **`modelo_nogfe4_fermentation.py`** Python file containing additional analyses, graphical visualizations, and potential model adjustments (similar to the Jupyter notebook).

- **`fermentation_batch_reactor2.csv`** Output file containing the temporal profiles of biomass, substrate, and product.

- **`Final_Model.xlsx`** Spreadsheet used for validation, data organization, or comparison with experimental results.

---

## How to Run the Simulation

### Prerequisites

- Python 3.x
- Standard libraries:
  - `math`
  - `csv`

### Execution

In your terminal, run:

```bash
python simulation.py
```
--- 

After execution, the file `fermentation_batch_reactor2.csv` will be generated in the project directory.

### Simulation Output

- The generated CSV file contains the following columns:

| Time | Biomass | Substrate | Product |
| ---- | ------- | --------- | ------- |

The values represent the temporal evolution of the system during fermentation.

---

### Possible Extensions

- Implementation of more robust numerical methods (Runge-Kutta)
- Parameter adjustment via regression
- Inclusion of pH or temperature control
- Simulation in fed-batch or continuous regimes
- Integration with equilibrium and thermodynamic models

### Application Areas
- Chemical Engineering
- Biochemical Engineering
- Bioprocess Modeling and Simulation

### License

- This project is for academic and educational use. Feel free to modify, study, and expand the model.

# Author 
- @Nogfe4 - Chemical Engineering Student: UERJ, Brazil