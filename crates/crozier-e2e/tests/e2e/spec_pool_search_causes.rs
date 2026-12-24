//! The output differences the spec-pool witness search recorded in a Langfuse
//! deployment's document (Cortexware agent-trace, `fa08d30f1984`) between
//! crozier and the certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0):
//! worked example values, their order, and a documented query type. Each cause
//! is driven through the compiled binary over one small document written for
//! its shape, in both enum modes, asserting what the pair writes for that
//! shape, or what crozier writes instead where a departure is catalogued.

use std::path::Path;

use super::crozier;

/// Generate `spec` in both enum modes, handing each output root to `check`.
fn in_both_modes(spec: &str, check: impl Fn(&Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    std::fs::write(dir.path().join("openapi.yml"), spec).expect("write spec");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(format!("out-{mode}"));
        crozier()
            .current_dir(dir.path())
            .args(["generate", "python", "--spec", "openapi.yml", "--output"])
            .arg(&out)
            .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
            .assert()
            .success();
        check(&out);
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// Every worked `call(…)` in `text`, whitespace removed so one expectation
/// holds at each writer's indentation and wrapping, with trailing commas
/// dropped.
fn worked_calls(text: &str, call: &str) -> Vec<String> {
    text.match_indices(call)
        .map(|(start, _)| {
            let mut depth = 0;
            let end = text[start..]
                .find(|c| {
                    depth += i32::from(c == '(') - i32::from(c == ')');
                    c == ')' && depth == 0
                })
                .expect("the call closes");
            let flat: String = text[start..=start + end].split_whitespace().collect();
            flat.replace(",)", ")").replace(",]", "]")
        })
        .collect()
}

/// A media example gives `{}` to `outcome`, a nested model's optional property
/// that is `nullable` and has no `type`. The pair passes it as written; crozier
/// left it out, as both leave out `{}` given to the optional model `owner`. The
/// free-form map `labels` takes the pair's placeholder for the same `{}`.
const EMPTY_OBJECT_FOR_AN_UNTYPED_PROPERTY: &str = "\
openapi: 3.0.3
info: {title: Kiln, version: \"1\"}
paths:
  /firings:
    post:
      operationId: recordFirings
      tags: [firings]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [firings]
              properties:
                firings: {type: array, items: {$ref: '#/components/schemas/Firing'}}
            examples:
              Bisque:
                value:
                  firings:
                    - {glaze: celadon, outcome: {}, owner: {}, labels: {}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Firing:
      type: object
      properties:
        glaze: {type: string, nullable: true}
        outcome: {nullable: true, description: How the firing went}
        owner: {$ref: '#/components/schemas/Potter'}
        labels: {type: object, additionalProperties: true}
    Potter:
      type: object
      properties:
        name: {type: string}
";

#[test]
fn an_empty_object_example_of_an_untyped_property_is_passed() {
    in_both_modes(EMPTY_OBJECT_FOR_AN_UNTYPED_PROPERTY, |out| {
        for (file, calls) in [("reference.md", 1), ("src/fern/firings/client.py", 2)] {
            let text = read(out, file);
            assert_eq!(
                worked_calls(&text, " Firing("),
                vec!["Firing(glaze=\"celadon\",outcome={},labels={\"key\":\"value\"})"; calls],
                "{file}:\n{text}"
            );
        }
    });
}

/// `Placed` and `Voided` declare `body` beside an `allOf` parent holding `id`
/// and `at`, and an inline union tags each by composing it. The pair's
/// `reference.md` works a variant's own `body` first, then the inherited
/// fields, then the tag, where its docstrings pass the inherited fields first;
/// crozier put them first in both.
const INHERITED_FIELDS_IN_A_UNION_VARIANT_EXAMPLE: &str = "\
openapi: 3.0.3
info: {title: Orders, version: \"1\"}
paths:
  /batches:
    post:
      operationId: sendBatch
      tags: [batches]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [batch]
              properties:
                batch: {type: array, items: {$ref: '#/components/schemas/OrderEvent'}}
            examples:
              Placed:
                value:
                  batch:
                    - {id: ev-1, at: noon, kind: order-placed, body: {sku: mug}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    OrderEvent:
      title: OrderEvent
      oneOf:
        - type: object
          allOf:
            - {type: object, properties: {kind: {type: string, enum: [order-placed]}}}
            - $ref: '#/components/schemas/Placed'
          required: [kind]
        - type: object
          allOf:
            - {type: object, properties: {kind: {type: string, enum: [order-voided]}}}
            - $ref: '#/components/schemas/Voided'
          required: [kind]
    EventBase:
      type: object
      properties: {id: {type: string}, at: {type: string}}
      required: [id, at]
    Placed:
      type: object
      properties: {body: {$ref: '#/components/schemas/Line'}}
      required: [body]
      allOf: [{$ref: '#/components/schemas/EventBase'}]
    Voided:
      type: object
      properties: {body: {$ref: '#/components/schemas/Line'}}
      required: [body]
      allOf: [{$ref: '#/components/schemas/EventBase'}]
    Line:
      type: object
      properties: {sku: {type: string}}
";

#[test]
fn a_union_variant_s_reference_example_passes_its_inherited_fields_after_its_own() {
    in_both_modes(INHERITED_FIELDS_IN_A_UNION_VARIANT_EXAMPLE, |out| {
        for (file, calls, arguments) in [
            (
                "reference.md",
                1,
                "body=Line(sku=\"mug\"),id=\"ev-1\",at=\"noon\",kind=",
            ),
            (
                "src/fern/batches/client.py",
                2,
                "id=\"ev-1\",at=\"noon\",body=Line(sku=\"mug\"),kind=",
            ),
        ] {
            let text = read(out, file);
            let worked = worked_calls(&text, " OrderEventZero(");
            assert_eq!(worked.len(), calls, "{file}:\n{text}");
            for call in worked {
                assert!(
                    call.starts_with(&format!("OrderEventZero({arguments}")),
                    "{file}: {call}"
                );
            }
        }
    });
}

/// `glazes` is an optional query array of nullable strings. The pair's
/// `reference.md` documents it as `Optional[Union[Optional[str],
/// Sequence[Optional[str]]]]`, a type its own signature does not have; crozier
/// documents the signature's (the catalogued `nullable-items-docs` departure).
const NULLABLE_QUERY_ARRAY_ITEMS: &str = "\
openapi: 3.0.3
info: {title: Shelf, version: \"1\"}
paths:
  /pots:
    get:
      operationId: listPots
      tags: [pots]
      parameters:
        - name: glazes
          in: query
          required: false
          description: Only pots in these glazes.
          schema: {type: array, items: {type: string, nullable: true}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
";

#[test]
fn a_nullable_item_query_array_is_documented_by_its_signature_s_type() {
    let typed = "typing.Optional[typing.Union[str, typing.Sequence[str]]]";
    in_both_modes(NULLABLE_QUERY_ARRAY_ITEMS, |out| {
        let client = read(out, "src/fern/pots/client.py");
        assert!(
            client.contains(&format!("glazes: {typed} = None")),
            "{client}"
        );
        let reference = read(out, "reference.md");
        assert!(
            reference.contains(&format!(
                "**glazes:** `{typed}` — Only pots in these glazes."
            )),
            "{reference}"
        );
    });
}

sdk_env_full_schema!("spec_pool_search_causes.rs";
    an_empty_object_example_of_an_untyped_property_is_passed,
    a_union_variant_s_reference_example_passes_its_inherited_fields_after_its_own,
    a_nullable_item_query_array_is_documented_by_its_signature_s_type,
);
