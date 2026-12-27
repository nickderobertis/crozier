# Spec-pool `union-nullable` group: resolutions and comparison evidence

Evidence for the `spec-pool-fixes-union-nullable` node: the thirteen union and
nullability root causes the spec-pool witness search found (19 rows over 11
document hashes), each cause's resolution, and the comparisons run at the
certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0). It is a
point-in-time record: nothing re-runs it. No file here holds Fern output;
diffs were read and discarded, and only paths, line numbers, counts and
attributions are kept.

## Causes and resolutions

Generator fixes are in `bfa6cc02bc`; the departure extension is
`fd954e8fea`; `fe9a189d93` pins the new cases in
`tools/ci/suite-cases/pins/crozier-e2e-test.txt`; `282fbb8c3a` records the
two changed arms in the census's blind-region case table (`hoist_union_variant`
case 2e, and `prop_type_ref` case 18 now admitting `nullable: true`), and
`fb06796d6e` is the `just census-repin` over the result. Every journey named is in
`crates/crozier-e2e/tests/e2e/spec_pool_union_nullable.rs`, runs in both enum
modes over a document written for its shape, and its asserted output was
checked against a Fern run of that same document at the certified pair.

| # | Cause (rows) | Resolution | Commit | e2e journey |
|---|---|---|---|---|
| 1 | `allof-anyof-branch-property-later-member-override-ignored` (mcuapi) | matches the pair | `bfa6cc02bc` | `a_later_allof_member_retypes_a_property_the_union_lends` |
| 2 | `oneof-branch-allof-ref-parent-properties-not-merged` (hearthchain) | known Fern bug, matched (`docs/matching.md`, "Parents of overriding union branches"): not an easy fix, so no departure | `bfa6cc02bc` | `parents_of_overriding_branches_lend_their_fields_after_every_branch` |
| 3 | `nullable-anyof-allof-scalar-alias-subclassed` (Waves) | matches the pair | `bfa6cc02bc` | `a_nullable_pair_around_a_scalar_allof_is_the_optional_alias` |
| 4 | `response-array-inline-object-item-nullable-dropped` (ChilliCream ×2) | matches the pair | `bfa6cc02bc` | `a_nullable_inline_response_item_stays_optional_in_its_list` |
| 5 | `discriminated-variant-outer-required-base-fields-optional` (PeerTube ×2) | already matched at the base: absorbed by the `allof` group's required-promotion fix (`3cdf4ae598`); pinned here | `3cdf4ae598` (pin `bfa6cc02bc`) | `an_outer_required_makes_a_variants_inherited_fields_required` |
| 6 | `union-member-described-allof-scalar-ref-hoisted-model` (PeerTube ×2) | matches the pair, worked call included | `bfa6cc02bc` | `a_union_member_annotating_a_scalar_ref_is_that_alias` |
| 7 | `path-union-uuid-member-lowered-str-converted` (PeerTube ×2) | matches the pair | `bfa6cc02bc` | `a_uuid_path_union_member_is_sent_unconverted` |
| 8 | `nullable-sole-allof-ref-property-hoisted` (freee ×2) | matches the pair | `bfa6cc02bc` | `a_nullable_sole_allof_ref_property_is_the_optional_component` |
| 9 | `allof-parent-use-keeps-variant-discriminant` (freee ×2) | matches the pair | `bfa6cc02bc` | `an_allof_parent_of_stripped_variants_drops_their_tag` |
| 10 | `allof-scalar-ref-anyof-pattern-member-subclassed` (lqepoch) | matches the pair | `bfa6cc02bc` | `an_any_of_of_patterns_constrains_the_scalar_alias` (and the `allof` group's `an_any_of_constrained_scalar_allof_is_documented_by_its_target` gains its full-schema twin) |
| 11 | `own-property-overridden-by-allof-oneof-branch-merge` (lqepoch) | known Fern bug, matched (`docs/matching.md`, "Own properties an allOf union's branches restate"): not an easy fix, so no departure | `bfa6cc02bc` | `own_properties_keep_their_place_typed_by_the_first_branch` |
| 12 | `discriminated-variant-parent-restated-properties-kept` (OmniTrust) | matches the pair | `bfa6cc02bc` | `a_variant_leaves_base_restated_fields_to_the_base` |
| 13 | `discriminated-variant-allof-of-parent-wrapped-as-value` (OmniTrust) | catalogued departure: the existing `self-aliased-variant-value` (an obvious Fern defect, its wrapper parsing no declared payload) extended to the inheritance spelling; crozier's output is unchanged, the rule now recognises it | `fd954e8fea` | `a_subtype_adding_nothing_keeps_the_tag_only_wrapper`; the rule's `self_aliased_variant_value_holds_on_an_inheritance_union` |

Cause 13's evidence (the pair's `MappedField` rejects both declared payloads,
crozier's parses them) is in
[`../../departures/evidence/self-aliased-variant-value.md`](../../departures/evidence/self-aliased-variant-value.md#the-inheritance-spelling).
The departure is catalogued in `assets/departures.yml` (rule
`src/departures/self_aliased_variant.rs`). Its OmniTrust ledger rows are
deferred to the closeout node by **manager ruling a58** (reply to question
`c-220bde1e9a3fb74d8f5fae755ed4bee3`): `tests/fixtures/departures-ledger.tsv`
admits rows only for a committed comparison tree, no committed tree carries the
inheritance spelling, and the closeout owns registering OmniTrust
`144ccbe10cca` as a golden and its ledger rows; this node commits no
departure-evidence Fern tree. The two branch-head comparisons apply the
departure there:

- `144ccbe10cca` python_enums: `crozier compare` exit 0, matched, 182 files,
  15 departures applied, among them
  `self-aliased-variant-value src/fern/types/mapped_field.py:1`
  ([run](compare-runs/144ccbe10cca-python_enums.md));
- `144ccbe10cca` literals: exit 0, matched, 181 files, 16 departures applied,
  among them `self-aliased-variant-value src/fern/types/mapped_field.py:1`
  ([run](compare-runs/144ccbe10cca-literals.md)).

**Registered at closeout (2026-12-27)** as corpus row 7312 `omnitrust-authority-v2`, whose
rows are now in `tests/fixtures/departures-ledger.tsv`
([record](../../byte-match-ledger-measurements/README.md#goldens-registered-2026-12-27)). As
planned here, the rows the closeout adds once OmniTrust is registered are, in the ledger's
`comparison`, `golden`, `file`, `line`, `departure` columns, with `<expected>`
the packaged python-enums golden tree it registers and `<literals>` its
literals overlay (whose row names the owning tree as `golden`: `<expected>`
where the overlay inherits the file, the overlay where it carries its own):

```text
<expected>	<expected>	src/fern/types/mapped_field.py	1	self-aliased-variant-value
<literals>	<expected or literals>	src/fern/types/mapped_field.py	1	self-aliased-variant-value
```

beside the registration's other departure rows, which `just
departures-ledger <expected> <literals>` records in one pass. The id's
existing rows (the Komga golden's `search_operator_boolean.py` and
`search_operator_date.py`) are unchanged and still pass.

Each journey fails against the base binary (`3cdf4ae598`, built in a scratch
worktree and named by `CARGO_BIN_EXE_crozier`) except
`an_outer_required_makes_a_variants_inherited_fields_required` (cause 5,
already fixed there) and `a_subtype_adding_nothing_keeps_the_tag_only_wrapper`
(cause 13, whose crozier output the change leaves alone; its rule test fails
at the base). Their full-schema twins and the `allof` group's newly twinned
journey pass (`--run-ignored only`, 14 of 14).

### Cause 8 in a form body

Cause 8's fix also reaches `tests/generation.rs`'s
`consent_shapes_drive_the_form_convert_and_documentation_dict_paths`, whose
urlencoded field `subject: {allOf: [$ref UserClaim], nullable: true}` it had
pinned as crozier's old hoisted `typing.Optional[TokenRequestSubject]`. Fern
at the certified pair, run on that test's own document under the Fern
generation lock (read, not kept), types the field
`annotation=typing.Optional[UserClaim]` in the form body's converter call and
writes no `TokenRequestSubject` type; no committed golden carries the shape in
a form body, and `registered-literals-hashgraph-guardian-63ba2735` pins it in a
`$ref`'d JSON body (`vc_document: typing.Optional[SubjectDto]`). The test
follows the pair (`e63eabd011`).

### How the matched rules were measured

Where the rows left a rule open, authored documents were generated by Fern
at the certified pair (under the host's Fern generation lock) and read, not
kept:

- `uuid` path members: an inline or referenced `format: uuid` member, with or
  without `pattern`, `minLength` or `maxLength`, is interpolated unconverted;
  an inline or referenced `date-time` or `int64` member is converted.
- Parents of overriding branches: a branch that restates nothing of its
  parent lends only its own properties; overriding branches' parents lend
  theirs after every branch, with their `required`; a parent typing a
  property otherwise than an earlier parent did stops the lending (itself and
  every later parent), while one differing only in its description does not.

## Spec-pool document comparisons

At the branch head every document matches in both modes: see
[below](#at-the-branch-head-together-with-the-examples-and-multipart-misc-groups).
The per-run files and the first table record the group on its own, before the
other groups' fixes landed.

Each of those runs is `crozier compare` (release build of `455ec6ae4a`,
the merge of `main` at `d7d31cdf45` into this branch) of one pool
document in one mode against its certified pair tree
`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/<sha>/<mode>/tree`,
with the corpus naming:

```yaml
reference:
  command: cp -R '<certified tree>/.' "$CROZIER_REFERENCE_OUTPUT"
generators:
  python:
    spec: <the pool document's path in its tree>
    output: ./out
    enum-type: python-enums        # or literals
    package-name: fern
    project-name: default_package_name
```

| Document (sha) | Mode | Status | Compared | Differing | Only ref. | Only crozier | Departures applied | Lines naming a union-nullable cause | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| mcuapi `57bc04923378` | python_enums | matched | 127 | 0 | 0 | 0 | 13 | 0 | [run](compare-runs/57bc04923378-python_enums.md) |
| mcuapi `57bc04923378` | literals | matched | 126 | 0 | 0 | 0 | 14 | 0 | [run](compare-runs/57bc04923378-literals.md) |
| hearthchain `4fbb31b4d457` | python_enums | mismatched | 236 | 7 | 0 | 0 | 63 | 0 | [run](compare-runs/4fbb31b4d457-python_enums.md) |
| hearthchain `4fbb31b4d457` | literals | mismatched | 235 | 7 | 0 | 0 | 64 | 0 | [run](compare-runs/4fbb31b4d457-literals.md) |
| Waves `09465bcdf6ce` | python_enums | mismatched | 344 | 5 | 0 | 0 | 63 | 0 | [run](compare-runs/09465bcdf6ce-python_enums.md) |
| Waves `09465bcdf6ce` | literals | mismatched | 343 | 5 | 0 | 0 | 64 | 0 | [run](compare-runs/09465bcdf6ce-literals.md) |
| ChilliCream NET9 `479a98349c25` | python_enums | matched | 75 | 0 | 0 | 0 | 48 | 0 | [run](compare-runs/479a98349c25-python_enums.md) |
| ChilliCream NET9 `479a98349c25` | literals | matched | 74 | 0 | 0 | 0 | 49 | 0 | [run](compare-runs/479a98349c25-literals.md) |
| ChilliCream NET10 `6481894358eb` | python_enums | matched | 76 | 0 | 0 | 0 | 48 | 0 | [run](compare-runs/6481894358eb-python_enums.md) |
| ChilliCream NET10 `6481894358eb` | literals | matched | 75 | 0 | 0 | 0 | 49 | 0 | [run](compare-runs/6481894358eb-literals.md) |
| PeerTube `97ef59ca8e5b` | python_enums | mismatched | 477 | 23 | 0 | 0 | 156 | 0 | [run](compare-runs/97ef59ca8e5b-python_enums.md) |
| PeerTube `97ef59ca8e5b` | literals | mismatched | 476 | 23 | 0 | 0 | 157 | 0 | [run](compare-runs/97ef59ca8e5b-literals.md) |
| PeerTube `1d8adb143207` | python_enums | mismatched | 477 | 23 | 0 | 0 | 149 | 0 | [run](compare-runs/1d8adb143207-python_enums.md) |
| PeerTube `1d8adb143207` | literals | mismatched | 476 | 23 | 0 | 0 | 150 | 0 | [run](compare-runs/1d8adb143207-literals.md) |
| freee `8f4005a727bd` | python_enums | mismatched | 314 | 7 | 0 | 0 | 134 | 0 | [run](compare-runs/8f4005a727bd-python_enums.md) |
| freee `8f4005a727bd` | literals | mismatched | 313 | 7 | 0 | 0 | 135 | 0 | [run](compare-runs/8f4005a727bd-literals.md) |
| freee `08b02606a14c` | python_enums | mismatched | 323 | 7 | 0 | 0 | 134 | 0 | [run](compare-runs/08b02606a14c-python_enums.md) |
| freee `08b02606a14c` | literals | mismatched | 322 | 7 | 0 | 0 | 135 | 0 | [run](compare-runs/08b02606a14c-literals.md) |
| lqepoch `de9197232b2e` | python_enums | matched | 180 | 0 | 0 | 0 | 20 | 0 | [run](compare-runs/de9197232b2e-python_enums.md) |
| lqepoch `de9197232b2e` | literals | matched | 179 | 0 | 0 | 0 | 21 | 0 | [run](compare-runs/de9197232b2e-literals.md) |
| OmniTrust `144ccbe10cca` | python_enums | matched | 182 | 0 | 0 | 0 | 15 | 0 | [run](compare-runs/144ccbe10cca-python_enums.md) |
| OmniTrust `144ccbe10cca` | literals | matched | 181 | 0 | 0 | 0 | 16 | 0 | [run](compare-runs/144ccbe10cca-literals.md) |

[`compare-runs.tsv`](compare-runs.tsv) holds the same rows. Before the change,
every one of the 22 runs was `mismatched`; mcuapi, both ChilliCream documents,
OmniTrust (through `self-aliased-variant-value`) and lqepoch now match
outright. lqepoch's last differing files were all `naming-remote:` rows, which
`main`'s naming-remote fix (`880142c625`, #1162) closed; at `93a851e20c`,
before that merge, it compared 189/188 files with 11/10 differing, 17 only in
the reference and 9 only in crozier, none naming this group's identifiers.
Every other run's counts are unchanged by the merge. At `455ec6ae4a` (the
merge of `main` at `d7d31cdf45`, #1153's `nullable-object-variant-example`
departure and its `src/ir.rs`/`src/refs.rs`/`src/emit.rs` changes) every one
of the 22 runs has the same status, counts, differing and one-sided file set
and applied departure list (id, file and line) as at `736e0c3b94`, and still 0
changed lines naming this group's identifiers.

All 22 were run once more at `b5357bbd1b`, which differs from `455ec6ae4a`
only in census tables, their timing record and this report: every run's exit
code, status, counts, differing files and applied departures equal its run
file here.

After the merge of `main` at `56acfcc3d8` (`ea780629af`: #1172's search
records, #1168's budget history and #1177's Cortexware fixes, whose only
generator change is `src/emit.rs`'s worked-example handling of an untyped
`{}`), all 22 were run again on a build of that merge. Every run's exit code,
status, counts, differing files and applied departures (id, file and line)
equal its run file here. Each of the 22 trees that build generates is also
byte-identical to the one the pre-merge head `4cfc334bcf` generates, so the
line checks in the run files stand.

### At the branch head, together with the `examples` and `multipart-misc` groups

`3f8e7987fd` merges `main` at `d8a71b0036`, which carries both groups' fixes
(#1159, #1161). `crozier compare` ran on an `e2e`-profile build of that merge
over this group's documents and the `examples` group's, 16 documents in both
modes ([`merged-compare-runs.tsv`](merged-compare-runs.tsv)). **All 32 exit 0,
`matched`**: no file differs or is one-sided, so nothing is left to attribute.
Every remaining difference the earlier runs in this section report belonged to
another group and is closed by that group's fix.

| Document (sha) | Mode | Group | Status | Compared | Differing | Only ref. | Only crozier | Departures applied |
|---|---|---|---|---|---|---|---|---|
| mcuapi `57bc04923378` | python_enums | union-nullable | matched | 127 | 0 | 0 | 0 | 13 |
| mcuapi `57bc04923378` | literals | union-nullable | matched | 126 | 0 | 0 | 0 | 14 |
| hearthchain `4fbb31b4d457` | python_enums | both | matched | 236 | 0 | 0 | 0 | 93 |
| hearthchain `4fbb31b4d457` | literals | both | matched | 235 | 0 | 0 | 0 | 94 |
| Waves `09465bcdf6ce` | python_enums | both | matched | 344 | 0 | 0 | 0 | 66 |
| Waves `09465bcdf6ce` | literals | both | matched | 343 | 0 | 0 | 0 | 67 |
| ChilliCream NET9 `479a98349c25` | python_enums | union-nullable | matched | 75 | 0 | 0 | 0 | 48 |
| ChilliCream NET9 `479a98349c25` | literals | union-nullable | matched | 74 | 0 | 0 | 0 | 49 |
| ChilliCream NET10 `6481894358eb` | python_enums | union-nullable | matched | 76 | 0 | 0 | 0 | 48 |
| ChilliCream NET10 `6481894358eb` | literals | union-nullable | matched | 75 | 0 | 0 | 0 | 49 |
| PeerTube (bastyon) `97ef59ca8e5b` | python_enums | both | matched | 477 | 0 | 0 | 0 | 170 |
| PeerTube (bastyon) `97ef59ca8e5b` | literals | both | matched | 476 | 0 | 0 | 0 | 171 |
| PeerTube `1d8adb143207` | python_enums | both | matched | 477 | 0 | 0 | 0 | 164 |
| PeerTube `1d8adb143207` | literals | both | matched | 476 | 0 | 0 | 0 | 165 |
| freee `8f4005a727bd` | python_enums | both | matched | 314 | 0 | 0 | 0 | 135 |
| freee `8f4005a727bd` | literals | both | matched | 313 | 0 | 0 | 0 | 136 |
| freee `08b02606a14c` | python_enums | both | matched | 323 | 0 | 0 | 0 | 135 |
| freee `08b02606a14c` | literals | both | matched | 322 | 0 | 0 | 0 | 136 |
| lqepoch `de9197232b2e` | python_enums | union-nullable | matched | 180 | 0 | 0 | 0 | 20 |
| lqepoch `de9197232b2e` | literals | union-nullable | matched | 179 | 0 | 0 | 0 | 21 |
| OmniTrust `144ccbe10cca` | python_enums | union-nullable | matched | 182 | 0 | 0 | 0 | 15 |
| OmniTrust `144ccbe10cca` | literals | union-nullable | matched | 181 | 0 | 0 | 0 | 16 |
| wallet `f0df0b54fdeb` | python_enums | examples | matched | 252 | 0 | 0 | 0 | 13 |
| wallet `f0df0b54fdeb` | literals | examples | matched | 251 | 0 | 0 | 0 | 14 |
| trigger.dev `6f90f61d7598` | python_enums | examples | matched | 289 | 0 | 0 | 0 | 36 |
| trigger.dev `6f90f61d7598` | literals | examples | matched | 288 | 0 | 0 | 0 | 37 |
| trigger.dev `441161111493` | python_enums | examples | matched | 365 | 0 | 0 | 0 | 36 |
| trigger.dev `441161111493` | literals | examples | matched | 364 | 0 | 0 | 0 | 37 |
| OpenMeter cloud `e38935942578` | python_enums | examples | matched | 483 | 0 | 0 | 0 | 139 |
| OpenMeter cloud `e38935942578` | literals | examples | matched | 482 | 0 | 0 | 0 | 140 |
| OpenMeter `ec733eac0c7c` | python_enums | examples | matched | 518 | 0 | 0 | 0 | 139 |
| OpenMeter `ec733eac0c7c` | literals | examples | matched | 517 | 0 | 0 | 0 | 140 |

The `examples` and `union-nullable` groups had both changed the example a body
field is worked with, in `src/ir.rs`; the merge keeps both. #1159's holds for an
alias of, or a `$ref` to, an unexampled union; this group's holds for an inline
union whose first member annotates a scalar `$ref`. No property is both, so
neither replaces the other's value. #1161's changes touch other functions.

### Attribution of what differed at `455ec6ae4a`

Everything below was another group's and matches at the branch head (above).

Every differing or one-sided file in every run is named by some spec-pool
group's row (no run has an unattributed file; each run file lists the rows by
file). Changed lines naming an identifier of this group's causes (the hoisted
or merged types, fields and annotations each cause concerns) number 0 in every
run. Where a `union-nullable` row also names a still-differing file, its
changed lines are other groups' causes:

- hearthchain: every `client.py`/`reference.md` change is a worked call
  (`examples:` rows); `types/transaction_lsf.py` matches.
- Waves: `asset="…"` omitted from `get_multiple_balances`' call is
  `examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised`; the
  `id` query typing in `transactions` is
  `multipart-misc:query-array-items-ref-to-parameter-object`;
  `types/waves_or_asset_id.py` matches.
- PeerTube: `abuse_id`/`comment_id`/`playlist_id: Id` and `username:
  Username` are `multipart-misc:property-pointer-to-bare-ref-keeps-alias`;
  the optional OAuth `request` is
  `multipart-misc:form-union-body-required-undeclared-optional`; the
  JSON-encoded parts are the two multipart rows; `category_one_of`,
  `licence_one_of`, `language_one_of` and `video_id=42` calls are
  `examples:query-oneof-first-ref-member-example` and
  `examples:described-allof-scalar-ref-example-lost`. No path parameter is
  converted, `get_o_auth_token_request.py` differs only by `username`, and
  `add_video_playlist_video` passes the pair's uuid.
- freee: the `reporting_section_ids` typing in `cost_budgets`,
  `periodic_sales` and `sales_schedules` is
  `multipart-misc:query-allof-ref-array-alias-not-exploded`; the remaining
  client and `reference.md` changes are the `allof` group's matched union-body
  bug and `examples:allof-body-example-keyword-order`;
  `basic_line_detail.py`, `basic_line_params.py`, `cost_budget_detail.py` and
  `get_periodic_sale_response.py` match.
- freee: `periodic_sales/raw_client.py` is the `reporting_section_ids`
  typing too, the one differing file no row's `files` column names.
- lqepoch: matches outright (see above).

## Reachable goldens

The fixes live in `src/ir.rs` and `src/example_values.rs`, which every
golden's generation passes through, and in `src/departures/`, which every
comparison applies, so every compared golden is in scope: all 1547 in
`tests/fixtures/compared-goldens.json`.

**Revision.** Every comparison below ran the generator at `3f8e7987fd`, the
merge of `main` at `d8a71b0036` into this branch, so this group's fixes are
proven together with everything merged before it; the commits after it change
only census tables and this report, neither of which generation reads.
Earlier runs at `6ce1769e75`, `a87a19f646`, `ea780629af`, `455ec6ae4a`, `736e0c3b94` and `93a851e20c` gave the same
results over the goldens they had. No Fern ran: each comparison reads its
committed reference tree.

1. **1541 comparisons through their tests**, one row each in
   [`goldens/comparisons.tsv`](goldens/comparisons.tsv): the comparison, the
   test(s) `tests/fixtures/departures-contributors.tsv` lists as recording it,
   the result, and its ledger rows by departure. Every one is `PASS`, and each
   of those tests holds the departures its comparison applies to that
   comparison's ledger rows exactly (stale or unrecorded rows fail it), so each
   golden generates its certified bytes apart from its catalogued departures.
   The run: `cargo nextest run --locked --cargo-profile e2e -p crozier-e2e
   --no-fail-fast -E "not test(growing_reports_keep_peak_memory_bounded)"`
   after `cargo build --locked --profile e2e -p crozier --bin crozier`: 1476
   tests, 702 skipped, all passing (three `golden_seconds_budget` tests, which
   compare no golden, passed on a rerun once `just install-nx` had installed
   `onebudgetspec`); and `-p
   crozier-nested-discriminator-tests` (the `nested-discriminator-wire`
   golden): 2 passed. Every test's result is in
   [`goldens/test-results.tsv`](goldens/test-results.tsv). The memory-bound
   test is excluded: this run does no memory load testing.
2. **The six journey-only goldens** (`JOURNEY_ONLY_GOLDENS`, compared only by
   `#[ignore]`d PyPI journeys), each by `crozier compare` of its document
   against its committed `fern-expected/` (python-enums, packaged, `fern`):
   all `matched`, exit 0, and every ledger row of each is among the departures
   applied ([`goldens/journey-only.tsv`](goldens/journey-only.tsv)):

   | comparison | status | files | departures applied | ledger rows applied |
   |---|---|---|---|---|
   | `superseded-fixtures/depot-bin-ledger` | matched | 43 | 19 | 5 of 5 |
   | `superseded-fixtures/described-scalar-bodies` | matched | 36 | 13 | 5 of 5 |
   | `superseded-fixtures/event-stream-event-dispatch` | matched | 44 | 15 | 7 of 7 |
   | `superseded-fixtures/ferry-berth-desk` | matched | 43 | 14 | 5 of 5 |
   | `superseded-fixtures/request-example-deprecated` | matched | 37 | 13 | 5 of 5 |
   | `superseded-fixtures/request-example-nulls` | matched | 39 | 13 | 5 of 5 |

   The tsv lists every applied departure by id and `file:line`; those beyond
   the ledger rows lie in files the journeys do not scope (`src/fern/core/*`,
   and `reference.md` for depot-bin-ledger and ferry-berth-desk).
3. `cargo test --locked --lib -p crozier`: 1106 passed (the departure rules,
   the generator's measured-document tests and the rendered departure catalog
   included).
4. **Golden reach.** `just census-repin` at `282fbb8c3a` re-measured all 436
   golden tests and 43 hand-written fixtures under the instrumented-measurement
   lock (a full run, the base being `f662ece2ab`), re-anchored no site, and
   moved only measured counts and ranks (`fb06796d6e`). After the merge of
   `main` at `880142c625`, `just census-repin` concluded that merge
   (`736e0c3b94`), re-measured all 436 golden tests and 43 fixtures there (a
   full run: the merge changed `full_schema.rs`'s `VALIDATOR_PINS`),
   re-anchored no site, and regenerated the merge's 5 conflicted derived
   hunks; `golden-reach.py sites` resolves 633 sites across 640 rows.
   After the merge of `main` at `d7d31cdf45`, `just census-repin` at
   `9bd481d711` exited 0: all 436 golden tests and 43 fixtures re-measured
   (a full run: the merge changed `assets/departures.yml` beyond its prose),
   0 sites re-anchored, 4 files rewritten (`b5357bbd1b`). The rebuild took
   4699.8 s, 78.3 minutes of the 90-minute `full-reach-rebuild-minutes`
   budget, with its 8683.3 s wait for the measurement lock excluded.
   After the merge of `main` at `56acfcc3d8`, `just census-repin --verbose
   --jobs 8` at `ea780629af` exited 0: all 437 golden tests and 43 fixtures
   re-measured (a full run: the merge changed `spec_pool_cortexware.rs`'s
   `read`, which the golden tests reach), 0 sites re-anchored (`2da1a2d486`).
   That rebuild took 5142.8 s (85.7 minutes) at eight jobs, its 13441.3 s wait
   for the measurement lock excluded, and was not recorded in
   `full-rebuild-timing.json`, whose budget is defined at the four-job default.
   After the merge of `main` at `de9b66d54b`, `just census-repin --verbose` at
   `9fb71b59da` exited 0: all 437 golden tests and 43 fixtures re-measured (a
   full run: the merge changed `e2e.rs`'s `assert_generated_tree_matches`), 0
   sites re-anchored (`18d7ec6f19`); 633 sites still resolve across 640 rows.
   The rebuild took 7113.6 s at four jobs, 118.6 minutes on a host that was
   running other work, with its 4733.7 s lock wait excluded. That is over the
   90-minute `full-reach-rebuild-minutes` budget, which warns and passes.
   After the merge of `main` at `8fb684851a`, `just census-repin --verbose` at
   `65d6fd17d7` exited 0: it stepped from the base at `9fb71b59da`, and all 437
   golden tests and 43 fixtures ran again, each having executed code #1169
   changed; 0 sites re-anchored.
   After the merge of `main` at `d8a71b0036`, `just census-repin --verbose` at
   `3f8e7987fd` exited 0: all 437 golden tests and 43 fixtures re-measured (a
   full run: the merge added `spec_pool_multipart_misc.rs`'s `generate`, which
   the golden tests reach), 0 sites re-anchored (`33508280e6`); 633 sites still
   resolve across 640 rows. The rebuild took 5035.9 s, 83.9 minutes of the
   90-minute budget, and is what `full-rebuild-timing.json` now records.

No golden the change reaches generates bytes other than its certified pair
output apart from its catalogued departures.
