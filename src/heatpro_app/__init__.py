import argparse
import sys

from streamlit.web import cli

import heatpro_app.app


def generate_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--server.address", dest="srv_addr")
    parser.add_argument("--server.port", type=int, dest="srv_port")

    return parser


def main() -> None:
    parser = generate_parser()
    args = parser.parse_args()

    target = str(heatpro_app.app.__file__)
    sys.argv = [
        "streamlit",
        "run",
        target,
        f"--server.address={args.srv_addr or '127.0.0.1'}",
        f"--server.port={args.srv_port or '8501'}",
    ]
    sys.exit(cli.main())


if __name__ == "__main__":
    main()
