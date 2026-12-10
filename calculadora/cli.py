"""Interface de linha de comando: python -m calculadora.cli somar 2 3"""

import argparse

from calculadora import operacoes

OPERACOES = {
    "somar": operacoes.somar,
    "subtrair": operacoes.subtrair,
    "multiplicar": operacoes.multiplicar,
    "dividir": operacoes.dividir,
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Calculadora da aula de CI")
    parser.add_argument("operacao", choices=OPERACOES.keys())
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    args = parser.parse_args(argv)

    try:
        resultado = OPERACOES[args.operacao](args.a, args.b)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return 1

    print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
