"""
Módulo para verificação de força de senhas.

Este módulo contém funções para validar se uma senha atende aos critérios
de segurança estabelecidos.
"""
import re


def senha_forte_bool(senha: str) -> bool:
    """Retorna True se a senha atender aos critérios, senão False."""
    padrao = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&]).{8,}$"
    return bool(re.match(padrao, senha))


def main():
    """Função principal que executa o verificador de senha interativo."""
    print("Crie uma senha forte (mínimo 8 caracteres, 1 maiúscula, "
          "1 minúscula, 1 número, 1 símbolo).")
    tentativa = 1
    while True:
        senha = input(f"Tentativa {tentativa} — Digite a senha: ")
        if senha_forte_bool(senha):
            print("Senha forte ✅ — Parabéns, senha aceita.")
            break
        else:
            print("Senha fraca ❌ — use ao menos: 8 caracteres, "
                  "uma letra maiúscula, uma minúscula, um número e um símbolo.")
            tentativa += 1


if __name__ == "__main__":
    main()
