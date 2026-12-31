# Alias request reference contradicts the generated method

The independent [Manifest Cabinet source](../../fern-measurements/superseded-fixtures/request-alias/openapi.yml)
uses a pure component alias of an object with required `ticket` and optional,
documented `caption`. It recreates the alias body shape without other inputs.
It is retained as a test input, not as a hand-written proof: registered
`openiap-opencore` (corpus row 4203) now proves the alias body arm against a
real specification.
The committed renewed [search](../../openapi-surface/witness-search-request-alias/README.md)
finds no complete witness in its bounded source walk; it claims no real witness.

Both complete certified trees use Fern CLI 5.163.1 and
`fernapi/fern-python-sdk` 5.41.3, package `fern`, project
`default_package_name`, with `python-enums` and `literals` respectively. Their
pins and canonical digests live beside the trees. No golden is edited.

The generated sync and async method signatures take `ticket`, `caption` and
`request_options`. The certified reference instead advertises `request:
TitleAlias` (`reference.md` line 39 of both trees). The [executed proof](request-alias-reference-parameters.py)
imports each actual SDK and binds that advertised keyword using `bind_partial`,
isolating the absent keyword from the separately required ticket. Re-run over
both trees at the new pair, each exits 0 and both classes report:

```text
got an unexpected keyword argument 'request'
```

The actual sync and async methods accept flattened arguments and transmit
`{"caption": "compass", "ticket": 7}` through the local HTTP transport. An
unexpected `request` call fails before the handler; the subsequent valid call
recovers. Generated usage examples already use the accepted arguments and stay
matched. Only the reference parameter blocks are corrected, retaining the
actual types and property description: crozier's `reference.md` writes, from
line 39, `**ticket:** `int`` and `**caption:** `typing.Optional[str]` — Shown
on cabinet labels.` in place of Fern's one `request` block; over crozier's
trees in both modes the proof exits 0 with `corrected caption binds` for both
classes.

Reproduce either certified mode (substitute its tree path for SDK):

```sh
python docs/departures/evidence/request-alias-reference-parameters.py SDK/src --reference SDK/reference.md --expected invalid
```

The generated crozier tree runs the same proof with `--expected valid` in
`sdk_env_alias_body_reference_matches_the_actual_flattened_signature`.
The departure rule requires an actual object alias, a flattened JSON request,
the actual signature, and matching parameter descriptions read from the raw
method. It uses the emitter's reference formatting helpers. An unexplained
type, description, extra parameter or unrelated file change still fails.

## A shared model retained after method-name collapse

The same standing defect occurs without an alias. The independent
[Orchard Label Register measurement](../../fern-measurements/handed-off/remeasure/json-ref-body-kept-whole/openapi.yml)
posts one object schema from two operations sharing a method name. The certified
pair retains and exports `LabelRegistration`, spreads `label` into the winning
method, sends no explicit content-type, and advertises `**request:**
LabelRegistration` in `reference.md`. crozier retains that model and wire shape,
but documents `**label:** str`, the argument its method accepts.

The [binding proof](../../../crates/crozier-e2e/tests/e2e/remeasure_reference.py)
imports the actual certified SDK and binds the advertised keyword on both
clients. The committed
[result](../../fern-measurements/handed-off/remeasure/json-ref-body-kept-whole/runtime.txt)
shows `got an unexpected keyword argument 'request'` for both. Reproduce with:

```sh
PYTHONDONTWRITEBYTECODE=1 uv run --locked python crates/crozier-e2e/tests/e2e/remeasure_reference.py docs/fern-measurements/handed-off/remeasure/json-ref-body-kept-whole/fern-expected/src
```

The standing ruling against documentation contradicting generated code applies.
The existing departure now also recognizes the retained object's actual fields,
still requiring matching signature types, JSON wire fields and descriptions.
`remeasure_collapsed_body_keeps_the_shared_model_and_documents_accepted_fields`
drives crozier over the measurement and compares the complete certified tree;
changing the corrected parameter's type remains an unexplained mismatch.

## Fields the method writes through the converter or renames

Guardian's `PolicyConfig` and `Schema` (`hashgraph/guardian` at `e585ead1`) reach
the same defect through three shapes the first form of the rule did not read: a
wire field written `"policyTopics": convert_and_respect_annotation_metadata(`
whose variable is on the next line's `object_=`; a reserved-word field (`uuid_`
on the model, `hash_` on the method); and a path parameter sharing a model
field's name (`topic_id`), which keeps its own block on both sides and is no part
of the spread.

## A field-less model the method never takes

Guardian's `record_api_stop_running` and five sibling record operations post the
field-less `Object` as `json={}`. The certified `reference.md` advertises
`**request:** `Object``, but their signature is `(self, policy_id: str, *,
request_options=None)`. Binding `request={}` to that signature on each certified
tree raises the same `got an unexpected keyword argument 'request'`; without it
the call binds. crozier writes no block, so the departure recognises only a
model with no field of its own or from a base, a method sending the literal
`json={}`, and a following parameter block written unchanged:
`alias_reference_correction_drops_a_fieldless_models_request_block` keeps those
controls failing when a model gains a field or the following block changes.

## A URL-encoded form body (#1055)

couriourc's and swagger-faker's form operations send a shared object schema as
`application/x-www-form-urlencoded`, which the generated method flattens into
arguments exactly as it does a JSON body. The certified pair (Fern CLI
5.216.0, `fernapi/fern-python-sdk` 5.42.0, through
`tools/fern-goldens/fern-references.py generate departure-evidence`) generated
the crozier-authored `URLENCODED_FORM_REFERENCE` document of
[`gap_ledger_departures_c2.rs`](../../../crates/crozier-e2e/tests/e2e/gap_ledger_departures_c2.rs).
Binding the parameters each tree's `reference.md` documents for `submit_form`
to the generated method with `inspect.signature(...).bind`:

```text
== the pair
reference.md documents: ['request']
the method accepts:     ['data', 'slice', 'string']
bind: TypeError: got an unexpected keyword argument 'request'
== crozier
reference.md documents: ['data', 'slice', 'string']
the method accepts:     ['data', 'slice', 'string']
bind: ok
```

The rule holds for a `data={` body only under the
`application/x-www-form-urlencoded` content type
(`alias_reference_correction_requires_the_actual_alias_signature_json_and_descriptions`);
the journey is
`a_flattened_urlencoded_forms_reference_rows_are_the_request_alias_departure`.
`crozier compare` against that tree, and against both documents' certified
trees in both enum modes, matches.

The committed measurement for #1055 is `docs/fern-measurements/worked-examples/urlencoded-form-reference/`: the certified pair's tree in both enum modes (Fern CLI 5.216.0, fern-python-sdk 5.42.0), held whole by the `worked_examples` journey of that case and recorded in the departures ledger.

## Byte-match ledger gaps it closes at the certified pair

Closeout re-took each gap below on crozier at `e6dedc24d9` (`cargo build
--release`) against the certified-tree store's Fern tree at Fern CLI 5.216.0 /
fern-python-sdk 5.42.0, from a scratch directory outside the checkout whose
`crozier.yml` names the retained document and whose `reference.command` copies
the stored tree: `crozier compare crozier.yml --diff-dir diffs --json
report.json`. Each mode now matches, and this departure accounts for the lines
that differed ([the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)).

| gap | document | mode | exit | files compared | differing | this departure's occurrences |
| --- | --- | --- | --- | --- | --- | --- |
| `output:3e72b04d9e7d/form-reference-documents-whole-request` | couriourc/openapi-server/openapi.json (`3e72b04d9e7d`) | python-enums | 0 | 82 | 0 | 1 (reference.md:764) |
| `output:3e72b04d9e7d/form-reference-documents-whole-request` | couriourc/openapi-server/openapi.json (`3e72b04d9e7d`) | literals | 0 | 81 | 0 | 1 (reference.md:764) |
| `output:61ee364c4204/form-reference-documents-whole-request` | reeli/swagger-faker/source/openapi.json (`61ee364c4204`) | python-enums | 0 | 82 | 0 | 1 (reference.md:764) |
| `output:61ee364c4204/form-reference-documents-whole-request` | reeli/swagger-faker/source/openapi.json (`61ee364c4204`) | literals | 0 | 81 | 0 | 1 (reference.md:764) |

## A query parameter between the fields

An SMB endpoint (sha256 prefix `5522f4a1`, `POST /api/smb-share/smb/write`) flattens its
body into `filepath`, `smb_host` and more, with the query parameter `dependencies`
between them. The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk
5.42.0) documents `**request:**` for `write_file`, whose signature has no `request`. The
rule accepts the run of rows only where each is a parameter of the method and the rows
Fern also lists keep their text and place.

The journey `comparison_rules::a_reference_lists_the_fields_around_a_query_parameter`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:5522f4a1924e/request-parameter-row-with-query-between-fields`.
