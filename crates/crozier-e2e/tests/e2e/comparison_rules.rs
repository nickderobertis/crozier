//! Places where crozier's output is already right and `crozier compare` used
//! not to know it: the causes the downloaded specs' comparison with the
//! certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) gave to its own
//! departure rules. Each journey writes one small document showing its causes,
//! which its comment names, builds the pair's side as crozier's own SDK
//! carrying the lines the pair writes there, and runs `crozier compare` over
//! the two as a migrating user does: the comparison passes only because the
//! catalogued departure explains every such line, and a near miss beside them
//! still mismatches. Unix only: on Windows crozier runs no reference command
//! (`compare_on_windows_runs_no_reference_command`).

#![cfg(unix)]

use crate::gap_ledger_departures_c2::{assert_unrelated_difference_reported, compare, edit, Edit};

/// `text`, each line but an empty one behind `indent` spaces.
fn indented(text: &str, indent: usize) -> String {
    text.split('\n')
        .map(|line| match line {
            "" => String::new(),
            line => format!("{:indent$}{line}", ""),
        })
        .collect::<Vec<_>>()
        .join("\n")
}

/// The edit writing `to` for the whole lines `from`, both set `indent` deep;
/// an empty `to` drops them.
fn lines(file: &'static str, indent: usize, from: &str, to: &str) -> Edit {
    let to = match to {
        "" => "\n".to_string(),
        to => format!("\n{}\n", indented(to, indent)),
    };
    edit(file, &format!("\n{}\n", indented(from, indent)), &to)
}

/// [`lines`] in the sync example and, one level deeper, in the async one.
fn twice(file: &'static str, indent: usize, from: &str, to: &str) -> Vec<Edit> {
    vec![
        lines(file, indent, from, to),
        lines(file, indent + 4, from, to),
    ]
}

/// [`lines`] for a whole call, in the sync example and, awaited, in the async
/// one.
fn called(file: &'static str, indent: usize, from: &str, to: &str) -> Vec<Edit> {
    let awaited = |call: &str| format!("await {call}");
    vec![
        lines(file, indent, from, to),
        lines(file, indent + 4, &awaited(from), &awaited(to)),
    ]
}

/// `compare` passes, naming each of `ids` among the departures applied.
fn assert_departures(spec: &str, edits: &[Edit], ids: &[&str]) {
    let (code, said) = compare(spec, edits);
    assert_eq!(code, Some(0), "{said}");
    for id in ids {
        assert!(said.contains(id), "{id} not applied:\n{said}");
    }
}

/// `repeated-credential-beside-none-arguments`: `push/client.py` holds both a
/// repeated `api_key` and a docstring call without its required nullable
/// `device_name`, so the file no longer equals crozier's once the repeats go.
const CREDENTIAL: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
security: [{SessionToken: []}, {ApiKey: []}]
paths:
  /push:
    post:
      operationId: subscribe
      tags: [push]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [token, deviceName]
              properties:
                token: {type: string}
                deviceName: {type: string, nullable: true}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  securitySchemes:
    SessionToken: {type: apiKey, in: header, name: X-API-KEY}
    ApiKey: {type: apiKey, in: header, name: API-KEY}
"#;

#[test]
fn a_repeated_credential_is_explained_beside_a_missing_none_argument() {
    let client = "src/fern/push/client.py";
    let edits: Vec<Edit> = [
        vec![lines(
            client,
            12,
            r#"api_key="YOUR_API_KEY","#,
            r#"api_key="YOUR_API_KEY",
api_key="YOUR_API_KEY","#,
        )],
        twice(client, 12, "device_name=None,", ""),
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(
        CREDENTIAL,
        &edits,
        &[
            "repeated-credential-example-keyword",
            "docstring-required-nullable-none",
        ],
    );
    // Near miss: an argument the constructor does not repeat.
    assert_unrelated_difference_reported(
        CREDENTIAL,
        &edits,
        edit(
            client,
            r#"            base_url="https://yourhost.com/path/to/api",
        )
        client."#,
            r#"            base_url="https://yourhost.com/path/to/api",
            timeout=20.0,
        )
        client."#,
        ),
    );
}

/// `union-example-heuristic-required-enum`: the declared recipient has no `name`
/// and no `type`, which `RecipientGroup` requires, and satisfies `Recipient`. The
/// union carries a `discriminator` no mapping resolves, and another example of the
/// file imports a type of its own.
const ANYOFDISC: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /documents:
    post:
      operationId: create_document
      tags: [documents]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Document'}
            example:
              recipients:
                - {role: Client, email: client@example.com}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /audits:
    post:
      operationId: create_audit
      tags: [documents]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [kind]
              properties:
                kind: {$ref: '#/components/schemas/AuditKind'}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    AuditKind: {type: string, enum: [full, part]}
    Document:
      type: object
      required: [recipients]
      properties:
        recipients:
          type: array
          items:
            anyOf:
              - $ref: '#/components/schemas/Recipient'
              - $ref: '#/components/schemas/RecipientGroup'
            discriminator: {propertyName: type}
    Recipient:
      type: object
      required: [email]
      properties:
        email: {type: string}
        role: {type: string}
        phone: {type: string}
        first_name: {type: string}
    RecipientGroup:
      type: object
      required: [name, type]
      properties:
        role: {type: string}
        name: {type: string}
        type: {type: string, enum: [recipient_group]}
"#;

#[test]
fn a_union_with_a_discriminator_still_constructs_the_member_its_example_fits() {
    let client = "src/fern/documents/client.py";
    let ours = r#"Recipient(
    email="client@example.com",
    role="Client",
)"#;
    let theirs = r#"RecipientGroup(
    role="Client",
    name="name",
    type="recipient_group",
)"#;
    let edits: Vec<Edit> = [
        twice(client, 16, ours, theirs),
        twice("README.md", 8, ours, theirs),
        vec![lines("reference.md", 8, ours, theirs)],
        vec![
            edit(
                "README.md",
                "FernApi, Recipient\n",
                "FernApi, RecipientGroup\n",
            ),
            edit(
                "reference.md",
                "FernApi, Recipient\n",
                "FernApi, RecipientGroup\n",
            ),
            edit(client, "FernApi, Recipient\n", "FernApi, RecipientGroup\n"),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(ANYOFDISC, &edits, &["example-contradicted-union-variant"]);
    // Near miss: the other example's import.
    assert_unrelated_difference_reported(
        ANYOFDISC,
        &edits,
        edit(
            client,
            "from fern import AuditKind, FernApi\n",
            "from fern import AuditKind, FernApi, RecipientGroup\n",
        ),
    );
}

/// `unsatisfied-body-wrapped-import-unrecognised`: the added `data` constructs a
/// class whose import ruff wraps over three lines.
const WRAPIMPORT: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /content-library-items:
    post:
      operationId: create_content_library_item_from_upload
      tags: [content_library_items]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              minProperties: 1
              properties:
                data:
                  type: object
                  required: [name]
                  properties: {name: {type: string}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn an_added_arguments_import_is_explained_over_several_lines() {
    let client = "src/fern/content_library_items/client.py";
    let ours = r#"client.content_library_items.create_content_library_item_from_upload(
    data=CreateContentLibraryItemFromUploadRequestData(
        name="name",
    ),
)"#;
    let theirs = "client.content_library_items.create_content_library_item_from_upload()";
    let ours_2 =
        "from fern.content_library_items import CreateContentLibraryItemFromUploadRequestData\n";
    let edits: Vec<Edit> = [
        called(client, 8, ours, theirs),
        called("README.md", 0, ours, theirs),
        vec![lines("reference.md", 0, ours, theirs)],
        vec![
            edit(
                client,
                r"        from fern.content_library_items import (
            CreateContentLibraryItemFromUploadRequestData,
        )

        from fern import FernApi
",
                "        from fern import FernApi\n",
            ),
            edit(
                client,
                r"        import asyncio

        from fern.content_library_items import (
            CreateContentLibraryItemFromUploadRequestData,
        )
",
                "        import asyncio\n",
            ),
            edit("README.md", ours_2, ""),
            edit("reference.md", ours_2, ""),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(WRAPIMPORT, &edits, &["unsatisfied-body-example-arguments"]);
    // Near miss: an import the added argument does not use.
    assert_unrelated_difference_reported(
        WRAPIMPORT,
        &edits,
        edit(
            client,
            r"        from fern import FernApi

        client",
            r"        from fern import AsyncFernApi, FernApi

        client",
        ),
    );
}

/// `required-query-array-example-import-joined`: the array's items are models, and
/// without theirs the async docstring's import closes up on one line.
const QUERYARRAY: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /snapshots:
    get:
      operationId: get_batch_delete_cluster_snapshots
      parameters:
        - name: identifiers
          in: query
          required: true
          schema:
            type: array
            items:
              type: object
              required: [snapshot_identifier]
              properties: {snapshot_identifier: {type: string}}
        - {name: version, in: query, required: true, schema: {type: string}}
      responses: {'200': {description: ok, content: {text/xml: {schema: {type: string}}}}}
"#;

#[test]
fn a_required_query_array_of_models_is_explained_with_its_import() {
    let client = "src/fern/client.py";
    let ours = r#"identifiers=[
    GetBatchDeleteClusterSnapshotsRequestIdentifiersItem(
        snapshot_identifier="snapshot_identifier",
    )
],"#;
    let ours_2 = ", GetBatchDeleteClusterSnapshotsRequestIdentifiersItem\n";
    let edits: Vec<Edit> = [
        twice(client, 12, ours, ""),
        twice("README.md", 4, ours, ""),
        vec![lines("reference.md", 4, ours, "")],
        vec![
            edit("README.md", ours_2, "\n"),
            edit("reference.md", ours_2, "\n"),
            edit(
                client,
                "import FernApi, GetBatchDeleteClusterSnapshotsRequestIdentifiersItem\n",
                "import FernApi\n",
            ),
            edit(
                client,
                r"import (
            AsyncFernApi,
            GetBatchDeleteClusterSnapshotsRequestIdentifiersItem,
        )
",
                "import AsyncFernApi\n",
            ),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(QUERYARRAY, &edits, &["required-query-array-example"]);
    // Near miss: another argument.
    assert_unrelated_difference_reported(
        QUERYARRAY,
        &edits,
        edit(client, r#"version="version""#, r#"version="other""#),
    );
}

/// `wrapped-scalar-union-member-docs-example`: `quantity_string` maps to a plain
/// string, held whole in the wrapper's `value`. The certified pair writes three
/// lines only where the constructor would pass 80 columns on one.
const WRAPSCALAR: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /assets:
    post:
      operationId: create_asset
      tags: [assets]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [soc, consumption_capacity_limit_of_site]
              properties:
                soc: {$ref: '#/components/schemas/VariableQuantity'}
                consumption_capacity_limit_of_site: {$ref: '#/components/schemas/VariableQuantity'}
              x-order: 1
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Quantity: {type: string}
    Sensor: {type: object, required: [sensor], properties: {sensor: {type: integer}}}
    VariableQuantity:
      oneOf:
        - $ref: '#/components/schemas/Quantity'
        - $ref: '#/components/schemas/Sensor'
      discriminator:
        propertyName: kind
        mapping:
          quantity_string: '#/components/schemas/Quantity'
          sensor_reference: '#/components/schemas/Sensor'
"#;

#[test]
fn a_wrapped_scalar_member_is_explained_on_one_line_and_on_three() {
    let ours = r#"soc=VariableQuantity_QuantityString(value="soc"),"#;
    let theirs = r"soc=VariableQuantity_QuantityString(
    quantity_string=,
),";
    let ours_2 = r#"consumption_capacity_limit_of_site=VariableQuantity_QuantityString(
    value="consumption_capacity_limit_of_site"
),"#;
    let theirs_2 = r"consumption_capacity_limit_of_site=VariableQuantity_QuantityString(
    quantity_string=,
),";
    let edits: Vec<Edit> = [
        twice("README.md", 4, ours, theirs),
        twice("README.md", 4, ours_2, theirs_2),
        vec![lines("reference.md", 4, ours, theirs)],
        vec![lines("reference.md", 4, ours_2, theirs_2)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(WRAPSCALAR, &edits, &["wrapped-union-member-docs-example"]);
    // Near miss: an empty constructor on one line.
    assert_unrelated_difference_reported(
        WRAPSCALAR,
        &edits,
        edit(
            "reference.md",
            r"    soc=VariableQuantity_QuantityString(
        quantity_string=,
    ),",
            "    soc=VariableQuantity_QuantityString(quantity_string=,),",
        ),
    );
}

/// `wildcard-download-docstring-omits-required-query`: a `*/*` download whose
/// required query enum the certified pair leaves out of the docstrings as well.
const DOWNLOAD: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /files/{id}/export:
    get:
      operationId: export
      tags: [files]
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
        - {name: format, in: query, required: true, schema: {type: string, enum: [pdf, csv]}}
      responses: {'404': {description: none, content: {application/json: {schema: {type: string}}}}, '200': {description: ok, content: {'*/*': {schema: {type: string, format: binary}, example: (a file)}}}}
"#;

#[test]
fn a_download_passes_its_required_query_enum_in_docstrings() {
    let client = "src/fern/files/client.py";
    let ours = "format=ExportRequestFormat.PDF,";
    let ours_2 = "from fern.files import ExportRequestFormat\n";
    let edits: Vec<Edit> = [
        twice(client, 12, ours, ""),
        twice("README.md", 4, ours, ""),
        vec![lines("reference.md", 4, ours, "")],
        vec![
            edit("README.md", ours_2, ""),
            edit("reference.md", ours_2, ""),
            edit(
                client,
                r"        from fern.files import ExportRequestFormat

",
                "",
            ),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(DOWNLOAD, &edits, &["markdown-omitted-required-argument"]);
    // Near miss: another argument of the call.
    assert_unrelated_difference_reported(
        DOWNLOAD,
        &edits,
        edit(
            client,
            r#"
            id="id",
"#,
            r#"
            id="other",
"#,
        ),
    );
}

/// `omitted-required-arguments-bare-call`: the operation declares code samples and
/// takes only required query parameters, so the certified pair's call closes on
/// its opening line.
const BARECALL: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /applications/export:
    get:
      operationId: export_application
      tags: [applications]
      x-code-samples: [{lang: Shell, source: curl https://hive.example.com/applications/export}]
      parameters:
        - {name: app_name, in: query, required: true, schema: {type: string}}
        - {name: owner, in: query, required: true, schema: {type: string}}
      responses: {'404': {description: none, content: {application/json: {schema: {type: string}}}}, '200': {description: ok, content: {application/zip: {schema: {type: string, format: binary}}}}}
"#;

#[test]
fn a_call_left_without_any_argument_is_explained() {
    let ours = r#"client.applications.export_application(
    app_name="app_name",
    owner="owner",
)"#;
    let theirs = "client.applications.export_application()";
    let edits: Vec<Edit> = [
        called("src/fern/applications/client.py", 8, ours, theirs),
        called("README.md", 0, ours, theirs),
        vec![lines("reference.md", 0, ours, theirs)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(BARECALL, &edits, &["markdown-omitted-required-argument"]);
    // Near miss: another method called.
    assert_unrelated_difference_reported(
        BARECALL,
        &edits,
        edit(
            "reference.md",
            theirs,
            "client.applications.import_application()",
        ),
    );
}

/// `omitted-required-arguments-trimmed-import`: the omitted `messages` construct
/// `ChatMessage`, which the shared import line then names on crozier's side alone.
const TRIMIMPORT: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /chat:
    post:
      operationId: ask
      tags: [assistant]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Question'}
      responses:
        '200': {description: ok, content: {application/octet-stream: {schema: {type: string, format: binary}}}}
        '404': {description: none, content: {application/json: {schema: {type: string}}}}
  /questions:
    get:
      operationId: list_questions
      tags: [assistant]
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Question:
      type: object
      example: {connectorId: conn-001, messages: [{role: user}], persist: true}
      required: [connectorId, messages, persist]
      properties:
        connectorId: {type: string}
        messages: {type: array, items: {$ref: '#/components/schemas/ChatMessage'}}
        persist: {type: boolean}
    ChatMessage: {type: object, required: [role], properties: {role: {type: string}}}
"#;

#[test]
fn an_import_the_omitted_arguments_alone_use_is_explained() {
    let client = "src/fern/assistant/client.py";
    let ours = r#"client.assistant.ask(
    connector_id="connectorId",
    messages=[
        ChatMessage(
            role="role",
        ),
        ChatMessage(
            role="role",
        )
    ],
    persist=True,
)"#;
    let edits: Vec<Edit> = [
        called(
            client,
            8,
            r#"client.assistant.ask(
    connector_id="connectorId",
    messages=[
        ChatMessage(
            role="role",
        ),
        ChatMessage(
            role="role",
        ),
    ],
    persist=True,
)"#,
            "client.assistant.ask()",
        ),
        called("README.md", 0, ours, "client.assistant.ask()"),
        vec![lines("reference.md", 0, ours, "client.assistant.ask()")],
        vec![
            edit("README.md", ", ChatMessage\n", "\n"),
            edit("reference.md", ", ChatMessage\n", "\n"),
            edit(
                client,
                "from fern import ChatMessage, FernApi\n",
                "from fern import FernApi\n",
            ),
            edit(client, "AsyncFernApi, ChatMessage\n", "AsyncFernApi\n"),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(TRIMIMPORT, &edits, &["markdown-omitted-required-argument"]);
    // Near miss: an import neither call uses.
    assert_unrelated_difference_reported(
        TRIMIMPORT,
        &edits,
        edit(
            client,
            r"        from fern import FernApi

        client",
            r"        from fern import ChatRole, FernApi

        client",
        ),
    );
}

/// `bare-inline-object-body-required`: a `required: false` body of a bare
/// `{type: object}`, whose optional annotation takes the signature past one line.
const BAREOBJECT: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /login:
    post:
      operationId: login
      tags: [auth]
      requestBody:
        required: false
        content: {application/json: {schema: {type: object}}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn an_optional_bare_object_body_is_explained_where_its_type_wraps() {
    let client = "src/fern/auth/client.py";
    let ours = r"
        self,
        *,
        request: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ";
    let theirs = r"
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ";
    let raw = "src/fern/auth/raw_client.py";
    let ours_2 = "request : typing.Optional[typing.Dict[str, typing.Any]]";
    let theirs_2 = "request : typing.Dict[str, typing.Any]";
    let theirs_3 = r"
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[str] = None
    ) -> ";
    let edits: Vec<Edit> = [vec![
        edit(client, ours, theirs),
        edit(raw, ours, theirs),
        edit(client, ours_2, theirs_2),
        edit(raw, ours_2, theirs_2),
        edit(
            "reference.md",
            "**request:** `typing.Optional[typing.Dict[str, typing.Any]]`",
            "**request:** `typing.Dict[str, typing.Any]`",
        ),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(
        BAREOBJECT,
        &edits,
        &["unrequired-typeless-object-body-optional"],
    );
    // Near miss: another argument's type.
    assert_unrelated_difference_reported(BAREOBJECT, &edits, edit(client, theirs, theirs_3));
}

/// `range-success-binary-response`: the one success is `2XX`, answering a file. The
/// certified pair's method returns `None` and drops the bytes.
const RANGEBIN: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /files/{id}/content:
    get:
      operationId: get_content
      tags: [files]
      parameters: [{name: id, in: path, required: true, schema: {type: string}}]
      responses: {2XX: {description: ok, content: {application/octet-stream: {schema: {type: string, format: binary}}}}}
"#;

/// The edits writing the pair's methods, which drop the answered file.
fn discarded() -> Vec<Edit> {
    let client = "src/fern/files/client.py";
    let ours = " You can pass in configuration such as `chunk_size`, and more to customize the request and response.";
    let raw = "src/fern/files/raw_client.py";
    let ours_2 = r"(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:";
    let theirs =
        "(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:";
    let ours_3 = r"(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:";
    let ours_4 = r"        with self._raw_client.get_content(id, request_options=request_options) as r:
            yield from r.data
";
    let theirs_2 = r"        _response = self._raw_client.get_content(id, request_options=request_options)
        return _response.data
";
    let ours_5 = r"        async with self._raw_client.get_content(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
";
    let theirs_3 = r"        _response = await self._raw_client.get_content(id, request_options=request_options)
        return _response.data
";
    let ours_6 = r"(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:";
    let theirs_4 = "(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:";
    let ours_7 = r#"        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()
"#;
    let theirs_5 = r"        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
";
    let ours_8 = r#"        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()
"#;
    let theirs_6 = r"        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
";
    [vec![
        edit(client, ours, ""),
        edit(raw, ours, ""),
        edit(
            "reference.md",
            r#"client.py#L25-L53">get_content</a>(...) -> typing.Iterator[bytes]</code>"#,
            r#"client.py#L25-L50">get_content</a>(...)</code>"#,
        ),
        edit(raw, "import contextlib\n", ""),
        edit(raw, "    @contextlib.contextmanager\n", ""),
        edit(raw, "    @contextlib.asynccontextmanager\n", ""),
        edit(client, ours_2, theirs),
        edit(client, ours_3, theirs),
        edit(
            client,
            r"        typing.Iterator[bytes]

",
            "        None\n",
        ),
        edit(
            client,
            r"        typing.AsyncIterator[bytes]

",
            "        None\n",
        ),
        edit(client, ours_4, theirs_2),
        edit(client, ours_5, theirs_3),
        edit(raw, ours_6, theirs_4),
        edit(
            raw,
            ") -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:",
            ") -> AsyncHttpResponse[None]:",
        ),
        edit(
            raw,
            r"        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

",
            "        HttpResponse[None]\n",
        ),
        edit(
            raw,
            r"        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

",
            "        AsyncHttpResponse[None]\n",
        ),
        edit(
            raw,
            "        async with self._client_wrapper.httpx_client.stream(",
            "        _response = await self._client_wrapper.httpx_client.request(",
        ),
        edit(
            raw,
            "        with self._client_wrapper.httpx_client.stream(",
            "        _response = self._client_wrapper.httpx_client.request(",
        ),
        edit(raw, ours_7, theirs_5),
        edit(raw, ours_8, theirs_6),
    ]]
    .into_iter()
    .flatten()
    .collect()
}

#[test]
fn a_file_answered_under_a_status_range_is_streamed() {
    let edits = discarded();
    assert_departures(RANGEBIN, &edits, &["range-success-binary-response"]);
    // Near miss: another request beneath the discarded body.
    assert_unrelated_difference_reported(
        RANGEBIN,
        &edits,
        edit(
            "src/fern/files/raw_client.py",
            r#"method="GET""#,
            r#"method="POST""#,
        ),
    );
}

#[test]
fn a_file_answered_under_a_plain_status_is_no_range_departure() {
    // Undescribed, the answer generates under `200` the raw client it does under `2XX`.
    let plain = RANGEBIN.replace("2XX: {description: ok", "'200': {description: ''");
    let edits: Vec<Edit> = discarded()
        .into_iter()
        .filter(|edit| edit.file.ends_with("raw_client.py"))
        .collect();
    let (code, said) = compare(&plain, &edits);
    assert_eq!(code, Some(3), "{said}");
    assert!(!said.contains("range-success-binary-response"), "{said}");
}

/// `sole-required-nullable-example-argument`: `workspaceId` is the operation's only
/// argument, so the certified pair's docstring call is bare.
const SOLENULL: &str = r#"openapi: 3.1.0
info: {title: Hive, version: "1"}
paths:
  /workspace:
    patch:
      operationId: set_workspace
      tags: [users]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [workspaceId]
              properties:
                workspaceId:
                  oneOf: [{type: string, format: uuid}, {type: 'null'}]
                  examples: [7d0f7c43-5f42-4d53-8a3b-1c5d3a0d6f11]
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn a_sole_required_nullable_argument_passes_its_declared_example() {
    let ours = r#"workspace_id="7d0f7c43-5f42-4d53-8a3b-1c5d3a0d6f11","#;
    let edits: Vec<Edit> = [
        called(
            "src/fern/users/client.py",
            8,
            r#"client.users.set_workspace(
    workspace_id="7d0f7c43-5f42-4d53-8a3b-1c5d3a0d6f11",
)"#,
            "client.users.set_workspace()",
        ),
        twice("README.md", 4, ours, "workspace_id=None,"),
        vec![lines("reference.md", 4, ours, "workspace_id=None,")],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(SOLENULL, &edits, &["declared-example-over-placeholder"]);
    // Near miss: another value.
    assert_unrelated_difference_reported(
        SOLENULL,
        &edits,
        edit(
            "reference.md",
            "workspace_id=None",
            r#"workspace_id="other""#,
        ),
    );
}

/// `repeated-wrapped-name-example-overlaps`: both operations pass `name` and the
/// same list, so their docstring calls end in the same lines.
const WRAPNAME: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /pools:
    post:
      operationId: create_pool
      tags: [admin]
      requestBody: &body
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [name, items]
              properties:
                name: {type: string}
                items: {type: array, minItems: 2, items: {type: string, format: uuid}}
      responses: &plain {'200': {description: ok, content: {text/plain: {schema: {type: string}}}}}
  /pools/swap:
    post:
      operationId: swap_pool
      tags: [admin]
      requestBody: *body
      responses: *plain
"#;

#[test]
fn two_calls_ending_alike_each_keep_their_repaired_list() {
    let client = "src/fern/admin/client.py";
    let ours = r#"items=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32"
],"#;
    let theirs = r#"items=[
    "items",
    "items"
],"#;
    let edits: Vec<Edit> = [
        twice(
            client,
            12,
            r#"items=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
],"#,
            r#"items=["items", "items"],"#,
        ),
        twice("README.md", 4, ours, theirs),
        vec![lines("reference.md", 4, ours, theirs)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(WRAPNAME, &edits, &["schema-rejected-name-example"]);
    // Near miss: another placeholder.
    assert_unrelated_difference_reported(
        WRAPNAME,
        &edits,
        edit(
            client,
            r#"            items=["items", "items"],
        )
        """
        _response = self._raw_client.swap_pool"#,
            r#"            items=["items", "other"],
        )
        """
        _response = self._raw_client.swap_pool"#,
        ),
    );
}

/// `rejected-placeholder-list-wraps-with-several-items`: two UUIDs take a line
/// each where the certified pair's names share one.
const UUIDLIST: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /regradings:
    post:
      operationId: create_regrading
      tags: [regradings]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [ids, user_ids]
              properties:
                ids: {type: array, minItems: 2, items: {type: string, format: uuid}}
                user_ids: {type: array, minItems: 2, items: {type: string, format: uuid}}
      responses: {'200': {description: ok, content: {text/plain: {schema: {type: string}}}}}
"#;

#[test]
fn a_rejected_list_of_several_items_is_explained_where_it_wraps() {
    let client = "src/fern/regradings/client.py";
    let ours = r#"ids=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32"
],"#;
    let theirs = r#"ids=[
    "ids",
    "ids"
],"#;
    let ours_2 = r#"user_ids=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32"
],"#;
    let theirs_2 = r#"user_ids=[
    "user_ids",
    "user_ids"
],"#;
    let edits: Vec<Edit> = [
        twice(
            client,
            12,
            r#"ids=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
],"#,
            r#"ids=["ids", "ids"],"#,
        ),
        twice("README.md", 4, ours, theirs),
        vec![lines("reference.md", 4, ours, theirs)],
        twice(
            client,
            12,
            r#"user_ids=[
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
    "d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32",
],"#,
            r#"user_ids=["user_ids", "user_ids"],"#,
        ),
        twice("README.md", 4, ours_2, theirs_2),
        vec![lines("reference.md", 4, ours_2, theirs_2)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(UUIDLIST, &edits, &["schema-rejected-name-example"]);
    // Near miss: a list of another length.
    assert_unrelated_difference_reported(
        UUIDLIST,
        &edits,
        edit(
            client,
            r#"ids=["ids", "ids"]"#,
            r#"ids=["ids", "ids", "ids"]"#,
        ),
    );
}

/// `declared-timestamp-departure-misses-sources`: the unquoted dates are the
/// property's own `example`, a request media type's `example`, and a named example
/// reached by `$ref`.
const DECLARED: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /visits:
    post:
      operationId: create_visit
      tags: [visits]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [day, seen_at]
              properties:
                day: {type: string, format: date, example: 2031-04-02}
                seen_at: {type: string, format: date-time, example: 2031-04-02T08:15:00Z}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /pickups:
    post:
      operationId: create_pickup
      tags: [pickups]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [pickup_date]
              properties: {pickup_date: {type: string, format: date}}
            examples: {standard: {$ref: '#/components/examples/Pickup'}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /profiles:
    post:
      operationId: create_profile
      tags: [profiles]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [joined_at]
              properties: {joined_at: {type: string, format: date-time}}
            example: {joined_at: 2032-05-06T10:20:30Z}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  examples:
    Pickup: {value: {pickup_date: 2033-07-08}}
"#;

#[test]
fn a_declared_timestamp_is_explained_wherever_the_document_gives_it() {
    let client = "src/fern/visits/client.py";
    let theirs = r#""2024-01-15 09:30:00+00:00","#;
    let ours = r#""2031-04-02T08:15:00+00:00""#;
    let theirs_2 = r#""2024-01-15T09:30:00+00:00""#;
    let edits: Vec<Edit> = [vec![
        edit(client, r#""2031-04-02","#, r#""2023-01-15","#),
        edit(client, r#""2031-04-02 08:15:00+00:00","#, theirs),
        edit(
            "src/fern/pickups/client.py",
            r#""2033-07-08","#,
            r#""2023-01-15","#,
        ),
        edit(
            "src/fern/profiles/client.py",
            r#""2032-05-06 10:20:30+00:00","#,
            theirs,
        ),
        edit("reference.md", r#""2031-04-02""#, r#""2023-01-15""#),
        edit("reference.md", r#""2033-07-08""#, r#""2023-01-15""#),
        edit("reference.md", ours, theirs_2),
        edit("reference.md", r#""2032-05-06T10:20:30+00:00""#, theirs_2),
        edit("README.md", r#""2031-04-02""#, r#""2023-01-15""#),
        edit("README.md", ours, theirs_2),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(DECLARED, &edits, &["declared-timestamp-property-example"]);
    // Near miss: a value that is no placeholder of the pair.
    assert_unrelated_difference_reported(
        DECLARED,
        &edits,
        edit(
            "reference.md",
            r#"day=datetime.date.fromisoformat("2023-01-15")"#,
            r#"day=datetime.date.fromisoformat("2023-01-16")"#,
        ),
    );
}

/// `unquoted-date-parameter-example` and `unquoted-date-required-parameter`: the
/// optional date is left out by the certified pair and the required one replaced by
/// its placeholder.
const DATEPARAM: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /trigger:
    post:
      operationId: trigger
      tags: [billing]
      parameters:
        - {name: start_date, in: query, required: true, schema: {type: string, format: date}, example: 2031-04-02}
        - {name: end_date, in: query, schema: {type: string, format: date}, example: 2031-05-03}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn an_unquoted_date_parameter_keeps_its_declared_date() {
    let client = "src/fern/billing/client.py";
    let ours = r#"end_date=datetime.date.fromisoformat("2031-05-03"),"#;
    let edits: Vec<Edit> = [
        vec![edit(client, r#""2031-04-02","#, r#""2023-01-15","#)],
        twice(
            client,
            12,
            r#"end_date=datetime.date.fromisoformat(
    "2031-05-03",
),"#,
            "",
        ),
        twice("README.md", 4, ours, ""),
        vec![lines("reference.md", 4, ours, "")],
        vec![
            edit("README.md", r#""2031-04-02""#, r#""2023-01-15""#),
            edit("reference.md", r#""2031-04-02""#, r#""2023-01-15""#),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(DATEPARAM, &edits, &["unquoted-timestamp-parameter-example"]);
    // Near miss: a date the document does not declare.
    assert_unrelated_difference_reported(
        DATEPARAM,
        &edits,
        edit("reference.md", r#""2023-01-15""#, r#""2023-01-16""#),
    );
}

/// `nested-anyof-arm-argument`: `Institution`, a list item, requires `email` only
/// through an `anyOf` inside its `allOf`.
const ARMANY: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /collections:
    post:
      operationId: create_collection
      tags: [collections]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [institutions]
              properties:
                institutions: {type: array, items: {$ref: '#/components/schemas/Institution'}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Institution:
      type: object
      allOf:
        - {type: object, required: [name], properties: {name: {type: string}}}
        - anyOf:
            - {type: object, required: [email], properties: {email: {type: string, format: email}}}
            - {type: object, required: [phone], properties: {phone: {type: string}}}
"#;

#[test]
fn a_property_one_arm_demands_is_passed_to_its_own_model() {
    let ours = r#"email="user@example.com","#;
    let edits: Vec<Edit> = [
        twice("src/fern/collections/client.py", 20, ours, ""),
        twice("README.md", 12, ours, ""),
        vec![lines("reference.md", 12, ours, "")],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(ARMANY, &edits, &["unsatisfied-body-example-arguments"]);
    // Near miss: another value of the same model.
    assert_unrelated_difference_reported(
        ARMANY,
        &edits,
        edit("reference.md", r#"name="name""#, r#"name="other""#),
    );
}

/// `allof-required-argument-in-union-member`: `RegularExchange`, one member of the
/// body's union, requires `shift_id` only through its `allOf`.
const ALLOFUNION: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /exchanges:
    post:
      operationId: create_exchange
      tags: [exchanges]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/RegularExchange'
                - $ref: '#/components/schemas/TransferExchange'
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    ExchangeBase:
      type: object
      required: [comment]
      properties: {comment: {type: string}}
    RegularExchange:
      allOf:
        - $ref: '#/components/schemas/ExchangeBase'
        - {required: [shift_id]}
        - {type: object, properties: {shift_id: {type: string}, note: {type: string}}}
    TransferExchange:
      allOf:
        - $ref: '#/components/schemas/ExchangeBase'
        - {required: [user_id]}
        - {type: object, properties: {user_id: {type: string}}}
"#;

#[test]
fn a_union_members_all_of_requirement_is_passed_to_that_member() {
    let edits: Vec<Edit> = [
        twice(
            "src/fern/exchanges/client.py",
            16,
            r#"shift_id="shift_id","#,
            "",
        ),
        twice("README.md", 8, r#"shift_id="shift_id","#, ""),
        vec![lines("reference.md", 8, r#"shift_id="shift_id","#, "")],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(ALLOFUNION, &edits, &["allof-required-body-argument"]);
    // Near miss: an argument no member requires.
    assert_unrelated_difference_reported(
        ALLOFUNION,
        &edits,
        edit(
            "reference.md",
            "        comment=\"comment\",\n",
            r#"        comment="comment",
        note="note",
"#,
        ),
    );
}

/// `minimal-call-annotated-member-example`: both optional parameters take their
/// example from an inline `allOf` member, one through its array's items, whose
/// `group_ids[]` Markdown names `group_ids_array`.
const MINIMAL: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /shifts:
    get:
      operationId: get_shifts
      tags: [shifts]
      parameters:
        - name: group_ids[]
          in: query
          schema: {type: array, items: {$ref: '#/components/schemas/GroupId'}}
        - {name: user_id, in: query, schema: {$ref: '#/components/schemas/UserId'}}
        - {name: week_date, in: query, required: true, schema: {type: string}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    StringId: {type: string}
    GroupId: {allOf: [{$ref: '#/components/schemas/StringId'}, {example: group1}]}
    UserId: {allOf: [{$ref: '#/components/schemas/StringId'}, {example: user1}]}
"#;

#[test]
fn a_minimal_call_leaves_out_an_example_an_all_of_member_annotates() {
    let theirs = r#"group_ids_array=[
    "group1"
],
user_id="user1",
week_date="week_date","#;
    let edits: Vec<Edit> = [
        twice(
            "src/fern/shifts/client.py",
            12,
            r#"week_date="week_date","#,
            r#"group_ids=["group1"],
user_id="user1",
week_date="week_date","#,
        ),
        twice("README.md", 4, r#"week_date="week_date","#, theirs),
        vec![lines(
            "reference.md",
            4,
            r#"week_date="week_date","#,
            theirs,
        )],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(MINIMAL, &edits, &["minimal-worked-call-optional-parameter"]);
    // Near miss: a value no component declares.
    assert_unrelated_difference_reported(
        MINIMAL,
        &edits,
        edit("reference.md", r#"user_id="user1""#, r#"user_id="user2""#),
    );
}

/// `optional-array-param-alias-item-minimal-call-unrecognised`: the items of an
/// optional list are an alias of a component that declares the example, and the
/// alias declares another.
const ALIASLIST: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /assets:
    get:
      operationId: get_assets
      tags: [assets]
      parameters:
        - name: id
          in: query
          schema: {type: array, items: {$ref: '#/components/schemas/AssetId'}}
        - {name: address, in: query, required: true, schema: {type: string}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Hash: {type: string, example: aaaa1111}
    AssetId: {title: Asset ID, example: bbbb2222, allOf: [{$ref: '#/components/schemas/Hash'}]}
"#;

#[test]
fn a_minimal_call_leaves_out_a_list_of_an_aliased_component() {
    let wrapped = r#"id=[
    "aaaa1111"
],
address="address","#;
    let edits: Vec<Edit> = [
        twice(
            "src/fern/assets/client.py",
            12,
            r#"address="address","#,
            r#"id=["aaaa1111"],
address="address","#,
        ),
        twice("README.md", 4, r#"address="address","#, wrapped),
        vec![lines("reference.md", 4, r#"address="address","#, wrapped)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(
        ALIASLIST,
        &edits,
        &["minimal-worked-call-optional-parameter"],
    );
    // Near miss: the alias's own example, which the pair never passes.
    assert_unrelated_difference_reported(
        ALIASLIST,
        &edits,
        edit("reference.md", "aaaa1111", "bbbb2222"),
    );
}

/// `read-only-request-example-field`: `link` is read-only on `Interface`, whose
/// declared request example gives it, and is also an optional argument of
/// `find_interfaces`.
const READONLYLINK: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /interfaces:
    get:
      operationId: find_interfaces
      tags: [interfaces]
      parameters:
        - {name: area, in: query, required: true, schema: {type: string}}
        - {name: link, in: query, schema: {type: boolean}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
    post:
      operationId: create_interface
      tags: [interfaces]
      requestBody:
        required: true
        content:
          application/json:
            schema: {oneOf: [{$ref: '#/components/schemas/Interface'}, {$ref: '#/components/schemas/Vlan'}]}
            examples: {bridge: {value: {name: bridge0, link: true}}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Interface:
      type: object
      required: [name]
      properties: {name: {type: string}, link: {type: boolean, readOnly: true}}
    Vlan:
      type: object
      required: [tag]
      properties: {tag: {type: integer}}
"#;

#[test]
fn a_read_only_field_is_excused_only_inside_the_model_that_declares_it() {
    let edits: Vec<Edit> = [
        twice(
            "src/fern/interfaces/client.py",
            16,
            r#"name="bridge0","#,
            r#"name="bridge0",
link=True,"#,
        ),
        vec![lines(
            "reference.md",
            8,
            r#"name="bridge0","#,
            r#"name="bridge0",
link=True,"#,
        )],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(READONLYLINK, &edits, &["read-only-request-example-field"]);
    // Near miss: the same name as an argument of a method, which no schema makes
    // read-only.
    assert_unrelated_difference_reported(
        READONLYLINK,
        &edits,
        lines(
            "reference.md",
            4,
            r#"area="area","#,
            r#"area="area",
link=True,"#,
        ),
    );
}

/// `closed-empty-object-example-repeated-neighbours` and
/// `closed-empty-object-example-rule-imprecise`: two operations take the closed empty
/// object in calls that end alike, a third an open object whose example is `{}`,
/// and the departure above them shifts every line after it.
const CLOSEDEMPTY: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /things/summary:
    get:
      operationId: summarize
      tags: [things]
      parameters:
        - {name: castes, in: query, required: true, schema: {type: array, items: {type: string}}}
        - {name: region, in: query, required: true, schema: {type: string}}
      responses: {'200': {description: ok, content: {text/plain: {schema: {type: string}}}}}
  /things/{id}/probe:
    post:
      operationId: probe
      parameters: [{name: id, in: path, required: true, schema: {type: string}}]
      tags: [things]
      requestBody: {required: true, content: {application/json: {schema: {type: object, additionalProperties: false}}}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /things/{id}/check:
    post:
      operationId: check
      parameters: [{name: id, in: path, required: true, schema: {type: string}}]
      tags: [things]
      requestBody: {required: true, content: {application/json: {schema: {type: object, additionalProperties: false}}}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /things/keep:
    post:
      operationId: keep
      tags: [things]
      requestBody: {required: true, content: {application/json: {schema: {type: object, example: {}}}}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn equal_looking_closed_empty_bodies_are_each_explained() {
    let client = "src/fern/things/client.py";
    let theirs = r#"request={
    "key": "value"
},"#;
    let edits: Vec<Edit> = [
        twice(client, 12, r#"castes=["castes"],"#, ""),
        vec![lines(
            "reference.md",
            4,
            r#"castes=[
    "castes"
],"#,
            "",
        )],
        twice("README.md", 4, "request={},", theirs),
        vec![lines(
            client,
            8,
            r#"client.things.probe(
    id="id",
    request={},
)"#,
            r#"client.things.probe(
    id="id",
    request={"key": "value"},
)"#,
        )],
        vec![lines(
            client,
            8,
            r#"client.things.check(
    id="id",
    request={},
)"#,
            r#"client.things.check(
    id="id",
    request={"key": "value"},
)"#,
        )],
        vec![lines(
            client,
            12,
            r#"await client.things.probe(
    id="id",
    request={},
)"#,
            r#"await client.things.probe(
    id="id",
    request={"key": "value"},
)"#,
        )],
        vec![lines(
            client,
            12,
            r#"await client.things.check(
    id="id",
    request={},
)"#,
            r#"await client.things.check(
    id="id",
    request={"key": "value"},
)"#,
        )],
        vec![lines("reference.md", 4, "request={},", theirs)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(
        CLOSEDEMPTY,
        &edits,
        &[
            "closed-empty-object-example",
            "required-query-array-example",
        ],
    );
    // Near miss: an open object crozier keeps.
    assert_unrelated_difference_reported(
        CLOSEDEMPTY,
        &edits,
        edit(
            "reference.md",
            r#"client.things.keep(
    request={
        "key": "value"
    },
)"#,
            r#"client.things.keep(
    request={
        "key": "other"
    },
)"#,
        ),
    );
}

/// `multipart-datetime-unused-json-docstring-mention`: the operation's description
/// names `application/json`, which is no use of the `json` module.
const MULTIPART: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /expenses:
    post:
      operationId: create_expense
      summary: Create an expense
      description: Answers `application/json`, and takes no json part.
      tags: [expenses]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [date]
              properties:
                date: {type: string, format: date-time}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn an_unused_json_import_is_explained_beside_a_mention_of_json() {
    let raw = "src/fern/expenses/raw_client.py";
    let edits: Vec<Edit> = [vec![
        edit(
            raw,
            r"import datetime as dt
import typing
",
            r"import datetime as dt
import json
import typing
",
        ),
        edit(
            raw,
            "jsonable_encoder(date)",
            "json.dumps(jsonable_encoder(date))",
        ),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(MULTIPART, &edits, &["multipart-datetime-part-text"]);
    // Near miss: another module's import.
    assert_unrelated_difference_reported(
        MULTIPART,
        &edits,
        edit(
            raw,
            "import json\n",
            r"import json
import uuid
",
        ),
    );
}

/// `binary-list-form-part-example`: the part is a list of a binary component.
const BINLIST: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /loaders:
    post:
      operationId: upload_files
      tags: [loaders]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [files]
              properties:
                files: {type: array, items: {$ref: '#/components/schemas/FormFile'}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components: {schemas: {FormFile: {type: string, format: binary}}}
"#;

#[test]
fn a_list_of_binary_parts_is_passed_bytes() {
    let client = "src/fern/loaders/client.py";
    let edits: Vec<Edit> = [
        vec![edit(client, r#"files=[b"files"]"#, r#"files=["files"]"#)],
        twice(
            "README.md",
            4,
            r#"files=[
    b"files"
],"#,
            r#"files=[
    "files"
],"#,
        ),
        vec![lines(
            "reference.md",
            4,
            r#"files=[
    b"files"
],"#,
            r#"files=[
    "files"
],"#,
        )],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(BINLIST, &edits, &["binary-form-part-example"]);
    // Near miss: another string.
    assert_unrelated_difference_reported(
        BINLIST,
        &edits,
        edit(client, r#"files=["files"]"#, r#"files=["other"]"#),
    );
}

/// `text-response-query-example-from-ref-schema`: the examples are on the
/// referenced schemas, and the certified pair's call passes nothing at all.
const TEXTREF: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /entries.csv:
    get:
      operationId: export_entries
      tags: [exports]
      parameters:
        - {name: tags, in: query, schema: {$ref: '#/components/schemas/Tags'}}
        - {name: created_by, in: query, schema: {$ref: '#/components/schemas/Creator'}}
      responses: {'200': {description: ok, content: {text/csv: {schema: {type: string}}}}}
components:
  schemas:
    Tags: {type: string, example: "organic,non-profit"}
    Creator: {type: string, example: john.smith@example.com}
"#;

#[test]
fn a_text_answers_optional_queries_pass_their_components_examples() {
    let ours = r#"client.exports.export_entries(
    tags="organic,non-profit",
    created_by="john.smith@example.com",
)"#;
    let theirs = "client.exports.export_entries()";
    let edits: Vec<Edit> = [
        called("src/fern/exports/client.py", 8, ours, theirs),
        called("README.md", 0, ours, theirs),
        vec![lines("reference.md", 0, ours, theirs)],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(TEXTREF, &edits, &["text-response-optional-query-examples"]);
    // Near miss: a value the component does not declare.
    assert_unrelated_difference_reported(
        TEXTREF,
        &edits,
        edit(
            "reference.md",
            theirs,
            r#"client.exports.export_entries(
    tags="other",
)"#,
        ),
    );
}

/// `request-parameter-row-with-query-between-fields`: the query parameter
/// `dependencies` stands between the body's required and optional fields.
const ALIASPARAMS: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /write:
    post:
      operationId: write_file
      tags: [shares]
      parameters:
        - {name: dependencies, in: query, schema: {type: string}}
      requestBody: &body
        required: true
        content: {application/json: {schema: {$ref: '#/components/schemas/FileRequest'}}}
      responses: &ok {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /files/:
    post:
      operationId: save_file_files__post
      tags: [shares]
      summary: Save File
      requestBody: *body
      responses: *ok
  /files:
    post:
      operationId: save_file_files_post
      tags: [shares]
      summary: Save File
      requestBody: *body
      responses: *ok
components:
  schemas:
    FileRequest:
      type: object
      title: FileRequest
      additionalProperties: true
      required: [filepath]
      properties: {filepath: {type: string}, host: {type: string}, port: {type: integer}}
"#;

#[test]
fn a_reference_lists_the_fields_around_a_query_parameter() {
    let edits: Vec<Edit> = [vec![
        edit(
            "reference.md",
            r"**filepath:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dependencies:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**host:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**port:** `typing.Optional[int]` 
    
",
            r"**request:** `FileRequest` 
    
</dd>
</dl>

<dl>
<dd>

**dependencies:** `typing.Optional[str]` 
    
",
        ),
        edit(
            "reference.md",
            r"**filepath:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**host:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**port:** `typing.Optional[int]` 
    
",
            r"**request:** `FileRequest` 
    
",
        ),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(ALIASPARAMS, &edits, &["request-alias-reference-parameters"]);
    // Near miss: the query parameter's type.
    assert_unrelated_difference_reported(
        ALIASPARAMS,
        &edits,
        edit(
            "reference.md",
            "**dependencies:** `typing.Optional[str]`",
            "**dependencies:** `typing.Optional[int]`",
        ),
    );
}

/// `null-only-required-field-none`: `checkpoint` is `type: null` and nothing else.
const NULLONLY: &str = r#"openapi: 3.1.0
info: {title: Hive, version: "1"}
paths:
  /bindings:
    post:
      operationId: bind
      tags: [bindings]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [resolution]
              properties: {resolution: {$ref: '#/components/schemas/Resolution'}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    Resolution:
      type: object
      required: [name, checkpoint]
      properties: {name: {type: string}, checkpoint: {type: 'null'}}
"#;

#[test]
fn a_null_only_required_property_is_passed_none() {
    let client = "src/fern/bindings/client.py";
    let edits: Vec<Edit> = [twice(client, 16, "checkpoint=None,", "")]
        .into_iter()
        .flatten()
        .collect();
    assert_departures(NULLONLY, &edits, &["docstring-required-nullable-none"]);
    // Near miss: another argument.
    assert_unrelated_difference_reported(
        NULLONLY,
        &edits,
        edit(
            client,
            r#"
                name="name",
"#,
            r#"
                name="other",
"#,
        ),
    );
}

/// `none-variant-snippet-name`: the union's `none` tag names a class ending in the
/// keyword `None`, which the certified pair's Markdown alone escapes once more.
const NONEVARIANT: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /datastores:
    post:
      operationId: create_datastore
      tags: [datastores]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [authentication]
              properties: {authentication: {$ref: '#/components/schemas/Authentication'}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
components:
  schemas:
    NoAuth: {type: object, properties: {kind: {type: string}}}
    Basic: {type: object, required: [user], properties: {kind: {type: string}, user: {type: string}}}
    Authentication:
      oneOf: [{$ref: '#/components/schemas/NoAuth'}, {$ref: '#/components/schemas/Basic'}]
      discriminator:
        propertyName: kind
        mapping: {none: '#/components/schemas/NoAuth', basic: '#/components/schemas/Basic'}
"#;

#[test]
fn a_none_tagged_variant_is_named_as_the_package_defines_it() {
    let edits: Vec<Edit> = [vec![
        edit("README.md", "Authentication_None", "Authentication_None_"),
        edit(
            "reference.md",
            "Authentication_None",
            "Authentication_None_",
        ),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(NONEVARIANT, &edits, &["none-variant-snippet-name"]);
    // Near miss: a class the document does not tag `none`.
    assert_unrelated_difference_reported(
        NONEVARIANT,
        &edits,
        edit(
            "reference.md",
            "FernApi, Authentication_None_",
            "FernApi, Authentication_Basic_",
        ),
    );
}

/// `added-argument-datetime-import`: only the added `before_date` uses `datetime`.
const ADDDATE: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /analytics:
    post:
      operationId: delete_analytics
      tags: [maintenance]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              minProperties: 1
              properties: {before_date: {type: string, format: date}, note: {type: string}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn an_added_dates_import_is_explained() {
    let client = "src/fern/maintenance/client.py";
    let theirs = "client.maintenance.delete_analytics()";
    let ours = r#"client.maintenance.delete_analytics(
    before_date=datetime.date.fromisoformat("2023-01-15"),
)"#;
    let edits: Vec<Edit> = [
        called(
            client,
            8,
            r#"client.maintenance.delete_analytics(
    before_date=datetime.date.fromisoformat(
        "2023-01-15",
    ),
)"#,
            theirs,
        ),
        called("README.md", 0, ours, theirs),
        vec![lines("reference.md", 0, ours, theirs)],
        vec![
            edit(
                client,
                r"        import datetime

        from fern import FernApi
",
                "        from fern import FernApi\n",
            ),
            edit(
                client,
                r"        import asyncio
        import datetime
",
                "        import asyncio\n",
            ),
            edit("README.md", "import datetime\n", ""),
            edit("reference.md", "import datetime\n", ""),
        ],
    ]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(ADDDATE, &edits, &["unsatisfied-body-example-arguments"]);
    // Near miss: an import the added argument does not use.
    assert_unrelated_difference_reported(
        ADDDATE,
        &edits,
        edit(
            client,
            "        import asyncio\n",
            r"        import asyncio
        import uuid
",
        ),
    );
}

/// `constant-header-docs-multi-paragraph`: the documented header's description has
/// two paragraphs.
const HEADER: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /labels:
    post:
      operationId: print_labels
      tags: [labels]
      parameters:
        - name: X-Label-Mode
          in: header
          required: false
          schema: {type: string, default: pdf}
          description: |-
            The label format.

            Ask for another format first.
        - {name: colony, in: query, required: true, schema: {type: string}}
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
  /colonies:
    get:
      operationId: list_colonies
      tags: [labels]
      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}
"#;

#[test]
fn a_constant_headers_description_is_explained_over_several_paragraphs() {
    let edits: Vec<Edit> = [vec![edit(
        "reference.md",
        r"</dd>
</dl>

<dl>
<dd>

**request_options:**",
        r"</dd>
</dl>

<dl>
<dd>

**x_label_mode:** `typing.Literal` 

The label format.

Ask for another format first.
    
</dd>
</dl>

<dl>
<dd>

**request_options:**",
    )]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(HEADER, &edits, &["constant-header-docs-arguments"]);
    // Near miss: a header the method does not send.
    assert_unrelated_difference_reported(
        HEADER,
        &edits,
        edit(
            "reference.md",
            "**x_label_mode:** `typing.Literal`",
            "**colour:** `typing.Literal`",
        ),
    );
}

/// `aliased-collapsed-anyof-description`: the property's Python name differs from
/// its wire name, so its field is an `Annotated[...]`.
const ALIASDESC: &str = r#"openapi: 3.1.0
info: {title: Hive, version: "1"}
paths:
  /topics:
    get:
      operationId: get_topic
      tags: [topics]
      responses: {'200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/Topic'}}}}}
components:
  schemas:
    Topic:
      type: object
      required: [contentType, title]
      properties:
        contentType:
          description: The media the topic shows, 0 for text and 1 for a poll.
          anyOf: [{type: number, const: 0}, {type: number, const: 1}]
        title: {type: string}
"#;

#[test]
fn an_aliased_collapsed_property_keeps_its_description() {
    let module = "src/fern/types/topic.py";
    let ours = r#"        float,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="The media the topic shows, 0 for text and 1 for a poll."),
    ]
    """
    The media the topic shows, 0 for text and 1 for a poll.
    """

"#;
    let theirs = r#"        float, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
"#;
    let edits: Vec<Edit> = [vec![edit(module, ours, theirs)]]
        .into_iter()
        .flatten()
        .collect();
    assert_departures(ALIASDESC, &edits, &["collapsed-anyof-property-description"]);
    // Near miss: another type for the field.
    assert_unrelated_difference_reported(
        ALIASDESC,
        &edits,
        edit(
            module,
            "        float, FieldMetadata",
            "        int, FieldMetadata",
        ),
    );
}

/// `self-aliased-variant-forward-refs-one-line`: `Part` is nothing but the union
/// itself, and the closing call fits one line.
const SELFALIAS: &str = r#"openapi: 3.0.3
info: {title: Hive, version: "1"}
paths:
  /children:
    get:
      operationId: get_child
      tags: [children]
      responses: {'200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/ChildRef'}}}}}
components:
  schemas:
    ChildRef:
      oneOf:
        - $ref: '#/components/schemas/Part'
        - $ref: '#/components/schemas/Bin'
      discriminator:
        propertyName: kind
        mapping: {part: '#/components/schemas/Part', bin: '#/components/schemas/Bin'}
    Part: {allOf: [{$ref: '#/components/schemas/ChildRef'}]}
    Bin: {type: object, required: [size], properties: {kind: {type: string}, size: {type: integer}}}
"#;

#[test]
fn a_self_aliased_variants_forward_references_are_explained_on_one_line() {
    let module = "src/fern/types/child_ref.py";
    let ours = r#"class ChildRef_Part(UniversalBaseModel):
    kind: typing.Literal["part"] = "part"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
"#;
    let theirs = r#"class ChildRef_Part(UniversalBaseModel):
    value: "Part"
    kind: typing.Literal["part"] = "part"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)  # type: ignore # Pydantic v2
    else:

        class Config:
            frozen = True
            smart_union = True
"#;
    let ours_2 = "ChildRef = typing_extensions.Annotated[typing.Union[ChildRef_Part, ChildRef_Bin], pydantic.Field(discriminator=\"kind\")]\n";
    let theirs_2 = r#"ChildRef = typing_extensions.Annotated[typing.Union[ChildRef_Part, ChildRef_Bin], pydantic.Field(discriminator="kind")]
from .part import Part  # noqa: E402, I001

update_forward_refs(ChildRef_Part, ChildRef=ChildRef, Part=Part)
"#;
    let edits: Vec<Edit> = [vec![
        edit(module, ours, theirs),
        edit(module, ours_2, theirs_2),
    ]]
    .into_iter()
    .flatten()
    .collect();
    assert_departures(SELFALIAS, &edits, &["self-aliased-variant-value"]);
    // Near miss: a call that names another variant.
    assert_unrelated_difference_reported(
        SELFALIAS,
        &edits,
        edit(
            module,
            "update_forward_refs(ChildRef_Part, ChildRef=ChildRef, Part=Part)",
            "update_forward_refs(ChildRef_Bin, ChildRef=ChildRef, Part=Part)",
        ),
    );
}

sdk_env_full_schema!("comparison_rules.rs";
    a_repeated_credential_is_explained_beside_a_missing_none_argument,
    a_union_with_a_discriminator_still_constructs_the_member_its_example_fits,
    an_added_arguments_import_is_explained_over_several_lines,
    // The pair's runtime writes a list of one model as that model's fields.
    a_required_query_array_of_models_is_explained_with_its_import ["GET /snapshots": "is not of type 'array'"],
    // The pair's wrapper sends a mapped scalar as an object holding `value`.
    a_wrapped_scalar_member_is_explained_on_one_line_and_on_three ["POST /assets": "'sensor' is a required property"],
    a_download_passes_its_required_query_enum_in_docstrings,
    a_call_left_without_any_argument_is_explained,
    an_import_the_omitted_arguments_alone_use_is_explained,
    an_optional_bare_object_body_is_explained_where_its_type_wraps,
    a_file_answered_under_a_status_range_is_streamed,
    a_sole_required_nullable_argument_passes_its_declared_example,
    two_calls_ending_alike_each_keep_their_repaired_list,
    a_rejected_list_of_several_items_is_explained_where_it_wraps,
    a_declared_timestamp_is_explained_wherever_the_document_gives_it,
    an_unquoted_date_parameter_keeps_its_declared_date,
    a_property_one_arm_demands_is_passed_to_its_own_model,
    a_union_members_all_of_requirement_is_passed_to_that_member,
    a_minimal_call_leaves_out_an_example_an_all_of_member_annotates,
    a_minimal_call_leaves_out_a_list_of_an_aliased_component,
    a_read_only_field_is_excused_only_inside_the_model_that_declares_it,
    equal_looking_closed_empty_bodies_are_each_explained,
    an_unused_json_import_is_explained_beside_a_mention_of_json,
    a_list_of_binary_parts_is_passed_bytes,
    a_text_answers_optional_queries_pass_their_components_examples,
    a_reference_lists_the_fields_around_a_query_parameter,
    a_null_only_required_property_is_passed_none,
    a_none_tagged_variant_is_named_as_the_package_defines_it,
    an_added_dates_import_is_explained,
    a_constant_headers_description_is_explained_over_several_paragraphs,
    an_aliased_collapsed_property_keeps_its_description,
    a_self_aliased_variants_forward_references_are_explained_on_one_line,
    ;
    "the SDK it generates documents no call that sends a request":
    a_file_answered_under_a_plain_status_is_no_range_departure,
);
