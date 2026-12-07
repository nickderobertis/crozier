//! The certified-pair gap ledger's request-body and documentation-example rows
//! (`spike-gap-ledger`, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) where crozier
//! now writes what the pair writes. Each journey drives the compiled binary over
//! one small document written for its shape.

use std::path::{Path, PathBuf};

use super::crozier;

/// Generate `spec` (named `name`) as python-enums into `dir/out-{name}`.
fn generate(dir: &Path, name: &str, spec: &str) -> PathBuf {
    std::fs::write(dir.join(name), spec).expect("write spec");
    let out = dir.join(format!("out-{name}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", name, "--output"])
        .arg(&out)
        .args([
            "--package-name",
            "fern",
            "--enum-type",
            "python-enums",
            "--no-config",
        ])
        .assert()
        .success();
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The text of `method`'s body in `source`, from its `def` to the next `def`.
fn method_body<'a>(source: &'a str, method: &str) -> &'a str {
    let start = source
        .find(&format!("def {method}("))
        .unwrap_or_else(|| panic!("no `def {method}(` in\n{source}"));
    let rest = &source[start..];
    let end = rest[4..].find("    def ").map_or(rest.len(), |at| at + 4);
    &rest[..end]
}

/// A urlencoded body written as an `allOf` of one `$ref` and nothing else,
/// whose model has a field typed by a model that extends another.
const FORM_ALIAS_BODY: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /demo/forms/url-encoded:
    post:
      tags: [routes]
      operationId: FormURLEncoded
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              allOf:
                - $ref: '#/components/schemas/RequestForm'
      responses: {}
components:
  schemas:
    RequestForm:
      type: object
      required: [string, slice, data]
      properties:
        data:
          allOf:
            - $ref: '#/components/schemas/Pet'
            - {}
        slice: {type: array, items: {type: string}}
        string: {type: string}
    NewPet:
      type: object
      required: [name]
      properties:
        name: {type: string}
        tag: {type: string}
    Pet:
      allOf:
        - $ref: '#/components/schemas/NewPet'
        - type: object
          required: [id]
          properties:
            id: {type: integer, format: int64}
    Dog:
      allOf:
        - $ref: '#/components/schemas/Pet'
        - type: object
          properties:
            bark: {type: boolean}
"#;

/// Row `single-ref-allof-urlencoded-body-dropped` (couriourc, swagger-faker):
/// the form body's lone `allOf` member is the body, so the method takes and
/// sends its fields.
#[test]
fn a_lone_allof_ref_urlencoded_body_sends_the_model_fields() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "form.yml", FORM_ALIAS_BODY);
    let client = read(&out, "src/fern/routes/client.py");
    let method = method_body(&client, "form_url_encoded");
    assert!(
        method.contains(
            "        data: Pet,\n        slice: typing.Sequence[str],\n        string: str,\n"
        ),
        "{method}"
    );
    assert!(
        method.contains(
            "            data=Pet(\n                name=\"name\",\n                id=1000000,\n            ),\n"
        ),
        "{method}"
    );
    let raw = read(&out, "src/fern/routes/raw_client.py");
    let call = method_body(&raw, "form_url_encoded");
    assert!(call.contains("\"slice\": slice,"), "{call}");
    assert!(call.contains("\"string\": string,"), "{call}");
}

/// Row `allof-chain-reference-keyword-order` (fireblocks): `reference.md`
/// constructs a model extending another, and extended by a third, with its own
/// fields first (`Pet`'s `id` ahead of the `name` it extends; `Dog` extends
/// `Pet`), where the docstring passes the inherited `name` first.
#[test]
fn reference_md_lists_a_models_own_fields_before_the_ones_it_extends() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "form.yml", FORM_ALIAS_BODY);
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("    data=Pet(\n        id=1000000,\n        name=\"name\",\n    ),\n"),
        "{reference}"
    );
}

/// A body offering a `multipart/form-data` with only examples beside an
/// `application/x-www-form-urlencoded` that names a schema.
const SCHEMALESS_MULTIPART: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /v1/skills:
    get:
      tags: [skills]
      operationId: list_skills
      responses:
        "200": {description: ok}
    post:
      tags: [skills]
      operationId: create_skill
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema: {$ref: '#/components/schemas/CreateSkill'}
          multipart/form-data:
            examples:
              basic: {value: {display_title: Helper, collection: prod}}
      responses:
        "200": {description: ok}
components:
  schemas:
    CreateSkill:
      type: object
      required: [display_title, collection]
      properties:
        display_title: {type: string}
        collection: {type: string}
        readonly: {type: boolean}
"#;

/// Row `schemaless-multipart-beside-urlencoded-drops-client` (private-gpt): the
/// schemaless multipart loses to the urlencoded form, so `create_skill` takes
/// and sends the component's fields and the `skills` client is written.
#[test]
fn a_schemaless_multipart_beside_a_urlencoded_form_sends_the_form_fields() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "skills.yml", SCHEMALESS_MULTIPART);
    let client = read(&out, "src/fern/skills/client.py");
    let method = method_body(&client, "create_skill");
    assert!(
        method.contains(
            "        display_title: str,\n        collection: str,\n        readonly: typing.Optional[bool] = OMIT,\n"
        ),
        "{method}"
    );
    let raw = read(&out, "src/fern/skills/raw_client.py");
    let call = method_body(&raw, "create_skill");
    assert!(call.contains("\"display_title\": display_title,"), "{call}");
    assert!(
        call.contains("\"content-type\": \"application/x-www-form-urlencoded\""),
        "{call}"
    );
    assert!(read(&out, "src/fern/client.py").contains("def skills(self)"));
}

/// A body whose discriminated `input` names `$ref` members, with two named
/// media examples and a declared worked example (`EXAMPLES_KEY`) giving the
/// second's values.
const DECLARED_EXAMPLES: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /ingest:
    post:
      tags: [artifacts]
      operationId: ingest
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/IngestBody'}
            examples:
              file: {value: {artifact: report, input: {type: file, value: JVBERi0x}}}
              text: {value: {artifact: profile, input: {type: text, value: Founded in 2020}}}
      EXAMPLES_KEY:
        - name: text
          request: {artifact: profile, input: {type: text, value: Founded in 2020}}
      responses:
        "200": {description: ok}
components:
  schemas:
    IngestBody:
      type: object
      required: [artifact, input]
      properties:
        artifact: {type: string}
        input:
          oneOf:
            - $ref: '#/components/schemas/FileArtifact'
            - $ref: '#/components/schemas/TextArtifact'
          discriminator:
            propertyName: type
            mapping:
              file: '#/components/schemas/FileArtifact'
              text: '#/components/schemas/TextArtifact'
    FileArtifact:
      type: object
      required: [value]
      properties:
        type: {type: string, enum: [file]}
        value: {type: string}
    TextArtifact:
      type: object
      required: [value]
      properties:
        type: {type: string, enum: [text]}
        value: {type: string}
"#;

/// Rows `ingest-named-example-choice` and
/// `component-example-merged-into-media-example` (private-gpt): a declared
/// worked example's request replaces the media examples, in either spelling,
/// and its union member is built from the values it gives.
#[test]
fn a_declared_worked_example_is_the_body_example_with_its_member_values() {
    for key in ["x-fern-examples", "x-crozier-examples"] {
        let dir = tempfile::tempdir().expect("tempdir");
        let spec = DECLARED_EXAMPLES.replace("EXAMPLES_KEY", key);
        let out = generate(dir.path(), "ingest.yml", &spec);
        let client = read(&out, "src/fern/artifacts/client.py");
        let method = method_body(&client, "ingest");
        assert!(
            method.contains(
                "            artifact=\"profile\",\n            input=IngestBodyInput_Text(\n                value=\"Founded in 2020\",\n            ),\n"
            ),
            "{key}: {method}"
        );
        let reference = read(&out, "reference.md");
        assert!(
            reference
                .contains("    input=IngestBodyInput_Text(\n        value=\"Founded in 2020\",\n"),
            "{key}: {reference}"
        );
    }
    // Without one, the first media example is worked, its `$ref` member
    // synthesized.
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = DECLARED_EXAMPLES.replace("EXAMPLES_KEY", "x-other");
    let out = generate(dir.path(), "ingest.yml", &spec);
    let client = read(&out, "src/fern/artifacts/client.py");
    assert!(
        client.contains(
            "            artifact=\"report\",\n            input=IngestBodyInput_File(\n                value=\"value\",\n"
        ),
        "{client}"
    );
}

/// Bodies and a model built from scalar string components' own examples: an
/// inline array of `$ref` strings with and without the array's own example, a
/// map of a string component, and a required nullable array of an array
/// component of an exampled string.
const COMPONENT_EXAMPLES: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /proof:
    post:
      tags: [utxo]
      operationId: proof
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: array
              items: {$ref: '#/components/schemas/BoxId'}
      responses:
        "200": {description: ok}
  /by-ids:
    post:
      tags: [utxo]
      operationId: by_ids
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: array
              items: {$ref: '#/components/schemas/BoxId'}
              example: [d16c, e569]
      responses:
        "200": {description: ok}
  /by-registers:
    post:
      tags: [utxo]
      operationId: by_registers
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Registers'}
      responses:
        "200": {description: ok}
  /blocks:
    post:
      tags: [blocks]
      operationId: send
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Extension'}
      responses:
        "200": {description: ok}
components:
  schemas:
    BoxId: {type: string, example: 1ab9}
    SValue: {type: string, example: "1002"}
    Registers:
      type: object
      additionalProperties: {$ref: '#/components/schemas/SValue'}
      example: {R4: "1002"}
    HexString: {type: string, example: 4ab9}
    KeyValueItem:
      type: array
      items: {$ref: '#/components/schemas/HexString'}
    Extension:
      type: object
      required: [fields]
      properties:
        fields:
          type: array
          nullable: true
          items: {$ref: '#/components/schemas/KeyValueItem'}
"#;

/// Rows `array-body-ref-item-example`, `array-body-schema-example-ref-items`,
/// `map-body-component-example` and `required-nullable-array-of-alias-array`
/// (Ergo Node API): each worked value is built from the string components'
/// examples where crozier wrote placeholders or `None`.
#[test]
fn scalar_component_examples_work_array_map_and_nested_list_values() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "ergo.yml", COMPONENT_EXAMPLES);
    let utxo = read(&out, "src/fern/utxo/client.py");
    let calls = [
        ("proof", "            request=[\"1ab9\"],\n"),
        ("by_ids", "            request=[\"d16c\", \"e569\"],\n"),
        ("by_registers", "            request={\"R4\": \"1002\"},\n"),
    ];
    for (method, call) in calls {
        let body = method_body(&utxo, method);
        assert!(body.contains(call), "{method}: {body}");
    }
    let blocks = read(&out, "src/fern/blocks/client.py");
    let body = method_body(&blocks, "send");
    assert!(
        body.contains("            fields=[[\"4ab9\"]],\n"),
        "{body}"
    );
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("    fields=[\n        [\n            \"4ab9\"\n        ]\n    ],\n"),
        "{reference}"
    );
}

/// Bodies naming a one-member `allOf` alias of a one-member `allOf` alias of
/// an exampled object that extends another, and one naming a single alias of
/// it with its own media example.
const ALIAS_CHAIN_BODIES: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /libraries/catalog:
    post:
      tags: [libraries]
      operationId: get_library_catalog
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/GetLibraryCatalogParameters'}
      responses:
        "200": {description: ok}
  /diffs/populate:
    post:
      tags: [diffs]
      operationId: populate_diff
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/PopulateParameters'}
            example: {CorrelationId: c-1, Principal: alice, OwnerId: o-1, DiffId: d-1}
      responses:
        "200": {description: ok}
components:
  schemas:
    CommonParameters:
      type: object
      properties:
        CorrelationId: {type: string}
        Principal: {type: string}
    RepositoryParameters:
      type: object
      allOf:
        - $ref: '#/components/schemas/CommonParameters'
      properties:
        OwnerId: {type: string}
      example: {CorrelationId: c-1, Principal: alice, OwnerId: o-1}
    LibraryParameters:
      allOf:
        - $ref: '#/components/schemas/RepositoryParameters'
    GetLibraryCatalogParameters:
      allOf:
        - $ref: '#/components/schemas/LibraryParameters'
    DiffParameters:
      type: object
      allOf:
        - $ref: '#/components/schemas/CommonParameters'
      properties:
        OwnerId: {type: string}
        DiffId: {type: string}
    PopulateParameters:
      allOf:
        - $ref: '#/components/schemas/DiffParameters'
"#;

/// Row `two-level-allof-alias-body-unemittable` (Grace Server API): a body
/// naming an alias of an alias of a model takes the model's fields, worked
/// from its example, so the `libraries` client is written.
#[test]
fn a_body_naming_an_alias_of_an_alias_takes_the_model_fields() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "grace.yml", ALIAS_CHAIN_BODIES);
    let client = read(&out, "src/fern/libraries/client.py");
    let method = method_body(&client, "get_library_catalog");
    assert!(
        method.contains("        owner_id: typing.Optional[str] = OMIT,\n"),
        "{method}"
    );
    assert!(
        method.contains(
            "        client.libraries.get_library_catalog(\n            correlation_id=\"c-1\",\n            principal=\"alice\",\n            owner_id=\"o-1\",\n        )\n"
        ),
        "{method}"
    );
    assert!(read(&out, "src/fern/client.py").contains("def libraries(self)"));
}

/// An inline `allOf` body restating one of its `$ref` parent's read-only
/// properties as writable.
const REDECLARED_PARENT_FIELD: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /users:
    post:
      tags: [user]
      operationId: create-user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/Account'
                - type: object
                  properties:
                    roleId: {type: string}
      responses:
        "200": {description: ok}
components:
  schemas:
    Account:
      type: object
      properties:
        companyId: {type: string, readOnly: true}
        roleId: {type: string, readOnly: true}
        email: {type: string}
"#;

/// Row `allof-inline-override-field-order` (entity-manager): a property the
/// inline member restates keeps its parent's place, in the body it sends and
/// the arguments it documents.
#[test]
fn an_inline_redeclaration_keeps_its_parents_place() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "users.yml", REDECLARED_PARENT_FIELD);
    let raw = read(&out, "src/fern/user/raw_client.py");
    let call = method_body(&raw, "create_user");
    assert!(
        call.contains(
            "                \"companyId\": company_id,\n                \"roleId\": role_id,\n                \"email\": email,\n"
        ),
        "{call}"
    );
    let client = read(&out, "src/fern/user/client.py");
    let method = method_body(&client, "create_user");
    assert!(
        method.contains(
            "        company_id: typing.Optional[str] = OMIT,\n        role_id: typing.Optional[str] = OMIT,\n        email: typing.Optional[str] = OMIT,\n"
        ),
        "{method}"
    );
}

/// An optional body that is a nullable inline object declaring properties,
/// one of them an inline enum.
const NULLABLE_INLINE_OBJECT_BODY: &str = r#"openapi: 3.0.3
info: {title: T, version: "1"}
paths:
  /pulls/{pull_number}/merge:
    put:
      tags: [pulls]
      operationId: pulls/merge
      parameters:
        - {name: pull_number, in: path, required: true, schema: {type: integer}}
      requestBody:
        required: false
        content:
          application/json:
            schema:
              type: object
              nullable: true
              properties:
                commit_title: {type: string}
                merge_method: {type: string, enum: [merge, squash]}
            example: {commit_title: Expand enum}
      responses:
        "200": {description: ok}
"#;

/// Row `nullable-inline-object-body-wrapped` (fastergh's GitHub REST subset):
/// a nullable inline object body is a `{Ctx}RequestBody` model passed whole as
/// an optional `request`, its inline enum named under it.
#[test]
fn a_nullable_inline_object_body_is_one_optional_model() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "pulls.yml", NULLABLE_INLINE_OBJECT_BODY);
    let client = read(&out, "src/fern/pulls/client.py");
    let method = method_body(&client, "merge");
    assert!(
        method.contains("        request: typing.Optional[PullsMergeRequestBody] = None,\n"),
        "{method}"
    );
    assert!(
        method.contains(
            "            request=PullsMergeRequestBody(\n                commit_title=\"Expand enum\",\n            ),\n"
        ),
        "{method}"
    );
    let raw = read(&out, "src/fern/pulls/raw_client.py");
    assert!(
        method_body(&raw, "merge").contains(
            "object_=request, annotation=typing.Optional[PullsMergeRequestBody], direction=\"write\""
        ),
        "{raw}"
    );
    let model = read(&out, "src/fern/pulls/types/pulls_merge_request_body.py");
    assert!(
        model.contains(
            "    merge_method: typing.Optional[PullsMergeRequestBodyMergeMethod] = None\n"
        ),
        "{model}"
    );
}

/// Row `alias-body-reference-kwarg-order` (Grace Server API): `reference.md`
/// passes an alias body's fields in signature order where its model declares
/// no example or the call has no media example, while the docstring keeps the
/// example's order.
#[test]
fn reference_md_passes_an_alias_body_in_signature_order() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "grace.yml", ALIAS_CHAIN_BODIES);
    let diffs = read(&out, "src/fern/diffs/client.py");
    assert!(
        method_body(&diffs, "populate_diff").contains(
            "            correlation_id=\"c-1\",\n            principal=\"alice\",\n            owner_id=\"o-1\",\n            diff_id=\"d-1\",\n"
        ),
        "{diffs}"
    );
    let reference = read(&out, "reference.md");
    for call in [
        "client.diffs.populate_diff(\n    owner_id=\"o-1\",\n    diff_id=\"d-1\",\n    correlation_id=\"c-1\",\n    principal=\"alice\",\n)",
        "client.libraries.get_library_catalog(\n    owner_id=\"o-1\",\n    correlation_id=\"c-1\",\n    principal=\"alice\",\n)",
    ] {
        assert!(reference.contains(call), "{call}\n{reference}");
    }
}
