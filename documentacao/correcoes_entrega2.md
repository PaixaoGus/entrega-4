# Relatório de Auditoria e Correção de Vulnerabilidades — Entrega 4

## 1. Objetivo

Este documento registra a auditoria de segurança realizada no projeto de autenticação desenvolvido na Entrega 2. O objetivo foi identificar pontos que poderiam comprometer a proteção das senhas, aplicar correções e verificar os resultados por meio de testes automatizados e ferramentas de análise.

## 2. Escopo da auditoria

Foram analisados:

- Armazenamento e derivação de hashes de senhas.
- Parâmetros de configuração do algoritmo scrypt.
- Exposição de informações relacionadas à autenticação.
- Código-fonte da aplicação.
- Dependências Python declaradas em requirements.txt.
- Testes automatizados do mecanismo de autenticação.

Ferramentas utilizadas:

- Bandit: análise estática de segurança do código Python.
- pip-audit: verificação de vulnerabilidades conhecidas nas dependências.
- unittest: execução dos testes automatizados.

## 3. Achados identificados e correções

### 3.1 Achado 1 — Parâmetros de custo do scrypt abaixo da recomendação atual

**Situação anterior:**

O mecanismo de derivação de senhas utilizava:

- N = 16384 (2^14)
- r = 8
- p = 1
- Tamanho do resultado: 32 bytes.

**Risco identificado:**

Um custo computacional e de memória inferior ao recomendado pode facilitar tentativas automatizadas de descoberta de senhas caso os hashes armazenados sejam obtidos por um atacante.

**Classificação:** Médio — risco potencial relacionado à resistência do armazenamento de senhas.

**Referências técnicas:**

- OWASP Top 10:2025 — A04: Falhas Criptográficas.
- OWASP ASVS 5.0 — requisito V11.4.2.
- ISO/IEC 27002:2022 — controle 8.24, uso de criptografia.

**Correção realizada:**

Os parâmetros foram atualizados para:

- N = 131072 (2^17)
- r = 8
- p = 1
- Tamanho do resultado: 32 bytes.

A configuração passou a seguir a recomendação da OWASP para utilização do scrypt quando Argon2id não estiver disponível.

**Reteste:**

- Execução dos cinco testes automatizados.
- Resultado: cinco testes aprovados.
- Evidência: `code .\evidencias\depois\parametros_scrypt.txt`
- Evidência dos testes: `Get-Content .\evidencias\depois\testes_finais.txt`.

### 3.2 Achado 2 — Exposição desnecessária de salt e hash no terminal

**Situação anterior:**

O arquivo main.py apresentava no terminal o salt e o hash derivados da senha durante a demonstração do sistema.

Embora o salt não seja considerado segredo criptográfico, a exibição do hash derivado da senha é desnecessária e pode facilitar ataques de tentativa de senha caso essa informação seja obtida por terceiros.

**Classificação:** Baixo — exposição desnecessária de informação relacionada à autenticação no contexto da demonstração local.

**Referências técnicas:**

- OWASP ASVS 5.0 — requisito V14.2.4, como referência relacionada aos controles de proteção, registro e acesso a dados sensíveis. Sua aplicação ao caso do terminal é correlata, não uma correspondência direta.
- ISO/IEC 27002:2022 — controle 8.12, prevenção contra vazamento de dados.
- Mapeamento ao OWASP Top 10:2025: não atribuído diretamente, pois a situação identificada é uma exposição desnecessária na saída da demonstração local.

**Correção realizada:**

O arquivo main.py foi alterado para não apresentar os valores do salt e do hash no terminal. A demonstração passou a exibir somente informações gerais sobre o algoritmo e o armazenamento protegido.

**Reteste:**

- Execução do programa principal.
- Verificação da saída apresentada no terminal.
- Confirmação de que os valores do salt e do hash não são exibidos.
- Evidência: `code .\evidencias\depois\demonstracao_main.txt`.

## 4. Matriz de achados, riscos e correções

| Achado | Risco | Referência | Correção | Reteste |
|---|---|---|---|---|
| Parâmetros do scrypt abaixo da recomendação | Médio | OWASP ASVS V11.4.2; OWASP A04:2025; ISO 27002 8.24 | Atualização de N de 2^14 para 2^17 | Cinco testes aprovados e parâmetros conferidos |
| Exibição de salt e hash no terminal | Baixo | OWASP ASVS V14.2.4; ISO 27002 8.12 | Remoção da exibição dos valores | Execução do main.py sem exposição dos valores |

## 5. Resultados das ferramentas de auditoria

### 5.1 Testes automatizados — unittest

Foram executados cinco testes:

1. Cadastro e autenticação com senha correta.
2. Rejeição de senha incorreta.
3. Rejeição de usuário inexistente.
4. Verificação da diferença entre salts e hashes de contas com a mesma senha.
5. Demonstração da propriedade determinística do SHA-256 puro.

**Resultado:** cinco testes aprovados.

Evidência: `notepad .\evidencias\depois\testes_finais.txt`.

Observação: o quinto teste demonstra a propriedade determinística do SHA-256, mas não constitui, isoladamente, um teste de desempenho ou uma simulação de ataque de força bruta.

### 5.2 Análise estática — Bandit

Foi executado o comando:

`python -m bandit -r . -x .venv,venv,tests`

Resultado:

- Nenhum problema identificado.
- Severidade alta: 0.
- Severidade média: 0.
- Severidade baixa: 0.
- Total de linhas analisadas: 359.

Evidência: `python -m bandit -r . -x .venv,venv,tests`.

### 5.3 Auditoria de dependências — pip-audit

Foi executado o comando:

`pip-audit -r requirements.txt`

Resultado:

`No known vulnerabilities found`

Não foram identificadas vulnerabilidades conhecidas nas dependências analisadas.

Evidência: `Get-Content .\evidencias\depois\pip_audit_final.txt`.

## 6. Limitações identificadas

Apesar dos resultados positivos, a aplicação possui características que precisam ser consideradas:

- A base de usuários é simulada em memória, não sendo um banco de dados persistente.
- O projeto não representa uma aplicação de produção completa.
- Não foi implementado controle de limitação de tentativas de autenticação.
- A análise do Bandit não garante ausência de todas as vulnerabilidades.
- O pip-audit verifica vulnerabilidades conhecidas nas dependências analisadas, não todo o ambiente computacional.
- As credenciais presentes no programa principal são utilizadas para demonstração acadêmica e não devem ser reutilizadas como credenciais reais.

Essas limitações devem ser consideradas em uma futura evolução do projeto.

## 7. Conclusão

A auditoria permitiu identificar dois pontos que poderiam melhorar a segurança do mecanismo de autenticação. O primeiro estava relacionado aos parâmetros de custo do scrypt, que foram atualizados conforme a recomendação atual da OWASP. O segundo estava relacionado à exposição desnecessária de informações de autenticação no terminal, que foi eliminada.

Após as correções, foram executados cinco testes automatizados, sem falhas. A ferramenta Bandit não identificou problemas no código analisado e o pip-audit não encontrou vulnerabilidades conhecidas nas dependências verificadas.

Dessa forma, as correções propostas foram implementadas e verificadas por meio das evidências registradas. Os resultados representam uma melhoria na segurança do projeto, sem significar que a aplicação esteja livre de todos os riscos ou pronta para implantação em produção.

## 8. Referências

OWASP. Password Storage Cheat Sheet. Disponível em:
https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

OWASP. Application Security Verification Standard 5.0 — Cryptography, requisito V11.4.2 e Apêndice C. Disponível em:
https://github.com/OWASP/ASVS/blob/master/5.0/en/0x20-V11-Cryptography.md

OWASP. Application Security Verification Standard 5.0 — Data Protection, requisito V14.2.4. Disponível em:
https://github.com/OWASP/ASVS/blob/master/5.0/en/0x23-V14-Data-Protection.md

OWASP. Top 10:2025 — A04: Cryptographic Failures. Disponível em:
https://top10.owasp.org/2025/

ISO. ISO/IEC 27002:2022 — Information security controls. Disponível em:
https://www.iso.org/standard/75652.html



