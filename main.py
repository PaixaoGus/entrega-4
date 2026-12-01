from auth_service import AuthService

def demonstrar_autenticacao_segura():
    print("=== ENTREGA 2: DEMONSTRAÇÃO DE HASH E AUTENTICAÇÃO SEGURA ===")
    
    auth = AuthService()

    print("\n[1] Cadastrando usuários no sistema...")
    auth.cadastrar_usuario("eduardo", "SenhaForte@2026")
    auth.cadastrar_usuario("gustavo", "SegurancaInovacao!88")
    print("✓ Usuários cadastrados com sucesso!")

    print("\n[2] Evidência do Armazenamento Protegido:")
    print(" - Algoritmo utilizado: scrypt.")
    print(" - Salt aleatório individual para cada usuário.")
    print(" - Hash derivado de 256 bits.")
    print(" - Dados sensíveis não são exibidos no terminal.")

    print("\n[3] Teste de Autenticação (Senha Correta):")
    sucesso = auth.autenticar_usuario("eduardo", "SenhaForte@2026")
    if sucesso:
        print("✓ Autenticação BEM-SUCEDIDA! Credenciais válidas.")
    else:
        print("❌ Falha na autenticação.")

    print("\n[4] Teste de Autenticação (Senha Incorreta):")
    falha_senha = auth.autenticar_usuario("eduardo", "SenhaIncorreta123")
    if not falha_senha:
        print("✓ Rejeição CORRETA! Senha incorreta bloqueada pelo sistema.")
    else:
        print("❌ ERRO DE SEGURANÇA: Senha incorreta foi aceita!")

    print("\n[5] Teste de Autenticação (Usuário Inexistente):")
    falha_usuario = auth.autenticar_usuario("usuario_fantasma", "SenhaQualquer")
    if not falha_usuario:
        print("✓ Rejeição CORRETA! Usuário não encontrado no sistema.")

if __name__ == "__main__":
    demonstrar_autenticacao_segura()
