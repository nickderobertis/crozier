# Nullable object variant example

KORTxyz/ogcapi-gpkg's `src/openapi.yaml` (`7aa3e80e307f`, screened at
`94b48d9400e77bc6db147a358d176707f6548e1d`; the measured gap
`output:7aa3e80e307f/nullable-object-variant-example-empty`) declares `geometryGeoJSON` as a
`oneOf` of six GeoJSON geometries told apart by their `type` constant, the
first of them `pointGeoJSON`, an object marked `nullable: true` that requires
`type` and `coordinates`. The certified pair (Fern CLI 5.216.0,
fern-python-sdk 5.42.0) declares its wrapper as
`GeometryGeoJson_Point(value: typing.Optional[PointGeoJson], type:
typing.Literal["Point"])`, which crozier matches. Its worked examples of
`put_item` then write that wrapper without a value. `README.md` and
`reference.md` write

```python
            geometry=GeometryGeoJson_Point(
                point=,
            ),
```

and each `src/fern/features/client.py` docstring writes
`geometry=GeometryGeoJson_Point(),`. crozier writes the member constructed
from its example in all three files, importing the classes that construction
names:

```python
            geometry=GeometryGeoJson_Point(
                value=PointGeoJson(
                    type=PointGeoJsonType.POINT,
                    coordinates=[1.1],
                )
            ),
```

The from-scratch measurement
[`sibling-comparisons/nullable-object-variant-example`](../../fern-measurements/sibling-comparisons/nullable-object-variant-example/openapi.yml)
reproduces the shape with a nullable `Point` beside a `Line`, and its committed
`fern-expected/` tree is the pair's. Compiling each Markdown example of that
tree that constructs the wrapper, then serializing the docstring's
`Geometry_Point()` with the tree's own `jsonable_encoder` (pydantic 2.14.0,
Python 3.14.7), gives:

```text
README.md: certified example does not compile: expected argument value expression (line 9)
README.md: certified example does not compile: expected argument value expression (line 13)
reference.md: certified example does not compile: expected argument value expression (line 12)
docstring Geometry_Point() sends: {'type': 'Point'}
```

The Markdown example is not Python: its argument has no value, and `point` is
no field of the wrapper, whose own class declares `value`. The docstring's call
sends a Point with no `coordinates`, which the member's schema requires.
crozier's `Geometry_Point(value=Point(type=PointType.POINT,
coordinates=[1.1]))` sends `{'type': 'Point', 'coordinates': [1.1]}` through
crozier's flat wire adapter (the
[`nested-discriminator-flat-wire`](nested-discriminator-flat-wire.md)
departure), a value the schema accepts.

The parity rule (`src/departures/nullable_variant_example.rs`) reads the
wrappers off the generator's own model of the source document
(`ir::nullable_object_wrappers`). In a worked example it finds a wrapper
constructed with nothing but a `value=` argument laid over several lines, and
Fern's example at the nearest place opening on the same line, with Fern's empty
`<keyword>=,` argument (Markdown) or the wrapper closed on its opening line
(docstrings). Every statement of the two examples before the constructor must
be the same, apart from imports that equal Fern's once each name only the
argument uses is dropped. Its unit tests show it refusing a one-line value, a
wrapper the source names no nullable member of, and a Fern argument that has a
value. [`wrapped-union-member-docs-example`](wrapped-union-member-docs-example.md)
is the same empty-argument defect on a wrapper holding a union of references.
