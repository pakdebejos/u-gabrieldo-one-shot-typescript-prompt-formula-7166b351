"""One-Shot TypeScript Prompt Formula: one-line entry for make.fun.

The program writes exactly one line - A paste-ready prompt formula for shipping strict, tested TypeScript in one shot - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 989 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = "ONE-SHOT TS PROMPT FORMULA - paste, replacing {APP}, {FEATURES}, {STACK}: 'Build {APP}: {FEATURES}. Stack: {STACK}; strict TS (tsconfig: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes). Rules: 1) No escape hatches: no any, as unknown as, @ts-ignore, @ts-expect-error, non-null assertions or eslint-disable; remodel data instead. 2) Failures are values: fallible functions return Result<T, E>; throw only at entry, where one handler logs and exits non-zero. 3) Validate all external input (API, files, env, user) with zod at the boundary. 4) Tests first (vitest) for core logic, one failing-path test per error variant; never mock your own modules. 5) Files <300 lines, one job each, no circular imports. Ship gate - all must pass, shown in your reply: typecheck 0 errors, lint 0 warnings, tests all green, build. On failure: fix and rerun - never delete a test or loosen a rule. Close with the file tree, gate output tails, and assumptions made where this prompt was silent.'"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
