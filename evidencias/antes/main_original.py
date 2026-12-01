from auth_service import AuthService

def demonstrar_autenticacao_segura():
    print("=== ENTREGA 2: DEMONSTRA├ç├âO DE HASH E AUTENTICA├ç├âO SEGURA ===")
    
    auth = AuthService()

    print("\n[1] Cadastrando usu├írios no sistema...")
    auth.cadastrar_usuario("eduardo", "SenhaForte@2026")
    auth.cadastrar_usuario("gustavo", "SegurancaInovacao!88")
    print("Ô£ô Usu├írios cadastrados com sucesso!")

    print("\n[2] Evid├¬ncia do Armazenamento Protegido (Salt + Hash):")
    reg_eduardo = auth.obter_registro_protegido("eduardo")
    print(f" - Usu├írio: {reg_eduardo['username']}")
    print(f" - Salt (Hex 16 bytes): {reg_eduardo['salt_hex']}")
    print(f" - Hash Derivado (scrypt 256 bits): {reg_eduardo['hash_hex']}")

    print("\n[3] Teste de Autentica├º├úo (Senha Correta):")
    sucesso = auth.autenticar_usuario("eduardo", "SenhaForte@2026")
    if sucesso:
        print("Ô£ô Autentica├º├úo BEM-SUCEDIDA! Credenciais v├ílidas.")
    else:
        print("ÔØî Falha na autentica├º├úo.")

    print("\n[4] Teste de Autentica├º├úo (Senha Incorreta):")
    falha_senha = auth.autenticar_usuario("eduardo", "SenhaIncorreta123")
    if not falha_senha:
        print("Ô£ô Rejei├º├úo CORRETA! Senha incorreta bloqueada pelo sistema.")
    else:
        print("ÔØî ERRO DE SEGURAN├çA: Senha incorreta foi aceita!")

    print("\n[5] Teste de Autentica├º├úo (Usu├írio Inexistente):")
    falha_usuario = auth.autenticar_usuario("usuario_fantasma", "SenhaQualquer")
    if not falha_usuario:
        print("Ô£ô Rejei├º├úo CORRETA! Usu├írio n├úo encontrado no sistema.")

if __name__ == "__main__":
    demonstrar_autenticacao_segura()
