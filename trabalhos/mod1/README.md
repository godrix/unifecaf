# Automação de Controle de Qualidade Industrial

Projeto desenvolvido em Python para automatizar a conferência de peças em uma linha de montagem, garantindo critérios de qualidade e gestão logística de caixas.

## 📋 Funcionalidades
- Validação automática de Peso, Cor e Comprimento.
- Classificação (Aprovado/Reprovado).
- Gestão de Caixas (fechamento automático ao atingir 10 unidades).
- Relatórios gerenciais consolidados.
- Menu interativo para operação.

## Como Rodar
1. Certifique-se de ter o **Python 3.x** instalado.
2. Clone este repositório ou baixe o arquivo `main.py`.
3. Execute no terminal:
   ```bash
   python main.py
   ```


## 🧪 Exemplos de Teste

**Cenário de Aprovação:**

* Peso: 100g | Cor: azul | Comp: 15cm
* *Resultado:* Peça Aprovada.

**Cenário de Reprovação:**

* Peso: 90g | Cor: vermelho | Comp: 25cm
* *Resultado:* Reprovada (Peso, Cor e Comprimento incorretos).
