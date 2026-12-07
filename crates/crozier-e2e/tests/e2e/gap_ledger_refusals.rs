//! The certified-pair gap ledger's `pair-refuses-crozier-generates` rows whose
//! refusal is one of Fern's example checks (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0, `fern check` exit 1): each shape is written as one
//! small document, refused through the compiled binary by the `example-*` class
//! the pair names, in both modes as every `refuse` class is, beside the near
//! miss that keeps generating.

use std::path::Path;

use super::{crozier, refusal_run, refused_failures};

/// Box's `Event.source`: an inline `oneOf [User, EventSource]` Fern names
/// `EventSource`, taken by the later component, so the first member's example
/// (its `example`d `login`) is unexpected there.
const UNION_TAKEN: &str = "\
openapi: 3.0.3
info: {title: Events, version: \"1\"}
paths:
  /events:
    get:
      operationId: list_events
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Event'}
components:
  schemas:
    Event:
      type: object
      properties:
        id: {type: string}
        source:
          oneOf:
            - $ref: '#/components/schemas/User'
            - $ref: '#/components/schemas/EventSource'
    User:
      type: object
      properties:
        login: {type: string, example: ceo@example.com}
    EventSource:
      type: object
      properties:
        item_id: {type: string, example: '560284318361'}
";

/// Vercel's v0 `MessageStreamEvent`: the `message` variant's `usage` is named
/// `StreamEventMessageUsage`, the name of the `message.usage` variant, which
/// requires an `id` the property's example lacks.
const VARIANT_TAKEN: &str = "\
openapi: 3.0.3
info: {title: Stream, version: \"1\"}
paths:
  /stream:
    post:
      operationId: stream
      responses:
        '200':
          description: OK
          content:
            text/event-stream:
              schema: {$ref: '#/components/schemas/StreamEvent'}
components:
  schemas:
    StreamEvent:
      oneOf:
        - type: object
          required: [object, usage]
          properties:
            object: {type: string, enum: [message]}
            usage:
              type: object
              properties:
                model: {type: string}
        - type: object
          required: [id, object, usage]
          properties:
            id: {type: string}
            object: {type: string, enum: [message.usage]}
            usage:
              type: object
              properties:
                model: {type: string}
";

/// Bosch Rexroth's networkmanager v1.12.2 `TaskPing`: `Task` discriminates on
/// and requires `action` as a plain string, `TaskPingFields` declares it
/// `enum: [ping]`, and Fern's example takes `Task`'s, the property's own name.
const SHADOWED_ENUM: &str = "\
openapi: 3.0.3
info: {title: Tasks, version: \"1\"}
paths:
  /tasks/{id}:
    get:
      operationId: get_task
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema: {$ref: '#/components/schemas/TaskPing'}
components:
  schemas:
    Task:
      type: object
      discriminator: {propertyName: action}
      required: [action]
      properties:
        action: {type: string}
    TaskPing:
      allOf:
        - $ref: '#/components/schemas/Task'
        - $ref: '#/components/schemas/TaskPingFields'
    TaskPingFields:
      type: object
      properties:
        action: {type: string, enum: [ping]}
";

/// Kibana's detections API: a `400` example no member of its `oneOf` body
/// accepts (its `message` is a list, and it spells `status_code`).
const UNION_ERROR: &str = "\
openapi: 3.0.3
info: {title: Tags, version: \"1\"}
paths:
  /tags:
    post:
      operationId: set_tags
      responses:
        '200': {description: OK}
        '400':
          description: Bad request
          content:
            application/json:
              examples:
                badRequest:
                  value:
                    message: [Duplicate tags were found]
                    status_code: 400
              schema:
                oneOf:
                  - $ref: '#/components/schemas/PlatformError'
                  - $ref: '#/components/schemas/SiemError'
components:
  schemas:
    PlatformError:
      type: object
      required: [statusCode, error, message]
      properties:
        error: {type: string}
        message: {type: string}
        statusCode: {type: integer}
    SiemError:
      type: object
      required: [status_code, message]
      properties:
        message: {type: string}
        status_code: {type: integer}
";

/// Write `spec`, then assert crozier refuses it by default and under
/// `--fern-strict` with `class` and `diagnostic`, writing nothing.
fn assert_refused(dir: &Path, name: &str, spec: &str, class: &str, diagnostic: &str) {
    let path = dir.join(format!("{name}.yml"));
    std::fs::write(&path, spec).expect("write spec");
    for strict in [false, true] {
        let run = refusal_run(&crozier, &path, strict).unwrap();
        let failures = refused_failures(class, &run, diagnostic, strict);
        assert!(failures.is_empty(), "{name}: {}", failures.join("\n"));
    }
}

/// Write `spec` with `from` replaced by `to`, then assert crozier generates it
/// in both modes.
fn assert_generated(dir: &Path, name: &str, spec: &str, from: &str, to: &str) {
    assert!(
        spec.contains(from),
        "{name}: the shape no longer holds {from:?}"
    );
    let path = dir.join(format!("{name}.yml"));
    std::fs::write(&path, spec.replace(from, to)).expect("write spec");
    for strict in [false, true] {
        let run = refusal_run(&crozier, &path, strict).unwrap();
        assert_eq!(
            run.code,
            Some(0),
            "{name} (strict: {strict}) was refused: {}",
            run.stderr
        );
        assert!(!run.files.is_empty(), "{name}: nothing was written");
    }
}

#[test]
fn an_inline_union_named_like_a_later_component_is_refused_by_its_first_members_example() {
    let dir = tempfile::tempdir().unwrap();
    assert_refused(
        dir.path(),
        "union-taken",
        UNION_TAKEN,
        "example-unexpected-property",
        "example-unexpected-property: GET /events components/schemas/Event/properties/source \
         collides with EventSource",
    );
    // A first member writing no example is not the member Fern's example takes.
    assert_generated(
        dir.path(),
        "union-taken-unexampled",
        UNION_TAKEN,
        "login: {type: string, example: ceo@example.com}",
        "login: {type: string}",
    );
}

#[test]
fn a_variant_property_named_like_a_later_variant_is_refused_by_its_missing_property() {
    let dir = tempfile::tempdir().unwrap();
    assert_refused(
        dir.path(),
        "variant-taken",
        VARIANT_TAKEN,
        "example-missing-required-property",
        "example-missing-required-property: POST /stream components/schemas/StreamEvent \
         variant property usage collides with variant StreamEventMessageUsage",
    );
    assert_generated(
        dir.path(),
        "variant-distinct",
        VARIANT_TAKEN,
        "enum: [message.usage]",
        "enum: [message.cost]",
    );
}

#[test]
fn a_required_discriminant_string_shadowing_a_later_members_enum_is_refused() {
    let dir = tempfile::tempdir().unwrap();
    assert_refused(
        dir.path(),
        "shadowed-enum",
        SHADOWED_ENUM,
        "example-not-enum-value",
        "example-not-enum-value: GET /tasks/{id} components/schemas/TaskPing property action \
         example \"action\" shadows a later member's enum",
    );
    // networkmanager v1.10.3 and v1.9.1, whose `Task` requires nothing, are
    // generated by the certified pair.
    assert_generated(
        dir.path(),
        "shadowed-enum-optional",
        SHADOWED_ENUM,
        "      required: [action]\n",
        "",
    );
    // So is the `union-inheritance` measurement's `KilnPlate`, whose base
    // requires the string but discriminates on nothing.
    assert_generated(
        dir.path(),
        "shadowed-enum-undiscriminated",
        SHADOWED_ENUM,
        "      discriminator: {propertyName: action}\n",
        "",
    );
}

#[test]
fn an_error_example_no_union_member_accepts_is_refused() {
    let dir = tempfile::tempdir().unwrap();
    assert_refused(
        dir.path(),
        "union-error",
        UNION_ERROR,
        "example-missing-required-property",
        "example-missing-required-property: POST /tags response 400 examples/badRequest first \
         member statusCode",
    );
    // An example the second member accepts is valid for the union.
    assert_generated(
        dir.path(),
        "union-error-second-member",
        UNION_ERROR,
        "message: [Duplicate tags were found]",
        "message: Duplicate tags were found",
    );
}
