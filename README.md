
# Entrega 4 — Auditoria e Correção de Vulnerabilidades

Projeto desenvolvido para a disciplina de Segurança da Informação da Universidade Tiradentes (UNIT).

## 1. Objetivo

Realizar uma auditoria de segurança em uma aplicação Python de cadastro e autenticação de usuários, identificando pontos que poderiam comprometer a proteção das senhas e dos dados utilizados no processo de autenticação.

A atividade contempla análise de código, auditoria de dependências, revisão dos mecanismos criptográficos, correção de problemas identificados e execução de testes após as alterações.

## 2. Tecnologias e Ferramentas

- **Linguagem:** Python 3.14.7
- **Criptografia:** biblioteca `cryptography`
- **Derivação de senhas:** scrypt
- **Comparação de hashes:** `hmac.compare_digest`
- **Testes automatizados:** unittest
- **Análise estática:** Bandit
- **Auditoria de dependências:** pip-audit

## 3. Achados e Correções

Durante a auditoria, foram identificados dois pontos que receberam correções:

### 3.1. Atualização dos parâmetros do scrypt

Os parâmetros anteriores utilizavam N=2^14. Foi realizada a atualização para N=2^17, mantendo r=8 e p=1, aumentando o custo computacional da derivação das senhas.

### 3.2. Exposição de dados no terminal

A demonstração anteriormente apresentava os valores de salt e hash no terminal. Essa exibição foi removida para evitar a exposição desnecessária dos verificadores de senha.

## 4. Resultados das Verificações

- **unittest:** cinco testes automatizados aprovados.
- **Bandit:** nenhum problema identificado na análise registrada.
- **pip-audit:** nenhuma vulnerabilidade conhecida encontrada nas dependências analisadas.
- **Demonstração:** autenticação válida, rejeição de senha incorreta e rejeição de usuário inexistente verificadas.

## 5. Estrutura dos Arquivos

```text
entrega-4/
├── auth_service.py
├── main.py
├── test_auth.py
├── teste_scrypt.py
├── requirements.txt
├── documentacao/
│   └── correcoes_entrega2.md
└── evidencias/
    ├── antes/
    │   ├── auth_service_original.py
    │   └── main_original.py
    └── depois/
        ├── bandit_final.txt
        ├── demonstracao_main.txt
        ├── parametros_scrypt.txt
        ├── pip_audit_final.txt
        └── testes_finais.txt
```

## 6. Referências de Segurança

A análise utiliza como referências:

- OWASP Top 10:2025.
- OWASP Application Security Verification Standard (ASVS) 5.0.
- OWASP Password Storage Cheat Sheet.
- ISO/IEC 27002:2022.

As correspondências entre os achados e os controles de segurança estão detalhadas no relatório técnico.

## 7. Relatório Técnico

O relatório completo da auditoria, incluindo os achados, classificação de riscos, referências, correções e resultados dos retestes, está disponível em:

`documentacao/correcoes_entrega2.md`

As evidências das análises anteriores e posteriores às correções estão organizadas na pasta `evidencias/`.

## 8. Limitações

A aplicação utiliza uma base de dados simulada em memória e possui finalidade acadêmica. Portanto, os resultados apresentados não representam uma certificação de segurança nem garantem que a aplicação esteja pronta para utilização em produção.
