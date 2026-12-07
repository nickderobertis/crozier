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
