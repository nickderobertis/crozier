// llmlint: ignore-file[expensive_tests_stay_behind_their_own_edge] Each of these journeys generates one small SDK and reads it, on the crozier-e2e edge every other binary-driving journey shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
//! Journeys for the worked-example values a full request validator rejected in
//! the registered goldens: each drives the real binary over one small document
//! and reads the call a user would copy from `reference.md`, asserting the
//! value it passes satisfies its whole schema, beside a control where Fern's
//! own value is valid and so stays.

/// Generate `spec` as `super::generate_ok` does; under the journey's
/// full-schema twin, validate every worked call it documents.
fn generate_ok(spec: &str) -> (tempfile::TempDir, std::path::PathBuf) {
    let (dir, out) = super::generate_ok(spec);
    crate::full_schema::check(&dir.path().join("api.yml"), &out);
    (dir, out)
}

fn read(out: &std::path::Path, rel: &str) -> String {
    std::fs::read_to_string(out.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The argument lines of the first `client.<method>(` call in `text`,
/// trimmed, up to its closing parenthesis.
fn call(text: &str, method: &str) -> Vec<String> {
    let start = text
        .find(&format!(".{method}("))
        .unwrap_or_else(|| panic!("no call to {method} in {text}"));
    text[start..]
        .lines()
        .skip(1)
        .take_while(|line| line.trim() != ")")
        .map(|line| line.trim().to_string())
        .collect()
}

const HEADER: &str = "openapi: 3.0.3\ninfo: {title: Harbor, version: '1'}\n";

/// One operation `operationId` at `path` (`post`), whose parameters and
/// request body are the YAML fragments given, answering JSON.
fn operation(path: &str, operation_id: &str, parameters: &str, body: &str) -> String {
    format!(
        "  {path}:\n    post:\n      operationId: {operation_id}\n      tags: [berths]\n{parameters}{body}      responses:\n        '200':\n          description: ok\n          content:\n            application/json:\n              schema: {{type: object, properties: {{ok: {{type: boolean}}}}}}\n"
    )
}

fn raw_body(schema: &str) -> String {
    format!(
        "      requestBody:\n        required: true\n        content:\n          application/json:\n            schema: {schema}\n"
    )
}

/// RFC 4648 base64, as a validator reads `format: byte`.
fn is_base64(text: &str) -> bool {
    text.len().is_multiple_of(4)
        && text
            .trim_end_matches('=')
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || b == b'+' || b == b'/')
}

#[test]
fn a_url_byte_uuid_or_duration_value_is_one_its_format_accepts() {
    let paths = [
        operation(
            "/fetch",
            "fetchImage",
            "      parameters:\n        - {name: url, in: query, required: true, schema: {type: string, format: url}}\n        - {name: data, in: query, required: true, schema: {type: string, format: byte}}\n",
            "",
        ),
        operation("/blob", "writeBlob", "", &raw_body("{type: string, format: byte}")),
        operation("/purge", "purgeMessage", "", &raw_body("{type: string, format: uuid}")),
        operation("/eta", "setEta", "", &raw_body("{type: string, format: duration}")),
    ]
    .concat();
    let spec = format!("{HEADER}paths:\n{paths}");
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");

    // Fern passes the name `"url"` and the `"string"` placeholder, which no
    // URL, base64, UUID or ISO 8601 duration validator accepts.
    let fetch = call(&reference, "fetch_image");
    assert_eq!(
        fetch,
        ["url=\"https://example.com\",", "data=\"data\","],
        "{reference}"
    );
    assert!(
        is_base64("data"),
        "Fern's four-letter name is valid base64 and stays"
    );
    let blob = call(&reference, "write_blob");
    assert_eq!(blob, ["request=\"c3RyaW5n\","], "{reference}");
    assert!(is_base64("c3RyaW5n") && !is_base64("string"));
    assert_eq!(
        call(&reference, "purge_message"),
        ["request=\"d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32\","],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "set_eta"),
        ["request=\"P1D\","],
        "{reference}"
    );
    // The docstrings write the same values.
    let client = read(&out, "src/acme/berths/client.py");
    for value in [
        "url=\"https://example.com\"",
        "request=\"c3RyaW5n\"",
        "request=\"P1D\"",
    ] {
        assert!(client.contains(value), "{value} in {client}");
    }
}

#[test]
fn a_closed_empty_object_is_passed_empty_whole_optional_or_by_reference() {
    let paths = [
        operation(
            "/probe",
            "probeStore",
            "",
            "      requestBody:\n        content:\n          application/json:\n            schema: {type: object, additionalProperties: false}\n",
        ),
        operation(
            "/lobbies",
            "createLobby",
            "",
            &raw_body("{$ref: '#/components/schemas/LobbyRequest'}"),
        ),
        operation(
            "/open",
            "probeOpen",
            "",
            &raw_body("{type: object, additionalProperties: true}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    LobbyRequest:\n      type: object\n      required: [initialConfig]\n      properties:\n        initialConfig: {{$ref: '#/components/schemas/InitialConfig'}}\n    InitialConfig:\n      type: object\n      additionalProperties: false\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    // Only `{}` satisfies an object closed with no properties; Fern writes
    // its `{"key": "value"}` placeholder for each.
    assert_eq!(
        call(&reference, "probe_store"),
        ["request={},"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "create_lobby"),
        ["initial_config={},"],
        "{reference}"
    );
    // An open object admits Fern's placeholder, which stays.
    assert_eq!(
        call(&reference, "probe_open"),
        ["request={", "\"key\": \"value\"", "},"],
        "{reference}"
    );
}

#[test]
fn a_scalar_one_of_or_any_of_value_satisfies_its_alternatives() {
    let parameters = "      parameters:\n        - {name: source, in: query, required: true, schema: {oneOf: [{type: string, format: ipv4}, {type: string, pattern: '^eli1-[0-9a-f]{32}$'}]}}\n        - {name: size, in: query, required: true, schema: {anyOf: [{type: string, pattern: '^[0-9]+[KMG]B$'}, {type: integer, minimum: 0}]}}\n        - {name: label, in: query, required: true, schema: {oneOf: [{type: string, minLength: 2}, {type: integer}]}}\n";
    let body = "      requestBody:\n        required: true\n        content:\n          application/json:\n            schema:\n              type: object\n              required: [kind, level]\n              properties:\n                kind: {$ref: '#/components/schemas/Kind'}\n                level: {$ref: '#/components/schemas/Level'}\n";
    let paths = operation("/record", "startRecording", parameters, body);
    let spec = format!(
        "{}paths:\n{paths}components:\n  schemas:\n    Kind:\n      type: string\n      oneOf:\n        - {{title: OIDC, const: OIDC}}\n        - {{title: STEAM, const: STEAM}}\n    Level:\n      type: integer\n      format: int32\n      oneOf:\n        - {{title: GUILD_ONLY, const: 2}}\n",
        HEADER.replace("3.0.3", "3.1.0")
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    // Fern's `"source"`, `"size"`, `"kind"` and `1` satisfy no alternative.
    // crozier's satisfy exactly one: an IPv4 address, a string matching the
    // byte-size pattern, the first `const` of each.
    assert_eq!(
        call(&reference, "start_recording"),
        [
            "source=\"192.0.2.1\",",
            "size=\"0GB\",",
            "label=\"label\",",
            "kind=\"OIDC\",",
            "level=2,",
        ],
        "{reference}"
    );
}

#[test]
fn a_body_schema_demanding_more_than_its_required_fields_gets_them_passed() {
    let form = "      requestBody:\n        required: true\n        content:\n          application/x-www-form-urlencoded:\n            schema:\n              type: object\n              properties:\n                note: {type: string}\n                remind_at: {type: integer}\n";
    let paths = [
        operation(
            "/me",
            "updateMe",
            "",
            &raw_body("{type: object, minProperties: 1, properties: {name: {type: string}, bio: {type: string}}}"),
        ),
        operation(
            "/runs/cancel",
            "cancelRuns",
            "",
            &raw_body("{$ref: '#/components/schemas/RunsCancel'}"),
        ),
        operation("/reminders", "createReminder", "", form),
        operation(
            "/tags",
            "tagBerth",
            "",
            &raw_body("{type: object, minProperties: 1, required: [tag], properties: {tag: {type: string}, colour: {type: string}}}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    RunsCancel:\n      type: object\n      properties:\n        status: {{type: string, enum: [pending, all]}}\n        thread_id: {{type: string}}\n        run_ids: {{type: array, items: {{type: string}}}}\n      oneOf:\n        - required: [status]\n        - required: [thread_id, run_ids]\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    // Fern writes each of the first three bare: `{}` has fewer than one
    // property and matches no alternative, and an empty form sends no body.
    assert_eq!(
        call(&reference, "update_me"),
        ["name=\"name\","],
        "{reference}"
    );
    // Of `RunsCancel`'s alternatives, the one naming no generated type is
    // taken, so the call reads the same under either enum setting.
    assert_eq!(
        call(&reference, "cancel_runs"),
        ["thread_id=\"thread_id\",", "run_ids=[", "\"run_ids\"", "],"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "create_reminder"),
        ["note=\"note\","],
        "{reference}"
    );
    // A required property already meets `minProperties: 1`: Fern's call stays.
    assert_eq!(
        call(&reference, "tag_berth"),
        ["tag=\"tag\","],
        "{reference}"
    );
    // The docstrings pass the same arguments, each one the method takes.
    let client = read(&out, "src/acme/berths/client.py");
    for (method, argument) in [
        ("update_me", "name"),
        ("cancel_runs", "thread_id"),
        ("create_reminder", "note"),
    ] {
        let at = client
            .find(&format!("client.berths.{method}(\n"))
            .unwrap_or_else(|| panic!("{method} in {client}"));
        let first = client[at..].lines().nth(1).unwrap_or_default().trim_start();
        assert!(
            first.starts_with(&format!("{argument}=")),
            "{method}: {client}"
        );
        let start = client
            .find(&format!("def {method}("))
            .unwrap_or_else(|| panic!("def {method} in {client}"));
        let signature = &client[start..start + client[start..].find("->").unwrap_or(0)];
        assert!(signature.contains(&format!("{argument}:")), "{signature}");
    }
}

#[test]
fn a_nested_array_declared_for_a_list_of_message_variants_gives_way_to_a_variant() {
    // Mistral's `messages`: a list of role-discriminated messages declaring
    // an array of arrays as its example. The pair drops it and builds the
    // first variant, which every message schema accepts; a nested list is no
    // message at all.
    let body = raw_body(
        "{type: object, required: [messages], properties: {messages: {type: array, items: {$ref: '#/components/schemas/Message'}, example: [[{role: user, content: hi}]]}}}",
    );
    let paths = operation("/chat", "chat", "", &body);
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Message:\n      oneOf:\n        - $ref: '#/components/schemas/AssistantMessage'\n        - $ref: '#/components/schemas/UserMessage'\n      discriminator:\n        propertyName: role\n        mapping:\n          assistant: '#/components/schemas/AssistantMessage'\n          user: '#/components/schemas/UserMessage'\n    AssistantMessage:\n      type: object\n      properties:\n        role: {{type: string, enum: [assistant]}}\n        content: {{type: string}}\n    UserMessage:\n      type: object\n      required: [content]\n      properties:\n        role: {{type: string, enum: [user]}}\n        content: {{type: string}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let client = read(&out, "src/acme/berths/client.py");
    let lines = call(&client, "chat");
    // `AssistantMessage` requires nothing, so `{}` with its discriminant is
    // a message the schema accepts.
    assert_eq!(lines, ["messages=[Message_Assistant()],"], "{client}");
    assert!(!client.contains("[["), "{client}");
    assert!(
        client.contains("from acme import AcmeApi, Message_Assistant\n"),
        "{client}"
    );
}

#[test]
fn a_required_object_query_parameter_passes_a_field() {
    // seldon-wrapper's `json` query parameter: a `Feedback` requiring
    // nothing. Fern passes `Feedback()`, which a query string sends as no
    // pair, so the required parameter is absent; crozier passes its first
    // scalar field. A model that requires a field already sends one.
    let paths = [
        operation(
            "/feedback",
            "sendFeedback",
            "      parameters:\n        - {name: json, in: query, required: true, schema: {$ref: '#/components/schemas/Feedback'}}\n",
            "",
        ),
        operation(
            "/marks",
            "placeMark",
            "      parameters:\n        - {name: mark, in: query, required: true, schema: {$ref: '#/components/schemas/Mark'}}\n",
            "",
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Feedback:\n      type: object\n      properties:\n        request: {{$ref: '#/components/schemas/Mark'}}\n        reward: {{type: number}}\n    Mark:\n      type: object\n      required: [label]\n      properties:\n        label: {{type: string}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "send_feedback"),
        ["json=Feedback(", "reward=1.1,", "),"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "place_mark"),
        ["mark=Mark(", "label=\"label\",", "),"],
        "{reference}"
    );
    // The docstring passes the same keyword the method takes.
    let client = read(&out, "src/acme/berths/client.py");
    assert!(
        client
            .contains("            json=Feedback(\n                reward=1.1,\n            ),\n"),
        "{client}"
    );
    assert!(client.contains("json: Feedback,"), "{client}");
}

#[test]
fn a_string_item_of_an_object_list_and_a_nullable_unknown_take_the_pair_s_values() {
    // yeti's `context` is a list of objects its body example fills with the
    // strings `"{}"`; the pair passes its object placeholder for each item.
    // PowerContext's commit requires `expected: {nullable: true}`: the pair
    // keeps the importer's example, passing `None` (valid: null is allowed)
    // and each nested string its name, where the IR fallback would leave the
    // required key out. The pair's docstring leaves it out all the same;
    // crozier's passes `None` there too (`docstring-required-nullable-none`).
    let paths = [
        operation(
            "/notes",
            "addNote",
            "",
            &raw_body("{type: object, required: [context], properties: {context: {type: array, items: {type: object}}}, example: {context: ['{}', '{}']}}"),
        ),
        operation(
            "/commits",
            "commitCheckpoint",
            "",
            &raw_body("{$ref: '#/components/schemas/Commit'}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Commit:\n      type: object\n      additionalProperties: false\n      required: [binding, expected]\n      properties:\n        binding: {{$ref: '#/components/schemas/Binding'}}\n        expected: {{nullable: true}}\n    Binding:\n      type: object\n      additionalProperties: false\n      required: [scope_id]\n      properties:\n        scope_id: {{type: string, minLength: 1, pattern: '.*\\S.*'}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    let note = call(&reference, "add_note");
    assert!(!reference.contains("\"{}\""), "{reference}");
    assert!(
        note.iter()
            .filter(|line| *line == "\"key\": \"value\"")
            .count()
            == 2,
        "{reference}"
    );
    assert_eq!(
        call(&reference, "commit_checkpoint"),
        [
            "binding=Binding(",
            "scope_id=\"scope_id\",",
            "),",
            "expected=None,"
        ],
        "{reference}"
    );
    let client = read(&out, "src/acme/berths/client.py");
    assert!(
        client.contains(
            "            binding=Binding(\n                scope_id=\"scope_id\",\n            ),\n            expected=None,\n"
        ),
        "{client}"
    );
}

#[test]
fn a_typeless_path_parameter_leaves_the_call_to_the_fallback_example() {
    let body = raw_body("{$ref: '#/components/schemas/Item'}");
    let paths = [
        operation(
            "/items/{item_id}",
            "patchItem",
            "      parameters:\n        - {name: item_id, in: path, required: true, schema: {}}\n",
            &body,
        ),
        operation(
            "/items/{item_id}/copy",
            "copyItem",
            "      parameters:\n        - {name: item_id, in: path, required: true, schema: {type: string}}\n",
            &body,
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Item:\n      type: object\n      required: [name]\n      properties:\n        name: {{type: string, minLength: 1}}\n        tags: {{type: array, items: {{type: object}}}}\n      example: {{name: declared, tags: ['{{}}']}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    // A typeless path parameter samples to nothing, so Fern's importer builds
    // no example for the operation and its IR fallback writes the required
    // fields alone, where the schema's example and its string `tags` item
    // would otherwise stand; the typed sibling keeps the declared name.
    assert_eq!(
        call(&reference, "patch_item"),
        ["item_id=\"item_id\",", "name=\"x\","],
        "{reference}"
    );
    let copied = call(&reference, "copy_item");
    assert!(
        copied.contains(&"name=\"declared\",".to_string()),
        "{reference}"
    );
}

#[test]
fn a_free_form_body_whose_alternatives_require_properties_passes_one() {
    // get-a-room's room message: a closed object whose `anyOf` arms each
    // require a property, which Fern types free-form and passes its
    // `{"key": "value"}` placeholder, holding neither property and one the
    // object forbids. crozier passes the first arm's property.
    let paths = [
        operation(
            "/messages",
            "sendMessage",
            "",
            &raw_body("{type: object, additionalProperties: false, properties: {text: {type: string, minLength: 1}, attachment_ids: {type: array, items: {type: string}}}, anyOf: [{required: [text]}, {required: [attachment_ids]}]}"),
        ),
        operation(
            "/notes",
            "postNote",
            "",
            &raw_body("{type: object, additionalProperties: true}"),
        ),
    ]
    .concat();
    let spec = format!("{HEADER}paths:\n{paths}");
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "send_message"),
        ["request={", "\"text\": \"string\"", "},"],
        "{reference}"
    );
    // A free-form body demanding nothing keeps Fern's placeholder.
    assert_eq!(
        call(&reference, "post_note"),
        ["request={", "\"key\": \"value\"", "},"],
        "{reference}"
    );
    let client = read(&out, "src/acme/berths/client.py");
    assert!(
        client.contains("request={\"text\": \"string\"},"),
        "{client}"
    );
}

#[test]
fn a_body_fern_leaves_untyped_still_passes_the_properties_its_schema_requires() {
    // Fern types each of these bodies free-form and passes its
    // `{"key": "value"}` placeholder, which lacks every required property:
    // a percent-encoded `$ref` it leaves unresolved (Milvus's `Role%26User`,
    // nextgen's `%7B%7BbaseUrl%7D%7D~1…Request`), a component the document
    // ignores (FAI's `CreateCodeRecordRequest`), and a `oneOf` of objects
    // (ai-riksarkivet's lineage event). crozier passes the properties of the
    // component, or of the first member, each valued by its own example or
    // its shape.
    let paths = [
        operation(
            "/roles/grant",
            "grantRole",
            "",
            &raw_body("{$ref: '#/components/schemas/Role%26User'}"),
        ),
        operation(
            "/a/{id}/notes",
            "postNote",
            "      parameters:\n        - {name: id, in: path, required: true, schema: {type: string}}\n",
            &raw_body("{$ref: '#/components/schemas/%7B%7BbaseUrl%7D%7D~1a~1%3Aid~1notesRequest'}"),
        ),
        operation(
            "/code",
            "createCode",
            "",
            &raw_body("{$ref: '#/components/schemas/CreateCode'}"),
        ),
        operation(
            "/lineage",
            "ingestEvent",
            "",
            &raw_body("{additionalProperties: true, oneOf: [{additionalProperties: true, required: [eventType, run], properties: {eventType: {type: string, enum: [START, COMPLETE]}, run: {type: object, required: [runId], properties: {runId: {type: string}}}}}, {additionalProperties: true, required: [dataset], properties: {dataset: {type: string}}}]}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Role&User:\n      type: object\n      required: [roleName, userName]\n      properties: {{roleName: {{type: string, example: admin}}, userName: {{type: string}}}}\n    '{{{{baseUrl}}}}/a/:id/notesRequest':\n      type: object\n      required: [note]\n      properties: {{note: {{type: string}}}}\n    CreateCode:\n      type: object\n      x-fern-ignore: true\n      required: [document]\n      properties: {{document: {{type: string}}}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "grant_role"),
        [
            "request={",
            "\"roleName\": \"admin\",",
            "\"userName\": \"string\"",
            "},"
        ],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "post_note"),
        ["id=\"id\",", "request={", "\"note\": \"string\"", "},"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "create_code"),
        ["request={", "\"document\": \"string\"", "},"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "ingest_event"),
        [
            "request={",
            "\"eventType\": \"START\",",
            "\"run\": {\"runId\": \"string\"}",
            "},"
        ],
        "{reference}"
    );
}

#[test]
fn a_free_form_property_whose_schema_requires_names_passes_them() {
    // VTEX's mapper registration: the body's `properties` property is an
    // object requiring `allowsRemap`, which it declares only under `items`,
    // so Fern types it free-form and passes its `{"key": "value"}`
    // placeholder. crozier passes the required name, valued by itself as its
    // schema leaves it unconstrained; a free-form sibling requiring nothing
    // keeps the placeholder.
    let paths = operation(
        "/register",
        "registerMapper",
        "",
        &raw_body("{type: object, required: [name, properties, extras], properties: {name: {type: string}, properties: {type: object, required: [allowsRemap], items: {type: object, properties: {allowsRemap: {type: boolean}}}}, extras: {type: object}}}"),
    );
    let (_dir, out) = generate_ok(&format!("{HEADER}paths:\n{paths}"));
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "register_mapper"),
        [
            "name=\"name\",",
            "properties={",
            "\"allowsRemap\": \"allowsRemap\"",
            "},",
            "extras={",
            "\"key\": \"value\"",
            "},",
        ],
        "{reference}"
    );
    let client = read(&out, "src/acme/berths/client.py");
    assert!(
        client.contains("properties={\"allowsRemap\": \"allowsRemap\"},"),
        "{client}"
    );
}

#[test]
fn an_object_no_natural_value_satisfies_keeps_fern_s_value_and_is_recorded_unsatisfiable() {
    // Palo Alto's `lifetime`: a `oneOf` of open objects requiring nothing,
    // which every natural object matches twice; AssemblyAI's transcript body:
    // the `allOf` of a closed part declaring only `audio_url` and a closed
    // part requiring `speech_models`, which no object satisfies. Each keeps
    // Fern's value — `audio_url="audio_url"` is not repaired to a URL, as no
    // body holding it is valid — and the record names the proof, once per
    // call for the body.
    let paths = [
        operation(
            "/tunnels",
            "createTunnel",
            "",
            &raw_body("{type: object, required: [lifetime], properties: {lifetime: {oneOf: [{type: object, properties: {seconds: {type: integer}}}, {type: object, properties: {minutes: {type: integer}}}]}}}"),
        ),
        operation(
            "/transcripts",
            "submit",
            "",
            &raw_body("{$ref: '#/components/schemas/Params'}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Params:\n      type: object\n      additionalProperties: false\n      allOf:\n        - {{type: object, additionalProperties: false, required: [audio_url], properties: {{audio_url: {{type: string, format: url}}}}}}\n        - $ref: '#/components/schemas/Options'\n    Options:\n      type: object\n      additionalProperties: false\n      required: [speech_models]\n      properties:\n        speech_models: {{type: array, items: {{type: string}}}}\n        punctuate: {{type: boolean}}\n"
    );
    let dir = tempfile::tempdir().expect("tempdir");
    let path = dir.path().join("api.yml");
    std::fs::write(&path, &spec).unwrap();
    let out = dir.path().join("out");
    let records = dir.path().join("records");
    std::fs::create_dir(&records).unwrap();
    super::crozier()
        .env("CROZIER_RECORD_EXAMPLE_VALUES", &records)
        .args(["generate", "--spec"])
        .arg(&path)
        .arg("--output")
        .arg(&out)
        .args(["--package-name", "acme"])
        .assert()
        .success();
    // Neither body admits any value, so the full-schema twin must see both
    // requests rejected.
    crate::full_schema::unsatisfiable(&["POST /tunnels", "POST /transcripts"]);
    crate::full_schema::check(&path, &out);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "create_tunnel"),
        ["lifetime=CreateTunnelRequestLifetimeSeconds(),"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "submit"),
        [
            "speech_models=[",
            "\"speech_models\"",
            "],",
            "audio_url=\"audio_url\","
        ],
        "{reference}"
    );
    let rows: Vec<Vec<String>> = std::fs::read_dir(&records)
        .unwrap()
        .flat_map(|entry| {
            std::fs::read_to_string(entry.unwrap().path())
                .unwrap()
                .lines()
                .map(|line| line.split('\t').map(str::to_owned).collect())
                .collect::<Vec<_>>()
        })
        .filter(|row: &Vec<String>| row[0] == "reference.md")
        .collect();
    let summary: Vec<(&str, &str, &str)> = rows
        .iter()
        .map(|row| (row[2].as_str(), row[5].as_str(), row[7].as_str()))
        .collect();
    assert_eq!(
        summary,
        [
            ("lifetime", "oneOf=2", "unsatisfiable-schema"),
            ("request.speech_models", "allOf=2", "unsatisfiable-schema"),
        ],
        "{rows:?}"
    );
}

#[test]
fn a_required_untyped_nullable_body_is_passed_its_placeholder() {
    // braintrust's proxy endpoints: a required body of schema
    // `{nullable: true}`, which Fern types `Optional[Any]` and works with a
    // bare call, so the SDK sends no body the server requires. crozier passes
    // Fern's free-form placeholder; an optional body of the same schema stays
    // out of its call.
    let paths = [
        operation(
            "/proxy/auto",
            "proxyAuto",
            "",
            "      requestBody:\n        required: true\n        content:\n          application/json:\n            schema: {nullable: true}\n",
        ),
        operation(
            "/proxy/maybe",
            "proxyMaybe",
            "",
            "      requestBody:\n        content:\n          application/json:\n            schema: {nullable: true}\n",
        ),
    ]
    .concat();
    let (_dir, out) = generate_ok(&format!("{HEADER}paths:\n{paths}"));
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "proxy_auto"),
        ["request={", "\"key\": \"value\"", "},"],
        "{reference}"
    );
    assert!(
        reference.contains("client.berths.proxy_maybe()"),
        "{reference}"
    );
    let client = read(&out, "src/acme/berths/client.py");
    assert!(client.contains("request={\"key\": \"value\"},"), "{client}");
}

#[test]
fn a_body_whose_else_applies_passes_its_required_names() {
    // Fergus's job: `if: {required: [isDraft]}`, `else` a component requiring
    // `description`, `customerId` and `siteId`. The minimal call passes no
    // `isDraft`, so the `else` applies and Fern's call, holding only the
    // root's required names, fails it. crozier passes the `else`'s names too;
    // a body whose `if` requires a name the call passes is left alone.
    let paths = [
        operation(
            "/jobs",
            "postJob",
            "",
            &raw_body("{type: object, required: [title], properties: {isDraft: {type: boolean}, title: {type: string}, description: {type: string}, siteId: {type: number}}, if: {required: [isDraft], properties: {isDraft: {enum: [true]}}}, else: {$ref: '#/components/schemas/NonDraft'}}"),
        ),
        operation(
            "/drafts",
            "postDraft",
            "",
            &raw_body("{type: object, required: [title], properties: {title: {type: string}, description: {type: string}}, if: {required: [title]}, else: {$ref: '#/components/schemas/NonDraft'}}"),
        ),
    ]
    .concat();
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    NonDraft:\n      type: object\n      required: [title, description, siteId]\n      properties: {{title: {{type: string}}, description: {{type: string}}, siteId: {{type: number}}}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "post_job"),
        [
            "title=\"title\",",
            "description=\"description\",",
            "site_id=1.1,"
        ],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "post_draft"),
        ["title=\"title\","],
        "{reference}"
    );
}

#[test]
fn a_list_beneath_unique_items_drops_its_repeated_items() {
    // Confluent's `TagDef.example` declares `superTypes: [superTypes,
    // superTypes]` beneath `uniqueItems: true`, which Fern writes as it is.
    // crozier drops the repeat; a list without `uniqueItems` keeps it, and one
    // whose `minItems` the dropped list would break is padded back with a
    // distinct item, as `["p", "p"]` satisfies no `uniqueItems` schema.
    let paths = operation(
        "/tags",
        "createTag",
        "",
        &raw_body("{$ref: '#/components/schemas/TagDef'}"),
    );
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    TagDef:\n      type: object\n      required: [superTypes, aliases, pair]\n      properties:\n        superTypes: {{type: array, uniqueItems: true, items: {{type: string}}}}\n        aliases: {{type: array, items: {{type: string}}}}\n        pair: {{type: array, uniqueItems: true, minItems: 2, items: {{type: string}}}}\n      example: {{superTypes: [superTypes, superTypes], aliases: [a, a], pair: [p, p]}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let client = read(&out, "src/acme/berths/client.py");
    assert!(client.contains("super_types=[\"superTypes\"],"), "{client}");
    assert!(client.contains("aliases=[\"a\", \"a\"],"), "{client}");
    assert!(client.contains("pair=[\"p\", \"p2\"],"), "{client}");
}

#[test]
fn an_empty_tuple_beneath_tuple_alternatives_takes_the_first_s_items() {
    // rs-server's `bbox`: a list of items each an `anyOf` of a 4- and a
    // 6-number tuple, which Fern writes `[[]]`, an item both reject. crozier
    // writes the first tuple's minimal items.
    let number = "{anyOf: [{type: number}, {type: integer}]}";
    let tuple = |n: usize| {
        format!(
            "{{type: array, minItems: {n}, maxItems: {n}, prefixItems: [{}]}}",
            vec![number; n].join(", ")
        )
    };
    let spec = format!(
        "openapi: 3.1.0\ninfo: {{title: Harbor, version: '1'}}\npaths:\n{}components:\n  schemas:\n    SpatialExtent:\n      type: object\n      required: [bbox]\n      properties:\n        bbox: {{type: array, title: Bbox, items: {{anyOf: [{}, {}]}}}}\n",
        operation(
            "/extents",
            "createExtent",
            "",
            &raw_body("{type: object, required: [spatial], properties: {spatial: {$ref: '#/components/schemas/SpatialExtent'}}}"),
        ),
        tuple(4),
        tuple(6)
    );
    let (_dir, out) = generate_ok(&spec);
    let client = read(&out, "src/acme/berths/client.py");
    assert!(client.contains("bbox=[[1.1, 1.1, 1.1, 1.1]],"), "{client}");
}

#[test]
fn a_uuid_string_beside_a_discriminated_union_of_objects_is_written_a_uuid() {
    // vocode's `AgentParams.voice`: `anyOf` a `format: uuid` string and a
    // discriminated `oneOf` of voice configs. Fern writes the name
    // placeholder `voice="voice"`, which neither branch accepts; crozier
    // writes the string branch's UUID.
    let paths = operation(
        "/agents",
        "createAgent",
        "",
        &raw_body("{type: object, required: [voice], properties: {voice: {anyOf: [{type: string, format: uuid}, {oneOf: [{$ref: '#/components/schemas/Azure'}, {$ref: '#/components/schemas/Eleven'}], discriminator: {propertyName: type, mapping: {voice_azure: '#/components/schemas/Azure', voice_eleven: '#/components/schemas/Eleven'}}}]}}}"),
    );
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Azure:\n      type: object\n      required: [type]\n      properties: {{type: {{type: string, enum: [voice_azure]}}, rate: {{type: integer}}}}\n    Eleven:\n      type: object\n      required: [type]\n      properties: {{type: {{type: string, enum: [voice_eleven]}}, voice_id: {{type: string}}}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    let voice = call(&reference, "create_agent");
    assert_eq!(voice.len(), 1, "{reference}");
    let value = voice[0]
        .strip_prefix("voice=\"")
        .and_then(|rest| rest.strip_suffix("\","))
        .unwrap_or_else(|| panic!("{reference}"));
    assert!(
        value.len() == 36 && value.chars().filter(|c| *c == '-').count() == 4,
        "{reference}"
    );
}

#[test]
fn a_typeless_restatement_passes_the_scalar_its_all_of_parent_declares() {
    // nexmo-messages' SMS body: `allOf` of `Text`, which declares `text: {type:
    // string, example: …}` inside its own `allOf`, and an inline member
    // restating `text` with a description alone. Fern types the field unknown
    // and writes `text={"key": "value"}`, which `Text`'s string rejects.
    // crozier keeps the unknown type and passes the declared string; a
    // restatement whose parent declares an object keeps the placeholder.
    let paths = operation(
        "/messages",
        "sendMessage",
        "",
        &raw_body("{oneOf: [{allOf: [{$ref: '#/components/schemas/Text'}, {properties: {text: {description: The SMS text.}, note: {description: A restated note.}}}]}, {$ref: '#/components/schemas/Other'}]}"),
    );
    let spec = format!(
        "{HEADER}paths:\n{paths}components:\n  schemas:\n    Base:\n      type: object\n      required: [to]\n      properties: {{to: {{type: string}}}}\n    Text:\n      allOf:\n        - $ref: '#/components/schemas/Base'\n        - properties:\n            text: {{type: string, example: 'Your code is 12345.'}}\n            note: {{type: object, properties: {{x: {{type: string}}}}}}\n          required: [text, note]\n    Other:\n      type: object\n      required: [z]\n      properties: {{z: {{type: string}}}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    let args = call(&reference, "send_message");
    assert!(
        args.contains(&"text=\"Your code is 12345.\",".to_string()),
        "{reference}"
    );
    assert!(
        args.contains(&"note={\"key\": \"value\"},".to_string()),
        "{reference}"
    );
    let client = read(&out, "src/acme/berths/client.py");
    assert!(client.contains("text=\"Your code is 12345.\","), "{client}");
    let model = read(&out, "src/acme/berths/types/send_message_request_zero.py");
    assert!(model.contains("    text: typing.Any\n"), "{model}");
}

#[test]
fn a_discriminated_union_example_takes_the_first_variant_its_one_of_lists_once() {
    // ingef-conquery's `FilterValue`: the mapping's first target,
    // `IntegerRange`, is not among the `oneOf` arms, and `NumberRange`, whose
    // `type` enum admits `INTEGER_RANGE` too, is listed twice. Fern constructs
    // `FilterValue_IntegerRange()`, which matches both identical arms and so
    // fails the `oneOf`. crozier constructs the first variant listed once; a
    // union whose first mapped target is listed once keeps it.
    let filters = operation(
        "/filters",
        "resolveFilters",
        "",
        &raw_body("{type: array, items: {$ref: '#/components/schemas/FilterValue'}}"),
    );
    let plain = operation(
        "/plain",
        "resolvePlain",
        "",
        &raw_body("{type: array, items: {$ref: '#/components/schemas/Plain'}}"),
    );
    let spec = format!(
        "{HEADER}paths:\n{filters}{plain}components:\n  schemas:\n    FilterValue:\n      oneOf:\n        - $ref: '#/components/schemas/NumberRange'\n        - $ref: '#/components/schemas/NumberRange'\n        - $ref: '#/components/schemas/Whole'\n      discriminator:\n        propertyName: type\n        mapping:\n          INTEGER_RANGE: '#/components/schemas/IntegerRange'\n          REAL_RANGE: '#/components/schemas/NumberRange'\n          MONEY_RANGE: '#/components/schemas/NumberRange'\n          INTEGER: '#/components/schemas/Whole'\n    Plain:\n      oneOf:\n        - $ref: '#/components/schemas/IntegerRange'\n        - $ref: '#/components/schemas/Whole'\n      discriminator:\n        propertyName: type\n        mapping:\n          INTEGER_RANGE: '#/components/schemas/IntegerRange'\n          INTEGER: '#/components/schemas/Whole'\n    IntegerRange:\n      type: object\n      required: [type]\n      properties: {{type: {{type: string, enum: [INTEGER_RANGE]}}, min: {{type: integer}}}}\n    NumberRange:\n      type: object\n      required: [type]\n      properties: {{type: {{type: string, enum: [INTEGER_RANGE, REAL_RANGE, MONEY_RANGE]}}, min: {{type: number}}}}\n    Whole:\n      type: object\n      required: [type]\n      properties: {{type: {{type: string, enum: [INTEGER]}}, value: {{type: integer}}}}\n"
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    assert_eq!(
        call(&reference, "resolve_filters"),
        ["request=[", "FilterValue_Integer()", "],"],
        "{reference}"
    );
    assert_eq!(
        call(&reference, "resolve_plain"),
        ["request=[", "Plain_IntegerRange()", "],"],
        "{reference}"
    );
}

#[test]
fn a_typeless_restated_property_passes_a_value_its_sibling_declaration_accepts() {
    // qredence-fleet-rlm's `SettingsPolicyPatchRequest`: a `oneOf` arm restates
    // `scope` and `path` as `{not: {type: null}}` beside sibling declarations
    // `anyOf [string pattern, null]`. Fern types the fields unknown and
    // passes `{"key": "value"}`, which the declarations reject. crozier keeps
    // the unknown type and passes the wire name where the pattern accepts it;
    // `code`, whose pattern rejects its name, the value the pattern accepts.
    let paths = operation(
        "/policy",
        "updatePolicy",
        "",
        &raw_body("{$ref: '#/components/schemas/PolicyPatch'}"),
    );
    let spec = format!(
        "{}paths:\n{paths}components:\n  schemas:\n    PolicyPatch:\n      type: object\n      additionalProperties: false\n      oneOf:\n        - properties: {{scope: {{not: {{type: 'null'}}}}, path: {{not: {{type: 'null'}}}}, code: {{not: {{type: 'null'}}}}}}\n          required: [scope, path, code]\n        - properties: {{profile: {{not: {{type: 'null'}}}}}}\n          required: [profile]\n      properties:\n        scope: {{anyOf: [{{type: string, minLength: 1, pattern: '^[A-Za-z0-9][A-Za-z0-9._-]{{0,127}}$'}}, {{type: 'null'}}]}}\n        path: {{anyOf: [{{type: string, pattern: '^[a-z][a-z0-9_.]*$'}}, {{type: 'null'}}]}}\n        code: {{anyOf: [{{type: string, pattern: '^[0-9]+$'}}, {{type: 'null'}}]}}\n        profile: {{anyOf: [{{type: string}}, {{type: 'null'}}]}}\n",
        HEADER.replace("3.0.3", "3.1.0")
    );
    let (_dir, out) = generate_ok(&spec);
    let reference = read(&out, "reference.md");
    let args = call(&reference, "update_policy");
    for expected in ["scope=\"scope\",", "path=\"path\",", "code=\"0\","] {
        assert!(
            args.contains(&expected.to_string()),
            "{expected} in {reference}"
        );
    }
    let client = read(&out, "src/acme/berths/client.py");
    assert!(client.contains("scope=\"scope\","), "{client}");
    let model = read(&out, "src/acme/types/policy_patch_code.py");
    assert!(model.contains("    scope: typing.Any\n"), "{model}");
}

sdk_env_full_schema!("gap_ledger_examples.rs";
    a_url_byte_uuid_or_duration_value_is_one_its_format_accepts,
    a_closed_empty_object_is_passed_empty_whole_optional_or_by_reference,
    a_scalar_one_of_or_any_of_value_satisfies_its_alternatives,
    a_body_schema_demanding_more_than_its_required_fields_gets_them_passed,
    a_nested_array_declared_for_a_list_of_message_variants_gives_way_to_a_variant,
    a_required_object_query_parameter_passes_a_field,
    a_string_item_of_an_object_list_and_a_nullable_unknown_take_the_pair_s_values,
    a_typeless_path_parameter_leaves_the_call_to_the_fallback_example,
    a_free_form_body_whose_alternatives_require_properties_passes_one,
    a_body_fern_leaves_untyped_still_passes_the_properties_its_schema_requires,
    a_free_form_property_whose_schema_requires_names_passes_them,
    an_object_no_natural_value_satisfies_keeps_fern_s_value_and_is_recorded_unsatisfiable,
    a_required_untyped_nullable_body_is_passed_its_placeholder,
    a_body_whose_else_applies_passes_its_required_names,
    a_list_beneath_unique_items_drops_its_repeated_items,
    an_empty_tuple_beneath_tuple_alternatives_takes_the_first_s_items,
    a_uuid_string_beside_a_discriminated_union_of_objects_is_written_a_uuid,
    a_typeless_restatement_passes_the_scalar_its_all_of_parent_declares,
    a_discriminated_union_example_takes_the_first_variant_its_one_of_lists_once,
    a_typeless_restated_property_passes_a_value_its_sibling_declaration_accepts,
);
