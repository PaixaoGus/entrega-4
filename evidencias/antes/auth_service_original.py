import os
import hmac
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidKey


class AuthService:
    """
    Servi├ºo de Autentica├º├úo Segura (Entrega 2)
    Utiliza KDF lenta (scrypt / Argon2 / PBKDF2) com Salt aleat├│rio por usu├írio
    e verifica├º├úo em tempo constante (prote├º├úo contra timing attacks).
    """

    def __init__(self):
        # Base de dados simulada em mem├│ria: { username: { "salt": bytes, "password_hash": bytes } }
        self._db = {}

    @staticmethod
    def _gerar_salt(tamanho: int = 16) -> bytes:
        """Gera um salt criptograficamente seguro utilizando CSPRNG."""
        return os.urandom(tamanho)

    @classmethod
    def derivar_hash_senha(cls, senha: str, salt: bytes) -> bytes:
        """
        Deriva o hash da senha utilizando scrypt (OWASP ASVS 5.0 - Requisito 11.4.2).
        Par├ómetros de custo recomendados:
        - n=16384 (2^14): Custo de mem├│ria/CPU
        - r=8: Tamanho do bloco
        - p=1: Paraleliza├º├úo
        - length=32: Tamanho da chave derivada (256 bits)
        """
        kdf = Scrypt(
            salt=salt,
            length=32,
            n=16384,
            r=8,
            p=1
        )
        return kdf.derive(senha.encode('utf-8'))

    def cadastrar_usuario(self, username: str, senha: str) -> bool:
        """
        Cadastra um novo usu├írio armazenando o salt e o hash derivado (NUNCA a senha em texto puro).
        """
        if not username or not senha:
            raise ValueError("Nome de usu├írio e senha n├úo podem ser vazios.")

        if username in self._db:
            raise ValueError(f"Usu├írio '{username}' j├í existe no sistema.")

        salt = self._gerar_salt()
        password_hash = self.derivar_hash_senha(senha, salt)

        self._db[username] = {
            "salt": salt,
            "password_hash": password_hash
        }
        return True

    def autenticar_usuario(self, username: str, senha: str) -> bool:
        """
        Autentica o usu├írio recalculando o hash com o mesmo salt e realizando
        compara├º├úo em tempo constante para evitar ataques de temporiza├º├úo (Timing Attacks).
        """
        if username not in self._db:
            self.derivar_hash_senha("dummy_password", b"dummy_salt_12345")
            return False

        registro = self._db[username]
        salt = registro["salt"]
        hash_esperado = registro["password_hash"]

        hash_calculado = self.derivar_hash_senha(senha, salt)

        return hmac.compare_digest(hash_calculado, hash_esperado)

    def obter_registro_protegido(self, username: str) -> dict:
        """Retorna o registro p├║blico/protegido do banco para fins de auditoria/evid├¬ncia."""
        if username not in self._db:
            return None
        registro = self._db[username]
        return {
            "username": username,
            "salt_hex": registro["salt"].hex(),
            "hash_hex": registro["password_hash"].hex()
        }
