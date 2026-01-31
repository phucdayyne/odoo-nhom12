import sys

try:
    import sass  # libsass
except Exception as exc:  # pragma: no cover
    sys.stderr.write(f"sassc wrapper error: {exc}\n")
    sys.exit(1)


def _parse_args(argv):
    include_paths = []
    output_style = "nested"
    precision = 5
    read_stdin = False

    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--stdin":
            read_stdin = True
            i += 1
            continue
        if arg in ("--load-path", "-I"):
            i += 1
            if i < len(argv):
                include_paths.append(argv[i])
            i += 1
            continue
        if arg in ("-t", "--style"):
            i += 1
            if i < len(argv):
                output_style = argv[i]
            i += 1
            continue
        if arg == "--precision":
            i += 1
            if i < len(argv):
                try:
                    precision = int(argv[i])
                except ValueError:
                    precision = 5
            i += 1
            continue
        # ignore unknown args
        i += 1

    return read_stdin, include_paths, output_style, precision


def main():
    read_stdin, include_paths, output_style, precision = _parse_args(sys.argv[1:])
    if not read_stdin:
        sys.stderr.write("sassc wrapper only supports --stdin mode\n")
        sys.exit(2)

    source = sys.stdin.read()
    css = sass.compile(
        string=source,
        include_paths=include_paths,
        output_style=output_style,
        precision=precision,
    )
    sys.stdout.write(css)


if __name__ == "__main__":
    main()
