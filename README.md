# Sistema de Cálculo de Médias Escolares

Sistema em Python para automatizar o cálculo de notas de alunos, permitindo cadastro de disciplinas, avaliações com pesos percentuais e média mínima personalizada por matéria.

---

## Funcionalidades

- Cadastro de aluno e turma  
- Cadastro de múltiplas disciplinas  
- Definição de média mínima individual por disciplina  
- Cadastro de avaliações com pesos percentuais  
- Validação automática da soma dos pesos (deve totalizar 100%)  
- Cálculo de média ponderada  
- Verificação automática de aprovação/reprovação  
- Geração de relatório final completo  

---

## Regras de Negócio --

### Notas
- Devem estar entre **0 e 10**

### Média Mínima
- Deve estar entre **0 e 10**

### Pesos 
- Cada avaliação recebe um peso percentual  
- A soma total dos pesos da disciplina deve ser **100%**

----

## Estrutura do Projeto

```text
sistema_notas.py