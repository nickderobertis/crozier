# multiple-of-not-integer: a Fern limitation, no crozier refusal

JSON Schema's `multipleOf` is any number above zero, on any numeric type. Fern
takes `0.01` on a `number` but not on an `integer`, where it fails with `Validation for
'multipleOf' must be an integer, but found '0.01'` (the [probe](probe.yml) and
its [record](fern-refusal.txt)).

crozier generates such a document in both modes, and no detector refuses the
shape. The one document carrying it, Finago's REST description (`dd624528`, a
downloaded spec), has a `fern-limitation` disposition with its
[SDK evaluation](../../openapi-surface/fern-refusals/limitations/dd624528201bcb19d09b4632aec4cd1645eaa6b5908d0f670b57a0b0f0f48f92.json),
so the class stays `unevaluated`.
