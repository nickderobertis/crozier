# `none-variant-snippet-name`

**Kind:** `fern-defect`. A union variant whose discriminant value is `none`:
the Markdown examples import and construct its class under a name the package
does not define.

## The input

Hyperfoil's Horreum API document (sha256 prefix `0cb13dd2`, `python_enums` and
`literals`). Its `CollectorApiDatastoreConfigAuthentication` is a `oneOf` with
the discriminator `type`, one variant of which is tagged `none`.

## Fern's output

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) declares and
exports `CollectorApiDatastoreConfigAuthentication_None`, and each client
docstring constructs it. `README.md` and `reference.md` import and construct
`CollectorApiDatastoreConfigAuthentication_None_`: the snippet escapes the whole
class name as if it were the bare keyword.

## The name cannot be imported

Importing each name from the package of the tree whose snippet writes it
(Python 3.14, pydantic 2.14, httpx):

```text
fern     CollectorApiDatastoreConfigAuthentication_None_  ImportError: No CollectorApiDatastoreConfigAuthentication_None_ found in _dynamic_imports for module name -> fern
crozier  CollectorApiDatastoreConfigAuthentication_None   imports
```

There is no other reading: the snippet's first statement fails.

The smallest document showing it, generated at the certified pair with `just
fern-references measurements worked-examples/none-tagged-variant`, is
[`none-tagged-variant`](../../fern-measurements/worked-examples/none-tagged-variant/openapi.yml),
held in both enum modes by
`worked_examples::a_none_tagged_variant_is_constructed_by_its_class_name`.

## The parity rule

The rule pairs two aligned lines of `README.md` or `reference.md` that differ
only in names ending `_None_` on Fern's side and `_None` on crozier's, where that
`_None` name is the class of a discriminated union's variant in the source
document. Any other difference on the line stays unmatched.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:0cb13dd248e9/none-variant-snippet-name`.
