# Markdown omitted required argument

Webflow's registered document (`tests/fixtures/corpus-sources/webflow-v2/openapi.yml`)
posts `POST /collections/{collection_id}/items` (`create-item`) and
`POST /collections/{collection_id}/items/live` (`create-item-live`) with a
required JSON body that is a `oneOf` of a single item and a list of items.

The certified pair (Fern CLI 5.216.0, fern-python-sdk 5.42.0) wrote the
committed golden `tests/fixtures/webflow-v2/expected`. In
`src/fern/collections/items/client.py` both methods require the body:

```python
def create_item(
    self,
    collection_id: str,
    *,
    request: CreateItemItemsRequestBody,
    skip_invalid_files: typing.Optional[bool] = None,
    request_options: typing.Optional[RequestOptions] = None,
) -> CreateItemItemsResponse:
```

and each docstring works it, `request=SingleItem(is_archived=False,
is_draft=False, field_data=SingleItemFieldData(…))`. The same golden's
`reference.md` documents both calls without it:

```python
client.collections.items.create_item(
    collection_id="580e63fc8c9a982ac9b8b745",
)
```

## The failure

This script binds the Markdown call's arguments to each method of a tree:

```python
import inspect
import sys

sys.path.insert(0, sys.argv[1])
from fern.collections.items.client import ItemsClient

for method in ("create_item", "create_item_live"):
    signature = inspect.signature(getattr(ItemsClient, method))
    try:
        signature.bind(None, collection_id="580e63fc8c9a982ac9b8b745")
        print(method, "binds")
    except TypeError as error:
        print(method, "TypeError:", error)
```

Over a copy of the golden's `src` (`uv run --no-project --with httpx --with
pydantic --with typing_extensions python -I …`), neither binds:

```text
create_item TypeError: missing a required argument: 'request'
create_item_live TypeError: missing a required argument: 'request'
```

crozier's `reference.md` passes the docstring's `request=SingleItem(…)` (and
`SingleLiveItem(…)`), with the `from fern.collections.items import …` line the
values need, so its documented call binds. `webflow_v2_matches_fern_output`
holds `reference.md` to the golden through this departure; its lines are
pinned in `tests/fixtures/departures-ledger.tsv`.

## Docstrings, bare calls and shared imports

Three downloaded documents show a download whose docstring call omits what its own
method requires. Their stored trees (the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) were read with `ast`: each docstring's `client.…` call was held
against the parameters without a default of the method that carries it.

```text
e8fabbe0  files.export                              missing format
fba16690  export.table                              missing format
62810d85  import_export.export_an_application       missing app_name, app_owner, organization_id
d1b013a8  security_ai_assistant_api.chat_complete   missing connector_id, messages, persist
```

The sync and async clients each fail alike. The same check over crozier's output finds
no call that does not bind, in 66, 118, 124 and 42 docstring calls.

In `62810d85` and `d1b013a8` Fern's call holds nothing at all
(`client.import_export.export_an_application()`), and in `d1b013a8` crozier's import
line names the classes of the values it passes beside `FernApi`. The rule reads both. A
call that `unsatisfied-body-example-arguments` or `optional-raw-body-example-argument`
explains stays theirs, a required file part stays
`multipart-object-required-file-example`'s, and a call holding nothing whose missing
arguments include a typeless value stays `typeless-body-required-arguments`'s
(`worked_examples::typeless_body_values_keep_required_arguments`).

The journeys
`comparison_rules::a_download_passes_its_required_query_enum_in_docstrings`,
`comparison_rules::a_call_left_without_any_argument_is_explained` and
`comparison_rules::an_import_the_omitted_arguments_alone_use_is_explained` hold the
rule, each with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:e8fabbe0db83/wildcard-download-docstring-omits-required-query`,
`output:fba16690827d/wildcard-download-docstring-omits-required-query`,
`output:62810d853fc3/omitted-required-arguments-bare-call` and
`output:d1b013a83576/omitted-required-arguments-trimmed-import`.
