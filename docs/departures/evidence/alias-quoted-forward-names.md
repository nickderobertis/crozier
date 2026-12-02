# `alias-quoted-forward-names`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`golden-runtime-failures.tsv`,
`output:57c5f7cf776d/typeadapter-not-fully-defined-documents` and
`output:b31aecaefae2/model-not-fully-defined-query-request`).

## The documents

The registered golden `cradl`
([`tests/fixtures/corpus-sources/cradl/openapi.json`](../../../tests/fixtures/corpus-sources/cradl/openapi.json))
declares `groundTruthList`, an `anyOf` of two arrays of inline objects whose
`value` may again be a `groundTruthList`; `Document`, `Documents` and the
request bodies hold ground-truth items whose `value` names it through an
`anyOf` of their own. The registered golden `helixdb-http-api`
([`tests/fixtures/corpus-sources/helixdb-http-api/openapi.json`](../../../tests/fixtures/corpus-sources/helixdb-http-api/openapi.json))
declares `QueryParameterValue`, an `anyOf` whose array and map members hold
`QueryParameterValue`, and the discriminated union `QueryRequest`, whose
variants' `parameters` is `QueryParameters`, a map of it.

## What the certified pair writes

The goldens' trees are Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0.
The cyclic alias writes the names of its cycle as strings, and the model that
reaches it through another alias passes none of them:

```text
$ sed -n 10,11p tests/fixtures/cradl/expected/src/fern/types/ground_truth_list.py
GroundTruthList = typing.Union[
    typing.List["GroundTruthListZeroItem"], typing.List[typing.List["GroundTruthListOneItemItem"]]
$ grep -n 'update_forward_refs(' tests/fixtures/cradl/expected/src/fern/types/document_ground_truth_item.py
36:update_forward_refs(DocumentGroundTruthItem)
$ grep -n 'update_forward_refs(' tests/fixtures/helixdb-http-api/expected/src/fern/types/query_request.py
53:update_forward_refs(QueryRequest_Read)
54:update_forward_refs(QueryRequest_Write)
```

Pydantic resolves those strings in the namespace of the model whose field
names the alias, where no such name is defined, so the model is never fully
defined. Run against copies of those trees with Pydantic 2.14.4 and httpx
installed:

```text
$ cd cradl/src && python -c "from fern.types import Documents; from fern.core.pydantic_utilities import parse_obj_as; parse_obj_as(Documents, {'documents': []})"
pydantic.errors.PydanticUserError: `TypeAdapter[<class 'fern.types.documents.Documents'>]` is not fully defined; you should define `<class 'fern.types.documents.Documents'>` and all referenced types, then call `.rebuild()` on the instance.
$ cd helixdb/src && python -c "from fern.types import QueryRequest_Read; QueryRequest_Read.model_validate({'request_type': 'read', 'query': {'read': {'queries': []}}, 'parameters': {'a': [1]}})"
pydantic.errors.PydanticUserError: `QueryRequest_Read` is not fully defined; you should define `QueryParameterValue`, then call `QueryRequest_Read.model_rebuild()`.
```

Importing all of `fern.types` and calling `model_rebuild(raise_errors=True)` on
every exported model finds 7 models of cradl's tree not fully defined (each
`name 'GroundTruthListZeroItem' is not defined`) and 4 of helixdb's (each
`name 'QueryParameterValue' is not defined`).

## What crozier writes

Each such name is imported at the bottom of the model's module and passed to
its call; every other line is Fern's:

```text
$ crozier generate python --spec tests/fixtures/corpus-sources/cradl/openapi.json \
    --output cradl --package-name fern --no-config
$ tail -5 cradl/src/fern/types/documents_documents_item_ground_truth_item.py
update_forward_refs(
    DocumentsDocumentsItemGroundTruthItem,
    GroundTruthListOneItemItem=GroundTruthListOneItemItem,
    GroundTruthListZeroItem=GroundTruthListZeroItem,
)
$ cd cradl/src && python -c "from fern.types import Documents; from fern.core.pydantic_utilities import parse_obj_as; print(parse_obj_as(Documents, {'documents': []}))"
consent_id=None documents=[] next_token=None dataset_id=None sort_by=None order=None
$ crozier generate python --spec tests/fixtures/corpus-sources/helixdb-http-api/openapi.json \
    --output helixdb --package-name fern --no-config
$ tail -6 helixdb/src/fern/types/query_request.py
update_forward_refs(
    QueryRequest_Read, QueryParameterTypeArray=QueryParameterTypeArray, QueryParameterValue=QueryParameterValue
)
update_forward_refs(
    QueryRequest_Write, QueryParameterTypeArray=QueryParameterTypeArray, QueryParameterValue=QueryParameterValue
)
```

The same `model_rebuild(raise_errors=True)` sweep finds no incomplete model in
either of crozier's trees. Each added name is outside the model's own cycle
(the names of that cycle are already passed), so it cannot reach the model's
module and its bottom import closes no import cycle. Generating every
registered corpus source in both enum modes adds names only to these two
goldens' models: cradl's four ground-truth items and helixdb's `QueryRequest`,
`ReadQueryRequest` and `WriteQueryRequest`.

## The rule

`quoted_names::alias_quoted_forward_names` is a region rule over a module's
trailer, from the first line the two sides differ at to the end of the file. It
applies only where both trailers hold nothing but `from .module import Name`
statements and `update_forward_refs(…)` calls, crozier's imports are Fern's
plus single-name imports of names their module defines, each such name is
written as a string by an alias module Fern's own file reaches through alias
modules alone, and crozier's calls are Fern's, target for target, plus
`Name=Name` keywords of exactly those names. Blank lines are not compared. Its
unit tests refuse a name no reached alias quotes, a keyword whose value is not
the name, an import never passed, an import of a name its module does not
define, a file reaching no alias, and a trailer with nothing added. The
crozier-e2e journeys
`gap_ledger_runtime::sdk_env_a_model_reaching_a_quoted_alias_through_aliases_validates`
(cradl's shape) and
`gap_ledger_runtime::sdk_env_a_union_wrapper_reaching_a_self_recursive_alias_validates`
(helixdb's) generate one small document each and validate a nested payload.
