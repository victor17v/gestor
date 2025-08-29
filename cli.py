# cli.py

import argparse
import core

def main():
    parser = argparse.ArgumentParser(description="Gestor de contraseñas simple")
    subparsers = parser.add_subparsers(dest="command")

    # Subcomando: agregar contraseña
    add_parser = subparsers.add_parser("add", help="Agregar una nueva contraseña")
    add_parser.add_argument("-s", "--service", required=True, help="Servicio (ej: gmail)")
    add_parser.add_argument("-u", "--username", required=True, help="Usuario del servicio")
    add_parser.add_argument("-p", "--password", required=True, help="Contraseña del servicio")

    # Subcomando: obtener contraseña
    get_parser = subparsers.add_parser("get", help="Obtener una contraseña")
    get_parser.add_argument("-s", "--service", required=True, help="Servicio (ej: gmail)")

    args = parser.parse_args()

    if args.command == "add":
        print(core.add_password(args.service, args.username, args.password))

    elif args.command == "get":
        print(core.get_password(args.service))

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
