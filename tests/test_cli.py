from calculadora.cli import main


def test_cli_somar(capsys):
    assert main(["somar", "2", "3"]) == 0
    assert capsys.readouterr().out.strip() == "5.0"


def test_cli_divisao_por_zero(capsys):
    assert main(["dividir", "1", "0"]) == 1
    assert "Erro" in capsys.readouterr().out
