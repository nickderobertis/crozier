# Schema interaction controls

`controls.json` names the registered-interaction schema conjunction arms tested by
`CooccurrenceOutcomeTest.test_schema_interaction_controls_reach_their_region_only_with_both_features`.
Each document is authored from scratch. The test checks its two feature
selectors as well as its combination selector, then invokes the instrumented
CLI: each single-feature document misses the arm and the combined document
executes it. A control passing does not establish a registered witness; the
co-occurrence audit records that separate requirement.

The three `combo-anyof-schema-example` documents are retained as diagnostic
inputs, outside the interaction manifest. The example consumer handles both
`oneOf` and `anyOf` as `TypeRef::Union`; an earlier shortcut checking `anyOf`
returned the same literal as the generic path and has been removed. These
inputs do not certify an anyOf-specific interaction. The audit leaves that
combination open until a consumer arm distinguishing its origin is located
and executed by a byte-matching registered specification.

`combo-allof-with-required`, `combo-property-anyof-composed-sibling` and the
two `combo-unrequired-tag-*-reference` keys are in the manifest over dedicated
arms (`promote_parent_property`, `composed_any_of_sibling` and
`unrequired_reference_tag_value`), each split from a pooled condition with output
unchanged; their witnesses are named in the co-occurrence audit.

The other five previously listed controls are retained as diagnostic inputs,
outside the interaction manifest. Their added conjunction guards repeated the
generic path's result and were removed: annotated-reference/nullable-target,
parameter-example/reference and the three composition/media example
combinations. Earlier counter execution for those guards is withdrawn as
interaction proof. The annotated-reference/nullable-target row is settled as
independent instead, on the three documents of
[`combination-independence.toml`](../combination-independence.toml), whose both
document also holds each single feature so the union test compares like with
like; the copies here stay diagnostic.

The genuine map/oneOf arm remains covered separately by
`test_maps_beside_unions_reach_a_keyword_specific_region_only_with_both_features`.
Its controls are retained here outside the registered-interaction manifest,
and its exact branch specification and zero-hit real-specification diagnostic
are in the bounded search. Its formal ledger site stays `co-occurrence` while
the audit is open: no golden declaration is counted as an interaction match.

`combo-map-of-nullable-values`, `combo-property-ref-to-nullable-target`,
`combo-property-ref-to-read-only-target` and `combo-allof-nullable-member` are in
the manifest over dedicated arms (`base_type_ref`'s `if nullable_value {`,
`Builder::collect_fields`' `referenced_nullable` and `spec_required` arms, and
`is_optional`'s nullability-only `allOf` member arm), each split from a pooled
condition with output unchanged. Their combination selectors nest the second
feature inside the first, so the nested selector alone cannot be written; each
`second` document instead writes the nested keyword (`nullable`, `readOnly`)
outside the container, which the combination selector counts zero times and the
arm does not run for. `combo-header-array-accepted-placements` is an
operation-owned key in the same manifest, over `header_py_type`'s array arm: its
`first` document declares a scalar header, its `second` an array query parameter,
and its `both` a required array header, the placement both generators accept.
Each key's registered witness is named in the co-occurrence audit, or for the
header key in its region row.

