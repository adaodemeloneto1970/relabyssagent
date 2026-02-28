import argparse

parser = argparse.ArgumentParser(
    description="Iniciar com simulação de tempestade."
)

parser.add_argument("--storm", action="store_true", help="Ativar tempestade")

args = parser.parse_args()