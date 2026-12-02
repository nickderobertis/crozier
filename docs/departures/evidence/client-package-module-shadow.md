# `client-package-module-shadow`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`golden-runtime-failures.tsv`, `output:168b8aaa6948/client-package-shadows-client-module`).

## The document

The registered golden `rapidata-identity`
([`tests/fixtures/corpus-sources/rapidata-identity/openapi.json`](../../../tests/fixtures/corpus-sources/rapidata-identity/openapi.json))
tags five operations `Client`. Their client package is `client`, in the same
directory as the root client's module `client.py`, and its query enums
(`GetClientsRequestLogic`, `GetClientsRequestSortItem`) are hoisted into it.

## What the certified pair writes

The golden's `expected/` tree is Fern CLI 5.216.0 with
`fernapi/fern-python-sdk` 5.42.0. It writes both `src/fern/client/` and
`src/fern/client.py`, and imports the root client and the package's types
through the one name:

```text
$ grep -n 'from .client' tests/fixtures/rapidata-identity/expected/src/fern/__init__.py
84:    from .client import AsyncFernApi, FernApi, GetClientsRequestLogic, GetClientsRequestSortItem
```

Python resolves `fern.client` to the package, which defines neither client
class, so the SDK's entry point cannot be imported. Run against a copy of that
tree with Pydantic 2.14.4 and httpx installed:

```text
$ cd pair/src && python -c "from fern import FernApi"
ImportError: cannot import name 'FernApi' from 'fern' (pair/src/fern/__init__.py)
```

Every one of the README's and `reference.md`'s 47 documented calls starts
from that import.

## What crozier writes

The package's directory is `client_/`, its files otherwise Fern's; the root
`__init__.py` imports `from .client import AsyncFernApi, FernApi` and
`from .client_ import GetClientsRequestLogic, GetClientsRequestSortItem`, the
root `client.py` imports `from .client_.client import …`, and `reference.md`
links `src/fern/client_/client.py`. The attribute stays `client.client`:

```text
$ crozier generate python --spec tests/fixtures/corpus-sources/rapidata-identity/openapi.json \
    --output crozier --package-name fern --no-config
$ cd crozier/src && python -c "from fern import FernApi; print(type(FernApi(token='t', base_url='http://x').client).__name__)"
ClientClient
```

## The rule

`client_package` holds the rule. It applies only where crozier writes files
under `<parent>/client_/` and none under `<parent>/client/`, Fern the reverse,
and both trees hold `<parent>/client.py`. Its file rule accounts for a moved
file only where its counterpart on the other side exists and matches it under
the engine's own rules (a moved file's own departures, such as
rapidata-identity's colliding enum members, are applied there and recorded as
the move). Its region rule accounts, in the parent's `__init__.py` and
`client.py` and in `reference.md`, for a line that is Fern's with the package
spelled `client_` as a module (an import path, a lazy-import key, an
`__all__` entry, a `from . import` name, a link's path segment), and for
Fern's one `from .client import …` split into crozier's two statements of the
same names. Its unit tests refuse a name moved between the statements,
another module renamed, an attribute or call chain renamed, a file of another
directory, and a moved file that differs from Fern's. The crozier-e2e journey
`gap_ledger_runtime::sdk_env_a_client_tag_package_imports_beside_the_root_client`
generates a one-tag document and imports its client.
