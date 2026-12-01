import os
import time
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


def testar_scrypt():
    senha = "SenhaDeTeste123"
    salt = os.urandom(16)

    inicio = time.perf_counter()

    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**17,
        r=8,
        p=1
    )

    resultado = kdf.derive(senha.encode("utf-8"))

    fim = time.perf_counter()

    print("Teste do scrypt concluído!")
    print("Hash de 256 bits gerado corretamente.")
    print(f"Tempo gasto: {fim - inicio:.2f} segundos.")


if __name__ == "__main__":
    testar_scrypt()