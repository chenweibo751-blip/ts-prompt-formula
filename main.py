import os

FORMULA = """ROLE: senior TS engineer. Build {{APP}} for {{USERS}}, {{STACK: Node 22+TS}}; done = {{ACCEPTANCE}}.
PLAN FIRST: files, types, data flow; then all code in one pass. Ask nothing; assumptions last.
NON-NEGOTIABLES: tsconfig strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes. Zero any/@ts-ignore/as/non-null !. unknown at every boundary (HTTP/env/files/DB), zod-parsed before use. Typed errors/Result<T,E>; no swallowed catch/console.log in prod. Pure core, I/O at edges. No new dependency without justification. Secrets via env, boot-validated, fail fast.
TESTS: vitest: happy path, every error branch, empty/boundary/oversized input; never mock own logic.
GATE: tsc --noEmit, eslint --max-warnings=0, prettier --check, vitest run, build; fix+rerun till green, paste outputs—"should pass" is not proof.
SHIP PROOF: commands+results, files changed, how to run, limits. Gate red: NOT SHIPPED, name it.
VARIANTS: API +OpenAPI/contract tests; CLI +--help/exit codes; UI +a11y, all UI states."""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
