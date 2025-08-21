import numpy as np
import matplotlib.pyplot as plt

# Criar dados
x = np.linspace(-1, 1, 1000)  # 100 pontos entre -10 e 10
y = np.sin(1/x)                   # Função seno

# Criar o gráfico
plt.plot(x, y, label='y = sin(1/(x))')
plt.title('Gráfico da função seno')
plt.xlabel('x')
plt.ylabel('y')
plt.axhline(0, color='black', linewidth=0.5, ls='--')  # Eixo x
plt.axvline(0, color='black', linewidth=0.5, ls='--')  # Eixo y
plt.grid(True)                 # Adiciona uma grade
plt.legend()                   # Adiciona a legenda
plt.show()                     # Exibe o gráfico