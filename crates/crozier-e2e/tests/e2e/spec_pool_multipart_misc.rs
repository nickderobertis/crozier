//! The spec-pool witness search's `multipart-misc` group (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0): multipart and form bodies, imports, XML tests,
//! query typing and the remaining shapes where crozier now writes what the
//! certified pair writes. Each journey drives the compiled binary over one small
//! document written for its shape, beside a near-miss the rule leaves alone.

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

/// The text of `method`'s first definition in `source`, from its `def` to the
/// next `def`.
fn method_body<'a>(source: &'a str, method: &str) -> &'a str {
    let start = source
        .find(&format!("def {method}("))
        .unwrap_or_else(|| panic!("no `def {method}(` in\n{source}"));
    let rest = &source[start..];
    let end = rest[4..].find("    def ").map_or(rest.len(), |at| at + 4);
    &rest[..end]
}

/// Bodies and models: a property written as a sequence, an undeclared-required
/// urlencoded union, pointers into properties that are bare `$ref`s to scalar
/// components, and multipart parts that are a typeless object and an annotated
/// scalar `$ref`.
const BODIES: &str = r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /fees:
    get:
      operationId: getFee
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                type: object
                required: [feeAssetId]
                properties:
                  feeAssetId:
                    - $ref: "#/components/schemas/AssetId"
                  fee: {type: integer}
  /token:
    post:
      operationId: getToken
      requestBody:
        content:
          application/x-www-form-urlencoded:
            schema:
              oneOf:
                - $ref: "#/components/schemas/PasswordGrant"
                - $ref: "#/components/schemas/RefreshGrant"
              discriminator:
                propertyName: grant_type
      responses:
        "200": {description: ok}
  /optional-token:
    post:
      operationId: getOptionalToken
      requestBody:
        required: false
        content:
          application/x-www-form-urlencoded:
            schema:
              oneOf:
                - $ref: "#/components/schemas/PasswordGrant"
                - $ref: "#/components/schemas/RefreshGrant"
              discriminator:
                propertyName: grant_type
      responses:
        "200": {description: ok}
  /abuses/{abuseId}:
    get:
      operationId: getAbuse
      parameters:
        - name: abuseId
          in: path
          required: true
          schema:
            $ref: "#/components/schemas/Abuse/properties/id"
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Login"}
  /schedules/{id}:
    put:
      operationId: putSchedule
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                schedule:
                  $ref: "#/components/schemas/Schedule"
                channelId:
                  description: The owning channel
                  allOf:
                    - $ref: "#/components/schemas/id"
                labels:
                  allOf:
                    - $ref: "#/components/schemas/Labels"
      responses:
        "204": {description: ok}
components:
  schemas:
    AssetId: {type: string}
    id: {type: integer, example: 42}
    username: {type: string, description: Immutable name of the user}
    Labels:
      type: object
      properties:
        color: {type: string}
    Abuse:
      type: object
      properties:
        id: {$ref: "#/components/schemas/id"}
        reporter: {$ref: "#/components/schemas/User"}
    User:
      type: object
      properties:
        username: {$ref: "#/components/schemas/username"}
    Login:
      type: object
      required: [username]
      properties:
        username: {$ref: "#/components/schemas/User/properties/username"}
        reporter: {$ref: "#/components/schemas/Abuse/properties/reporter"}
    PasswordGrant:
      type: object
      required: [grant_type, password]
      properties:
        grant_type: {type: string, enum: [password]}
        password: {type: string}
    RefreshGrant:
      type: object
      required: [grant_type, refresh_token]
      properties:
        grant_type: {type: string, enum: [refresh_token]}
        refresh_token: {type: string}
    Schedule:
      required: [updateAt]
      properties:
        updateAt: {type: string, format: date-time}
"##;

#[test]
fn a_required_property_written_as_a_sequence_is_typed_any() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODIES);
    let model = read(&out, "src/fern/types/get_fee_response.py");
    assert!(
        model.contains(
            "    fee_asset_id: typing_extensions.Annotated[\n        typing.Any, FieldMetadata(alias=\"feeAssetId\"), pydantic.Field(alias=\"feeAssetId\")\n    ]\n"
        ),
        "{model}"
    );
    // The ordinary optional property beside it keeps its own type.
    assert!(
        model.contains("    fee: typing.Optional[int] = None\n"),
        "{model}"
    );
}

#[test]
fn an_undeclared_required_urlencoded_union_body_is_required() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODIES);
    let client = read(&out, "src/fern/client.py");
    assert!(
        method_body(&client, "get_token").contains(
            "self, *, request: GetTokenRequest, request_options: typing.Optional[RequestOptions] = None"
        ),
        "{client}"
    );
    // A body declared `required: false` stays optional.
    let optional = method_body(&client, "get_optional_token");
    assert!(
        optional.contains("request: typing.Optional[GetOptionalTokenRequest] = None"),
        "{optional}"
    );
}

#[test]
fn a_pointer_to_a_bare_scalar_reference_is_the_scalar_itself() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODIES);
    let client = read(&out, "src/fern/client.py");
    assert!(
        method_body(&client, "get_abuse").contains(
            "self, abuse_id: int, *, request_options: typing.Optional[RequestOptions] = None"
        ),
        "{client}"
    );
    let login = read(&out, "src/fern/types/login.py");
    assert!(
        login.contains(
            "    username: str = pydantic.Field()\n    \"\"\"\n    Immutable name of the user\n    \"\"\"\n"
        ),
        "{login}"
    );
    assert!(!login.contains("Username"), "{login}");
    // A pointer to a bare reference to an object component keeps the model.
    assert!(
        login.contains("    reporter: typing.Optional[User] = None\n"),
        "{login}"
    );
}

/// A multipart body composing a `$ref` parent with an inline member. The pair's
/// method sends only the inline member's part, so its worked call omits the
/// parent's required `name`: a Fern defect crozier matches.
const UPLOAD: &str = r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /uploads:
    post:
      operationId: upload
      requestBody:
        content:
          multipart/form-data:
            schema:
              $ref: "#/components/schemas/UploadRequest"
            encoding:
              file:
                contentType: video/mp4, video/webm
      responses:
        "204": {description: ok}
components:
  schemas:
    UploadCommon:
      type: object
      required: [name]
      properties:
        name: {type: string}
    UploadRequest:
      allOf:
        - $ref: "#/components/schemas/UploadCommon"
        - type: object
          required: [file]
          properties:
            file: {type: string, format: binary}
"##;

#[test]
fn a_multipart_allof_beside_a_parent_sends_only_the_inline_members_parts() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "upload.yml", UPLOAD);
    let raw = read(&out, "src/fern/raw_client.py");
    let upload = method_body(&raw, "upload");
    assert!(
        upload.contains(
            "self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None"
        ),
        "{upload}"
    );
    assert!(
        upload.contains(
            "{\"file\": core.with_content_type(file=file, default_content_type=\"video/mp4\")}\n                    if file is not None"
        ),
        "{upload}"
    );
    assert!(upload.contains("            data={},\n"), "{upload}");
    assert!(!upload.contains("name"), "{upload}");
}

#[test]
fn multipart_parts_encode_by_their_resolved_shape() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODIES);
    let raw = read(&out, "src/fern/raw_client.py");
    let put = method_body(&raw, "put_schedule");
    // A component declaring properties without `type: object` is a model part.
    assert!(
        put.contains(
            "\"schedule\": json.dumps(jsonable_encoder(schedule)) if schedule is not OMIT else OMIT,"
        ),
        "{put}"
    );
    // An annotated `allOf` over one scalar `$ref` is that scalar, sent as is.
    assert!(put.contains("\"channelId\": channel_id,"), "{put}");
    // One over an object component is still JSON-encoded.
    assert!(
        put.contains(
            "\"labels\": json.dumps(jsonable_encoder(labels)) if labels is not OMIT else OMIT,"
        ),
        "{put}"
    );
}

/// Query typing, an `errors` group, and a mostly-`readOnly` body echoed back as
/// the response.
const QUERIES: &str = r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /runs:
    get:
      operationId: listRuns
      tags: [runs]
      parameters:
        - name: filter
          in: query
          style: deepObject
          explode: true
          schema:
            allOf:
              - $ref: "#/components/schemas/CommonFilter"
              - $ref: "#/components/schemas/EnvFilter"
        - name: keyVersion
          in: query
          style: deepObject
          schema:
            type: object
            additionalProperties:
              type: array
              items: {type: integer}
        - name: section_ids[]
          in: query
          style: form
          explode: true
          schema:
            allOf:
              - $ref: "#/components/schemas/SectionIds"
        - name: section_id
          in: query
          schema:
            allOf:
              - $ref: "#/components/schemas/SectionId"
      responses:
        "200": {description: ok}
  /errors:
    get:
      operationId: listErrors
      tags: [errors]
      responses:
        "200": {description: ok}
        "404":
          description: missing
          content:
            application/json:
              schema: {type: object, properties: {error: {type: string}}}
  /tokens:
    post:
      operationId: createToken
      tags: [portal]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/Token"}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Token"}
  /scoped-tokens:
    post:
      operationId: createScopedToken
      tags: [portal]
      parameters:
        - {name: scope, in: query, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/Token"}
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Token"}
components:
  schemas:
    CommonFilter:
      type: object
      properties:
        status: {type: string}
    EnvFilter:
      type: object
      properties:
        env: {type: string}
    SectionIds:
      type: array
      items: {type: integer, example: 67890}
    SectionId: {type: integer}
    Token:
      type: object
      description: A portal token.
      required: [subject]
      properties:
        id: {type: string, readOnly: true}
        subject: {type: string}
        expired: {type: boolean, readOnly: true}
        createdAt: {type: string, format: date-time, readOnly: true}
"##;

#[test]
fn query_parameters_type_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "queries.yml", QUERIES);
    // The hoisted model joins the types package's lazy exports, so its import
    // block holds the same statements as the pair's and differs only in order
    // (the catalogued `init-type-checking-import-order` departure).
    let types_init = read(&out, "src/fern/types/__init__.py");
    for export in [
        "    from .list_runs_request_filter import ListRunsRequestFilter\n",
        "    \"ListRunsRequestFilter\": \".list_runs_request_filter\",\n",
    ] {
        assert!(types_init.contains(export), "{export}\n{types_init}");
    }
    let client = read(&out, "src/fern/runs/client.py");
    let list = method_body(&client, "list_runs");
    for argument in [
        // An `allOf` of `$ref`s is a model inheriting each.
        "filter: typing.Optional[ListRunsRequestFilter] = None,",
        // A map's collection values are request inputs.
        "key_version: typing.Optional[typing.Dict[str, typing.Sequence[int]]] = None,",
        // A sole `allOf` `$ref` to an array component is that array, exploded.
        "section_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,",
        // One to a scalar component keeps the alias.
        "section_id: typing.Optional[SectionId] = None,",
    ] {
        assert!(list.contains(argument), "{argument}\n{list}");
    }
    assert!(list.contains("section_ids=[67890],"), "{list}");
    assert!(!client.contains("SectionIds"), "{client}");
    let filter = read(&out, "src/fern/types/list_runs_request_filter.py");
    assert!(
        filter.contains("class ListRunsRequestFilter(CommonFilter, EnvFilter):"),
        "{filter}"
    );
    let raw = read(&out, "src/fern/runs/raw_client.py");
    assert!(
        raw.contains(
            "\"filter\": convert_and_respect_annotation_metadata(\n                    object_=filter, annotation=ListRunsRequestFilter, direction=\"write\"\n                ),"
        ),
        "{raw}"
    );
}

/// A required exploded query array whose items name a Parameter Object. The
/// pair works the call with an empty list, which sends no `id` the operation
/// requires: a Fern defect crozier matches.
const TXS: &str = r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /txs:
    get:
      operationId: getTxs
      parameters:
        - name: id
          in: query
          required: true
          style: form
          explode: true
          schema:
            type: array
            items:
              $ref: "#/components/parameters/txId"
        - name: tag
          in: query
          schema:
            type: array
            items: {}
      responses:
        "200": {description: ok}
components:
  parameters:
    txId:
      name: txId
      in: path
      required: true
      schema: {type: string}
"##;

#[test]
fn query_array_items_naming_a_parameter_object_are_text() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "txs.yml", TXS);
    let client = read(&out, "src/fern/client.py");
    let get = method_body(&client, "get_txs");
    assert!(
        get.contains("id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,"),
        "{get}"
    );
    assert!(get.contains("            id=[],\n"), "{get}");
    // Items of no type at all keep the unknown element.
    assert!(
        get.contains(
            "tag: typing.Optional[typing.Union[typing.Any, typing.Sequence[typing.Any]]] = None,"
        ),
        "{get}"
    );
}

#[test]
fn an_errors_group_imports_its_exceptions_as_siblings() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "queries.yml", QUERIES);
    let raw = read(&out, "src/fern/errors/raw_client.py");
    assert!(
        raw.contains(
            "from ..types.not_found_error_body import NotFoundErrorBody\nfrom .not_found_error import NotFoundError\n"
        ),
        "{raw}"
    );
    assert!(!raw.contains("..errors."), "{raw}");
    // Any other group still reaches them through the package root.
    assert!(read(&out, "src/fern/errors/not_found_error.py").contains("class NotFoundError("));
}

#[test]
fn a_mostly_read_only_body_echoed_back_drops_its_content_type() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "queries.yml", QUERIES);
    let raw = read(&out, "src/fern/portal/raw_client.py");
    let create = method_body(&raw, "create_token");
    assert!(!create.contains("content-type"), "{create}");
    // A query parameter beside the same body keeps the header.
    let scoped = method_body(&raw, "create_scoped_token");
    assert!(
        scoped.contains("\"content-type\": \"application/json\","),
        "{scoped}"
    );
}

/// An XML item whose children are named with a prefix no namespace declares,
/// beside a list whose unprefixed children are sampled.
const XML: &str = r##"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /feed:
    get:
      operationId: getFeed
      responses:
        "200":
          description: ok
          content:
            application/xml:
              schema: {$ref: "#/components/schemas/Feed"}
  /playlist:
    get:
      operationId: getPlaylist
      responses:
        "200":
          description: ok
          content:
            application/xml:
              schema: {$ref: "#/components/schemas/Playlist"}
components:
  schemas:
    PeerLink:
      type: object
      xml: {name: "media:peerLink"}
      properties:
        href: {type: string, xml: {attribute: true}}
    Content:
      type: object
      xml: {name: "media:content"}
      properties:
        url: {type: string, xml: {attribute: true}}
    Track:
      type: object
      xml: {name: track}
      properties:
        href: {type: string, xml: {attribute: true}}
    Clip:
      type: object
      xml: {name: clip}
      properties:
        url: {type: string, xml: {attribute: true}}
    Feed:
      type: array
      xml: {wrapped: true, name: channel}
      items:
        type: object
        xml: {name: item}
        properties:
          link: {type: string}
          "media:group":
            type: array
            items:
              anyOf:
                - $ref: "#/components/schemas/PeerLink"
                - $ref: "#/components/schemas/Content"
    Playlist:
      type: object
      xml: {name: playlist}
      properties:
        entries:
          type: array
          items:
            anyOf:
              - $ref: "#/components/schemas/Track"
              - $ref: "#/components/schemas/Clip"
"##;

#[test]
fn an_xml_child_named_with_an_undeclared_prefix_is_not_sampled() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "xml.yml", XML);
    let item = read(&out, "tests/xml/test_xml_feed_item.py");
    assert!(
        item.contains("    parsed = FeedItem.from_xml(\"<item />\")\n"),
        "{item}"
    );
    assert!(!item.contains("media:"), "{item}");
    assert!(!item.contains("preserves_child_order"), "{item}");
    // Unprefixed children are still sampled, and their order tested.
    let playlist = read(&out, "tests/xml/test_xml_playlist.py");
    assert!(playlist.contains("<track />"), "{playlist}");
    assert!(
        playlist.contains("def test_from_xml_preserves_child_order"),
        "{playlist}"
    );
}

sdk_env_full_schema!("spec_pool_multipart_misc.rs";
    a_required_property_written_as_a_sequence_is_typed_any,
    an_undeclared_required_urlencoded_union_body_is_required,
    a_pointer_to_a_bare_scalar_reference_is_the_scalar_itself,
    a_multipart_allof_beside_a_parent_sends_only_the_inline_members_parts ["POST /uploads": "'name' is a required property"],
    multipart_parts_encode_by_their_resolved_shape,
    query_parameters_type_as_the_pair_does,
    query_array_items_naming_a_parameter_object_are_text ["GET /txs": "required query parameter 'id' is not sent"],
    an_errors_group_imports_its_exceptions_as_siblings,
    a_mostly_read_only_body_echoed_back_drops_its_content_type,
    an_xml_child_named_with_an_undeclared_prefix_is_not_sampled,
);
