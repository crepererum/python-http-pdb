# default Just target - list recipes
default:
    @just --list --list-submodules

# check formatting
check-fmt:
    @echo ::group::check-fmt
    uv run --isolated --locked -- ruff format --check
    @echo ::endgroup::

# check lints
check-lint:
    @echo ::group::check-lint
    uv run --isolated --locked -- ruff check
    @echo ::endgroup::

# ensure that lockfile is up-to-date
check-lock:
    @echo ::group::check-lock
    uv lock --check
    @echo ::endgroup::

# check typing
check-ty:
    @echo ::group::check-ty
    uv run --isolated --locked -- ty check --error-on-warning
    @echo ::endgroup::

# lint YAML files
check-yaml:
    @echo ::group::check-yaml
    uv run --isolated --locked -- yamllint -s .
    @echo ::endgroup::

# all checks
check: check-fmt check-lint check-lock check-ty check-yaml

# fix formatting
fix-fmt:
    @echo ::group::fix-fmt
    uv run --isolated --locked -- ruff format
    @echo ::endgroup::

# fix lints
fix-lint:
    @echo ::group::fix-lint
    uv run --isolated --locked -- ruff check --fix
    @echo ::endgroup::

# lock env
fix-lock:
    @echo ::group::fix-lock
    uv lock
    @echo ::endgroup::

# fix issues
fix: fix-lock fix-lint fix-fmt

# run test probe
run-test-probe $HTTP_PDB_ADDR="http://localhost:8080" $HTTP_PDB_CONTINUE_AFTER_QUIT="true" $PYTHONBREAKPOINT="python_http_pdb.probe.set_trace":
    uv run test/guest.py

# run test server
run-test-server:
    uv run pdb-server
