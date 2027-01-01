//! Departure rules driven over crozier's own output for a small document: each
//! test generates the document's tree, writes the construct Fern writes in place
//! of crozier's, and compares the two files with every rule in force. The
//! journeys of `crates/crozier-e2e/tests/e2e/comparison_rules.rs` do the same
//! through the compiled binary.

use std::collections::{BTreeMap, BTreeSet};

use super::Context;

/// A document and the tree crozier generates from it.
struct Generated {
    /// Holds the document, which each comparison reads again.
    directory: tempfile::TempDir,
    files: BTreeMap<String, String>,
}

/// Fern's `(crozier block, Fern block)` edits, each made wherever the block
/// stands, at any indentation.
type Edits<'e> = &'e [(&'e str, &'e str)];

fn generated(paths_and_components: &str) -> Generated {
    let directory = tempfile::tempdir().expect("a directory");
    let spec = directory.path().join("openapi.yml");
    let document =
        format!("openapi: 3.1.0\ninfo: {{title: Hive, version: \"1\"}}\n{paths_and_components}");
    std::fs::write(&spec, document).expect("the document is written");
    let output = directory.path().join("sdk");
    crate::generate(crate::GenerateArgs {
        spec: spec.clone(),
        output: output.clone(),
        package_name: Some("fern".into()),
        project_name: Some("hive".into()),
        client_class_name: None,
        audiences: Vec::new(),
        audience_strict: false,
        fern_strict: false,
        extra_fields: crate::settings::ExtraFields::Allow,
        enum_type: crate::settings::EnumType::PythonEnums,
        default_max_retries: crate::settings::DEFAULT_MAX_RETRIES,
        layout: crate::settings::Layout::Packaged,
    })
    .expect("the document generates");
    let files = crate::parity::walk_files(&output)
        .expect("the tree is read")
        .into_iter()
        .filter_map(|rel| {
            Some((
                rel.clone(),
                std::fs::read_to_string(output.join(&rel)).ok()?,
            ))
        })
        .collect();
    Generated { directory, files }
}

/// `text` with `block` written as `other` wherever it stands on lines of its
/// own, each keeping the indentation it has there.
fn rewritten(text: &str, block: &str, other: &str) -> String {
    let indented = |block: &str, indent: usize| -> String {
        block
            .lines()
            .map(|line| match line {
                "" => "\n".to_string(),
                line => format!("{:indent$}{line}\n", ""),
            })
            .collect()
    };
    let mut out = format!("\n{text}");
    for indent in (0..=24).step_by(4) {
        let from = format!("\n{}", indented(block, indent));
        let to = format!("\n{}", indented(other, indent));
        out = out.replace(&from, &to);
    }
    assert_ne!(&out[1..], text, "no line block {block:?} in {text}");
    out.split_off(1)
}

impl Generated {
    /// `rel` as Fern writes it: crozier's with `edits` made.
    fn fern(&self, rel: &str, edits: Edits<'_>) -> String {
        edits
            .iter()
            .fold(self.files[rel].clone(), |text, (ours, theirs)| {
                rewritten(&text, ours, theirs)
            })
    }

    /// The departures explaining all of crozier's `rel` beside `fern`; `None`
    /// where a difference is left.
    fn explained(&self, rel: &str, fern: &str) -> Option<BTreeSet<&'static str>> {
        let files = |replaced: Option<&str>| -> Vec<(String, String)> {
            self.files
                .iter()
                .map(|(name, text)| {
                    let text = replaced.filter(|_| name == rel).unwrap_or(text);
                    (name.clone(), text.to_string())
                })
                .collect()
        };
        let (theirs, ours) = (files(Some(fern)), files(None));
        fn pairs(files: &[(String, String)]) -> impl Iterator<Item = (&str, &str)> {
            files
                .iter()
                .map(|(rel, text)| (rel.as_str(), text.as_str()))
        }
        let source = crate::openapi::load(&self.directory.path().join("openapi.yml"))
            .expect("the document loads");
        let context =
            Context::from_sources(pairs(&theirs), pairs(&ours)).with_source_document(source);
        let compared = crate::parity::compare_file(&context, rel, &self.files[rel], fern)
            .expect("the files compare");
        compared.matches().then(|| {
            compared
                .departures
                .iter()
                .map(|applied| applied.id)
                .collect()
        })
    }

    /// Asserts `edits` to `rel` are explained by `id` alone, and that the same
    /// text with `near` replaced by `miss` is not explained.
    fn assert_explained(&self, rel: &str, id: &str, edits: Edits<'_>, (near, miss): (&str, &str)) {
        let fern = self.fern(rel, edits);
        assert_eq!(self.explained(rel, &fern), Some([id].into()), "{rel}");
        assert!(fern.contains(near), "{rel} holds no {near:?}");
        let missed = fern.replacen(near, miss, 1);
        assert_eq!(self.explained(rel, &missed), None, "{rel}: {miss}");
    }
}

/// A `paths` entry for `POST /{tag}` taking a JSON body of `schema`.
fn posting(tag: &str, operation: &str, schema: &str) -> String {
    format!(
        "paths:\n  /{tag}:\n    post:\n      operationId: {operation}\n      tags: [{tag}]\n      requestBody: {{required: true, content: {{application/json: {{schema: {schema}}}}}}}\n      responses: {{'200': {{description: ok, content: {{application/json: {{schema: {{type: string}}}}}}}}}}\n"
    )
}

/// Fern's discarding method is the one both sides write for an answer without
/// content, so the reference tree is crozier's own for that document.
#[test]
fn range_success_binary_response_holds_only_under_a_range() {
    let answering = |status: &str, content: &str| {
        generated(&format!(
            "paths:\n  /files/{{id}}:\n    get:\n      operationId: get_file\n      tags: [files]\n      parameters: [{{name: id, in: path, required: true, schema: {{type: string}}}}]\n      responses:\n        {status}: {{description: ''{content}}}\n        '404': {{description: none, content: {{application/json: {{schema: {{type: string}}}}}}}}\n"
        ))
    };
    let binary = ", content: {application/octet-stream: {schema: {type: string, format: binary}}}";
    let (ranged, discarding) = (answering("2XX", binary), answering("'204'", ""));
    for rel in ["src/fern/files/client.py", "src/fern/files/raw_client.py"] {
        let fern = &discarding.files[rel];
        assert_eq!(
            ranged.explained(rel, fern),
            Some(["range-success-binary-response"].into()),
            "{rel}"
        );
        // Another method beneath the discarded body is a difference of its own.
        let missed = fern.replace("get_file(", "get_other_file(");
        assert_eq!(ranged.explained(rel, &missed), None, "{rel}");
        // Declared under `200`, the pair streams the file too.
        assert_eq!(
            answering("'200'", binary).explained(rel, fern),
            None,
            "{rel}"
        );
    }
    let raw = "src/fern/files/raw_client.py";
    let sent = discarding.files[raw].replace("method=\"GET\"", "method=\"PUT\"");
    assert_eq!(ranged.explained(raw, &sent), None);
}

#[test]
fn a_none_variant_is_renamed_only_where_the_document_declares_it() {
    let tree = generated(&format!(
        "{}components:\n  schemas:\n    NoAuth: {{type: object, properties: {{kind: {{type: string}}}}}}\n    Basic: {{type: object, required: [user], properties: {{kind: {{type: string}}, user: {{type: string}}}}}}\n    Authentication:\n      oneOf: [{{$ref: '#/components/schemas/NoAuth'}}, {{$ref: '#/components/schemas/Basic'}}]\n      discriminator: {{propertyName: kind, mapping: {{none: '#/components/schemas/NoAuth', basic: '#/components/schemas/Basic'}}}}\n",
        posting(
            "stores",
            "create_store",
            "{type: object, required: [authentication], properties: {authentication: {$ref: '#/components/schemas/Authentication'}}}"
        )
    ));
    for rel in ["README.md", "reference.md"] {
        let fern = tree.files[rel].replace("Authentication_None", "Authentication_None_");
        assert_eq!(
            tree.explained(rel, &fern),
            Some(["none-variant-snippet-name"].into())
        );
        let other = tree.files[rel].replace("Authentication_None", "Other_None_");
        assert_eq!(tree.explained(rel, &other), None);
    }
    // The package's own modules name the class once: an escape there is no
    // departure.
    let client = "src/fern/stores/client.py";
    let fern = tree.files[client].replace("Authentication_None", "Authentication_None_");
    assert_eq!(tree.explained(client, &fern), None);
}

/// Whole bodies, a body's own field, a union variant's field and one its union
/// declares, each beside a value Fern must keep.
#[test]
fn a_closed_empty_object_is_found_through_whatever_takes_it() {
    let closed = "{type: object, additionalProperties: false}";
    let whole = generated(&posting("probes", "probe", closed));
    let field = generated(&posting(
        "probes",
        "probe",
        &format!("{{type: object, required: [options], properties: {{options: {closed}}}}}"),
    ));
    // A union variant's own field, then one its union declares beside `oneOf`.
    let union = |own: &str, shared: &str| {
        generated(&format!(
            "{}components:\n  schemas:\n    Deep: {{type: object, required: [size{own}], properties: {{kind: {{type: string}}, size: {{type: integer}}, options: {closed}}}}}\n    Shallow: {{type: object, required: [a, b, c], properties: {{kind: {{type: string}}, a: {{type: string}}, b: {{type: string}}, c: {{type: string}}}}}}\n    Probe:\n      oneOf: [{{$ref: '#/components/schemas/Deep'}}, {{$ref: '#/components/schemas/Shallow'}}]\n{shared}      discriminator: {{propertyName: kind, mapping: {{deep: '#/components/schemas/Deep', shallow: '#/components/schemas/Shallow'}}}}\n",
            posting("probes", "probe", "{$ref: '#/components/schemas/Probe'}")
        ))
    };
    let variant = union(", options", "");
    let shared = union(
        "",
        &format!("      required: [limits]\n      properties: {{limits: {closed}}}\n"),
    );
    for (tree, keyword) in [
        (whole, "request"),
        (field, "options"),
        (variant, "options"),
        (shared, "limits"),
    ] {
        let (ours, one_line, over_three) = (
            format!("{keyword}={{}},"),
            format!("{keyword}={{\"key\": \"value\"}},"),
            format!("{keyword}={{\n    \"key\": \"value\"\n}},"),
        );
        let near = ("\"value\"", "\"other\"");
        let id = "closed-empty-object-example";
        tree.assert_explained("reference.md", id, &[(&ours, &over_three)], near);
        tree.assert_explained("src/fern/probes/client.py", id, &[(&ours, &one_line)], near);
    }
    // An open object whose worked value is the same placeholder, dropped.
    let open = generated(&posting("probes", "probe", "{type: object}"));
    let over_three = "request={\n    \"key\": \"value\"\n},";
    let fern = open.fern("reference.md", &[(over_three, "request={},")]);
    assert_eq!(open.explained("reference.md", &fern), None);
}

#[test]
fn a_repeated_credential_is_read_call_by_call_beside_another_departure() {
    let tree = generated(&format!(
        "security: [{{SessionToken: []}}, {{ApiKey: []}}]\n{}components:\n  securitySchemes:\n    SessionToken: {{type: apiKey, in: header, name: X-API-KEY}}\n    ApiKey: {{type: apiKey, in: header, name: API-KEY}}\n",
        posting(
            "push",
            "subscribe",
            "{type: object, required: [token, deviceName], properties: {token: {type: string}, deviceName: {type: [string, 'null']}}}"
        )
    ));
    let client = "src/fern/push/client.py";
    let key = "api_key=\"YOUR_API_KEY\",";
    let twice = tree.files[client].replace(key, &format!("{key}\n            {key}"));
    let fern = rewritten(&twice, "device_name=None,", "");
    let fern = fern.replace("token=\"token\",\n\n", "token=\"token\",\n");
    assert_eq!(
        tree.explained(client, &fern),
        Some(
            [
                "docstring-required-nullable-none",
                "repeated-credential-example-keyword"
            ]
            .into()
        )
    );
    // Another keyword, though repeated, whose value differs from crozier's.
    let missed = fern.replacen(key, "api_key=\"OTHER\",", 1);
    assert_eq!(tree.explained(client, &missed), None);
    // A constructor more than crozier writes.
    let missed = format!("{fern}client = FernApi(\n    {key}\n)\n");
    assert_eq!(tree.explained(client, &missed), None);
}

#[test]
fn an_aliased_collapsed_field_is_described_only_as_the_document_does() {
    let text = "The media shown, 0 for text and 1 for a poll.";
    let tree = generated(&format!(
        "{}components:\n  schemas:\n    Topic:\n      type: object\n      required: [contentType, title]\n      properties:\n        contentType: {{description: '{text}', anyOf: [{{type: number, const: 0}}, {{type: number, const: 1}}]}}\n        title: {{type: string}}\n",
        posting("topics", "add_topic", "{$ref: '#/components/schemas/Topic'}")
            .replace("{schema: {type: string}}", "{schema: {$ref: '#/components/schemas/Topic'}}")
    ));
    let ours = format!("    float,\n    FieldMetadata(alias=\"contentType\"),\n    pydantic.Field(alias=\"contentType\", description=\"{text}\"),\n]\n\"\"\"\n{text}\n\"\"\"\n");
    let theirs =
        "    float, FieldMetadata(alias=\"contentType\"), pydantic.Field(alias=\"contentType\")\n]";
    tree.assert_explained(
        "src/fern/types/topic.py",
        "collapsed-anyof-property-description",
        &[(&ours, theirs)],
        ("float, FieldMetadata", "int, FieldMetadata"),
    );
}

#[test]
fn an_added_dates_import_needs_an_argument_that_uses_it() {
    let tree = generated(&posting(
        "analytics",
        "delete_analytics",
        "{type: object, minProperties: 1, properties: {before_date: {type: string, format: date}, note: {type: string}}}",
    ));
    let call = "client.analytics.delete_analytics(\n    before_date=datetime.date.fromisoformat(\n        \"2023-01-15\",\n    ),\n)";
    let bare = "client.analytics.delete_analytics()";
    let client = "src/fern/analytics/client.py";
    let fern = tree.fern(
        client,
        &[
            (call, bare),
            (&format!("await {call}"), &format!("await {bare}")),
        ],
    );
    let fern = fern
        .replace("        import datetime\n\n        from", "        from")
        .replace(
            "import asyncio\n        import datetime\n",
            "import asyncio\n",
        );
    let id = "unsatisfied-body-example-arguments";
    assert_eq!(tree.explained(client, &fern), Some([id].into()));
    let missed = fern.replacen(
        "import asyncio\n",
        "import asyncio\n        import uuid\n",
        1,
    );
    assert_eq!(tree.explained(client, &missed), None);
}

#[test]
fn a_list_of_binary_parts_is_bytes_only_for_that_parameter() {
    let tree = generated(
        "paths:\n  /loaders:\n    post:\n      operationId: upload_files\n      tags: [loaders]\n      requestBody: {required: true, content: {multipart/form-data: {schema: {type: object, required: [files], properties: {files: {type: array, items: {$ref: '#/components/schemas/FormFile'}}}}}}}\n      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}\ncomponents: {schemas: {FormFile: {type: string, format: binary}}}\n",
    );
    let id = "binary-form-part-example";
    tree.assert_explained(
        "src/fern/loaders/client.py",
        id,
        &[("files=[b\"files\"],", "files=[\"files\"],")],
        ("files=[\"files\"]", "files=[\"other\"]"),
    );
    tree.assert_explained(
        "reference.md",
        id,
        &[("files=[\n    b\"files\"\n],", "files=[\n    \"files\"\n],")],
        ("    \"files\"\n", "    \"other\"\n"),
    );
}

#[test]
fn a_wrapped_scalar_members_payload_is_restored_on_one_line_and_on_three() {
    let long = "consumption_capacity_limit_of_site";
    let tree = generated(&format!(
        "{}components:\n  schemas:\n    Quantity: {{type: string}}\n    Sensor: {{type: object, required: [sensor], properties: {{sensor: {{type: integer}}}}}}\n    VariableQuantity:\n      oneOf: [{{$ref: '#/components/schemas/Quantity'}}, {{$ref: '#/components/schemas/Sensor'}}]\n      discriminator: {{propertyName: kind, mapping: {{quantity_string: '#/components/schemas/Quantity', sensor: '#/components/schemas/Sensor'}}}}\n",
        posting(
            "assets",
            "create_asset",
            &format!("{{type: object, required: [soc, {long}], properties: {{soc: {{$ref: '#/components/schemas/VariableQuantity'}}, {long}: {{$ref: '#/components/schemas/VariableQuantity'}}}}}}")
        )
    ));
    let empty =
        |name: &str| format!("{name}=VariableQuantity_QuantityString(\n    quantity_string=,\n),");
    let mut fern = tree.files["reference.md"].clone();
    for name in ["soc", long] {
        let start = fern
            .find(&format!("    {name}=VariableQuantity_QuantityString("))
            .expect("the worked argument");
        let end = start + fern[start..].find("),\n").expect("its close") + 2;
        fern.replace_range(
            start..end,
            &empty(name).replace('\n', "\n    ").replacen("", "    ", 1),
        );
    }
    assert_eq!(
        tree.explained("reference.md", &fern),
        Some(["wrapped-union-member-docs-example"].into())
    );
    let missed = fern.replacen("quantity_string=,", "other_string=,", 1);
    assert_eq!(tree.explained("reference.md", &missed), None);
}

/// The three forms the certified pair leaves a download's required arguments
/// out in: a bare call, a call keeping its path parameter, and an import line
/// that also names the omitted value's class.
#[test]
fn a_downloads_call_is_completed_in_its_docstring_and_its_shared_import() {
    let download = "'200': {description: ok, content: {application/octet-stream: {schema: {type: string, format: binary}}}}, '404': {description: none, content: {application/json: {schema: {type: string}}}}";
    let tree = generated(&format!(
        "paths:\n  /chat/{{room}}:\n    post:\n      operationId: ask\n      tags: [chat]\n      parameters: [{{name: room, in: path, required: true, schema: {{type: string}}}}]\n      requestBody: {{required: true, content: {{application/json: {{schema: {{$ref: '#/components/schemas/Question'}}}}}}}}\n      responses: {{{download}}}\n  /export:\n    get:\n      operationId: export\n      tags: [chat]\n      parameters: [{{name: app, in: query, required: true, schema: {{type: string}}}}]\n      responses: {{{download}}}\ncomponents:\n  schemas:\n    Question: {{type: object, example: {{connectorId: c, messages: [{{role: user}}]}}, required: [connectorId, messages], properties: {{connectorId: {{type: string}}, messages: {{type: array, items: {{$ref: '#/components/schemas/ChatMessage'}}}}}}}}\n    ChatMessage: {{type: object, required: [role], properties: {{role: {{type: string}}}}}}\n"
    ));
    let client = "src/fern/chat/client.py";
    let ours = &tree.files[client];
    // The docstring calls, as crozier writes them, cut to what Fern keeps.
    let mut fern = ours.clone();
    for (opener, kept) in [
        ("client.chat.export(", ""),
        ("client.chat.ask(", "room=\"room\","),
    ] {
        let mut from = 0;
        while let Some(at) = fern[from..].find(opener).map(|at| from + at) {
            let line = fern[..at].rfind('\n').expect("a line") + 1;
            let indent = fern[line..].len() - fern[line..].trim_start().len();
            let close = format!("\n{:indent$})\n", "");
            let end = at + fern[at..].find(&close).expect("its close") + close.len() - 1;
            let call = if kept.is_empty() {
                format!("{opener})")
            } else {
                format!("{opener}\n{:indent$}    {kept}\n{:indent$})", "", "")
            };
            fern.replace_range(at..end, &call);
            from = at + call.len();
        }
    }
    let fern = fern
        .replace("import ChatMessage, FernApi", "import FernApi")
        .replace("import AsyncFernApi, ChatMessage", "import AsyncFernApi");
    assert_ne!(&fern, ours);
    let id = "markdown-omitted-required-argument";
    assert_eq!(tree.explained(client, &fern), Some([id].into()));
    // An import no omitted argument uses, and an argument Fern values its way.
    for (from, to) in [
        ("import FernApi\n", "import FernApi, Other\n"),
        ("room=\"room\"", "room=\"hall\""),
    ] {
        assert_eq!(tree.explained(client, &fern.replacen(from, to, 1)), None);
    }
}

#[test]
fn a_union_members_own_all_of_requirement_is_passed_to_it_alone() {
    let tree = generated(&format!(
        "{}components:\n  schemas:\n    Base: {{type: object, required: [comment], properties: {{comment: {{type: string}}}}}}\n    Regular: {{allOf: [{{$ref: '#/components/schemas/Base'}}, {{required: [shift_id]}}, {{type: object, properties: {{shift_id: {{type: string}}, note: {{type: string}}}}}}]}}\n    Transfer: {{allOf: [{{$ref: '#/components/schemas/Base'}}, {{required: [user_id]}}, {{type: object, properties: {{user_id: {{type: string}}}}}}]}}\n",
        posting(
            "exchanges",
            "create_exchange",
            "{oneOf: [{$ref: '#/components/schemas/Regular'}, {$ref: '#/components/schemas/Transfer'}]}"
        )
    ));
    for rel in ["reference.md", "src/fern/exchanges/client.py"] {
        let fern = tree.files[rel].clone();
        let fern: String = fern
            .split_inclusive('\n')
            .filter(|line| line.trim() != "shift_id=\"shift_id\",")
            .collect();
        assert_eq!(
            tree.explained(rel, &fern),
            Some(["allof-required-body-argument"].into()),
            "{rel}"
        );
        let missed = fern.replacen("comment=\"comment\"", "comment=\"other\"", 1);
        assert_eq!(tree.explained(rel, &missed), None, "{rel}");
    }
}

#[test]
fn an_optional_parameters_annotated_example_is_left_out_of_the_minimal_call() {
    let tree = generated(
        "paths:\n  /shifts:\n    get:\n      operationId: get_shifts\n      tags: [shifts]\n      parameters:\n        - {name: 'group_ids[]', in: query, schema: {type: array, items: {$ref: '#/components/schemas/GroupId'}}}\n        - {name: user_id, in: query, schema: {$ref: '#/components/schemas/UserId'}}\n        - {name: week, in: query, required: true, schema: {type: string}}\n      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}\ncomponents:\n  schemas:\n    StringId: {type: string}\n    GroupId: {allOf: [{$ref: '#/components/schemas/StringId'}, {example: group1}]}\n    UserId: {allOf: [{$ref: '#/components/schemas/StringId'}, {example: user1}]}\n",
    );
    let id = "minimal-worked-call-optional-parameter";
    let near = ("user_id=\"user1\"", "user_id=\"user2\"");
    tree.assert_explained(
        "src/fern/shifts/client.py",
        id,
        &[(
            "week=\"week\",",
            "group_ids=[\"group1\"],\nuser_id=\"user1\",\nweek=\"week\",",
        )],
        near,
    );
}

#[test]
fn a_bare_object_bodys_wrapped_signature_keeps_every_other_parameter() {
    let tree = generated(
        &posting("auth", "login", "{type: object}").replace("{required: true", "{required: false"),
    );
    let client = "src/fern/auth/client.py";
    let ours = "    self,\n    *,\n    request: typing.Optional[typing.Dict[str, typing.Any]] = None,\n    request_options: typing.Optional[RequestOptions] = None,\n) -> str:";
    let theirs = "    self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None\n) -> str:";
    tree.assert_explained(
        client,
        "unrequired-typeless-object-body-optional",
        &[
            (ours, theirs),
            (
                "request : typing.Optional[typing.Dict[str, typing.Any]]",
                "request : typing.Dict[str, typing.Any]",
            ),
        ],
        ("-> str:", "-> int:"),
    );
}

#[test]
fn a_declared_date_is_kept_for_parameters_and_properties() {
    let tree = generated(
        "paths:\n  /trigger:\n    post:\n      operationId: trigger\n      tags: [billing]\n      parameters:\n        - {name: start_date, in: query, required: true, schema: {type: string, format: date}, example: 2031-04-02}\n        - {name: seen_at, in: query, required: true, schema: {type: string, format: date-time}, example: 2031-04-02T08:15:00Z}\n      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}\n  /visits:\n    post:\n      operationId: create_visit\n      tags: [visits]\n      requestBody:\n        required: true\n        content:\n          application/json:\n            schema: {type: object, required: [seen_at], properties: {seen_at: {type: string, format: date-time, example: 2031-04-02T08:15:00Z}}}\n      responses: {'200': {description: ok, content: {application/json: {schema: {type: string}}}}}\n",
    );
    let near = (
        "\"2024-01-15 09:30:00+00:00\"",
        "\"2024-01-15 09:30:01+00:00\"",
    );
    let instant = (
        "\"2031-04-02 08:15:00+00:00\",",
        "\"2024-01-15 09:30:00+00:00\",",
    );
    // The value a parameter and a property both declare stays the parameter's.
    tree.assert_explained(
        "src/fern/billing/client.py",
        "unquoted-timestamp-parameter-example",
        &[("\"2031-04-02\",", "\"2023-01-15\","), instant],
        near,
    );
    let properties = generated(
        &posting(
            "visits",
            "create_visit",
            "{type: object, required: [day, seen_at], properties: {day: {type: string, format: date, example: 2031-04-02}, seen_at: {type: string, format: date-time, example: 2031-04-02T08:15:00Z}}}",
        ),
    );
    properties.assert_explained(
        "src/fern/visits/client.py",
        "declared-timestamp-property-example",
        &[("\"2031-04-02\",", "\"2023-01-15\","), instant],
        near,
    );
}

#[test]
fn a_text_answers_referenced_example_completes_an_empty_call() {
    let tree = generated(
        "paths:\n  /entries.csv:\n    get:\n      operationId: export_entries\n      tags: [exports]\n      parameters: [{name: tags, in: query, schema: {$ref: '#/components/schemas/Tags'}}]\n      responses: {'200': {description: ok, content: {text/csv: {schema: {type: string}}}}}\ncomponents: {schemas: {Tags: {type: string, example: 'organic,non-profit'}}}\n",
    );
    let call = "client.exports.export_entries(\n    tags=\"organic,non-profit\",\n)";
    let bare = "client.exports.export_entries()";
    tree.assert_explained(
        "src/fern/exports/client.py",
        "text-response-optional-query-examples",
        &[
            (call, bare),
            (&format!("await {call}"), &format!("await {bare}")),
        ],
        (bare, "client.exports.export_entries(1)"),
    );
}
