//! The worked-example values the certified-pair gap ledger (`spike-gap-ledger`,
//! Fern CLI 5.216.0 / fern-python-sdk 5.42.0) measured apart on unregistered
//! documents, in README.md, reference.md and the client docstrings. Each journey
//! generates one small document written for its shape through the compiled
//! binary, asserts the call the certified pair writes, that every value it
//! passes is valid for its schema, and that every keyword it passes is a
//! parameter of the generated method or a field of the generated model.

use std::path::Path;

use super::crozier;

/// Generate `spec` in `mode` into `dir/out-<mode>`, asserting success.
fn generate(dir: &Path, spec: &str, mode: &str) -> std::path::PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    crate::full_schema::check(&dir.join("openapi.yml"), &out);
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// Assert `text` holds `snippet`, quoting both on failure.
fn assert_holds(text: &str, snippet: &str) {
    assert!(text.contains(snippet), "expected\n{snippet}\nin\n{text}");
}

/// The keyword names of a Python signature or class body: every `name:`
/// opening a line or following `*, ` or `, ` on one.
fn declared_names(source: &str) -> Vec<String> {
    source
        .split(['\n', ','])
        .filter_map(|part| {
            let part = part.trim_start().trim_start_matches("*").trim_start();
            let (name, _) = part.split_once(':')?;
            (!name.is_empty() && name.chars().all(|c| c.is_ascii_alphanumeric() || c == '_'))
                .then(|| name.to_string())
        })
        .collect()
}

/// Assert every keyword `call` passes at `indent` is one of `names`.
fn assert_keywords_bind(call: &str, indent: usize, names: &[String]) {
    let pad = " ".repeat(indent);
    for line in call.lines() {
        let Some(rest) = line.strip_prefix(&pad) else {
            continue;
        };
        if rest.starts_with(' ') {
            continue;
        }
        if let Some((keyword, _)) = rest.split_once('=') {
            assert!(
                names.iter().any(|name| name == keyword),
                "`{keyword}` is not declared by the generated code ({names:?})"
            );
        }
    }
}

/// A variant whose tag is optional, an enum of its own and defaulted (idun's
/// `SimpleBanListConfig.config_id`, the Mistral `AssistantMessage.role`): the
/// certified pair's docstring appends the tag after the variant's required
/// fields, and its `reference.md` leaves it out with its import.
const OPTIONAL_ENUM_TAG: &str = "\
openapi: 3.1.0
info: {title: Guardrails, version: \"1\"}
paths:
  /guardrails:
    post:
      operationId: create_guardrail
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/GuardrailCreate'}
      responses:
        '204': {description: ok}
  /guardrails/{id}:
    patch:
      operationId: patch_guardrail
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/GuardrailPatch'}
      responses:
        '204': {description: ok}
components:
  schemas:
    GuardrailCreate:
      type: object
      required: [name, guardrail]
      properties:
        name: {type: string}
        guardrail:
          anyOf:
            - $ref: '#/components/schemas/BanListConfig'
            - $ref: '#/components/schemas/PiiConfig'
    BanListConfig:
      type: object
      required: [banned_words]
      properties:
        config_id: {type: string, const: ban_list, default: ban_list}
        banned_words: {type: array, items: {type: string}}
    PiiConfig:
      type: object
      required: [entities]
      properties:
        config_id: {type: string, const: pii, default: pii}
        entities: {type: array, items: {type: string}}
    GuardrailPatch:
      type: object
      properties:
        guardrail:
          anyOf:
            - $ref: '#/components/schemas/BanListConfig'
            - $ref: '#/components/schemas/PiiConfig'
            - type: 'null'
";

#[test]
fn an_optional_enum_tag_trails_the_docstring_call_and_is_left_out_of_the_reference() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), OPTIONAL_ENUM_TAG, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(
        &client,
        "            guardrail=GuardrailCreateGuardrail_BanList(
                banned_words=[\"banned_words\"],
                config_id=BanListConfigConfigId.BAN_LIST,
            ),",
    );
    let reference = read(&out, "reference.md");
    assert_holds(
        &reference,
        "from fern import FernApi, GuardrailCreateGuardrail_BanList\n",
    );
    assert_holds(
        &reference,
        "    guardrail=GuardrailCreateGuardrail_BanList(
        banned_words=[
            \"banned_words\"
        ],
    ),",
    );
    assert!(!reference.contains("config_id="), "{reference}");
    // The tag's value is the enum member the variant's `const` names, and both
    // calls pass only fields the variant declares.
    let tag = read(&out, "src/fern/types/ban_list_config_config_id.py");
    assert_holds(&tag, "BAN_LIST = \"ban_list\"");
    let variant = read(&out, "src/fern/types/guardrail_create_guardrail.py");
    let variant = &variant[variant
        .find("class GuardrailCreateGuardrail_BanList")
        .expect("variant")..];
    let fields = declared_names(&variant[..variant.find("if IS_PYDANTIC_V2").expect("end")]);
    let call = &client[client
        .find("GuardrailCreateGuardrail_BanList(\n")
        .expect("call")..];
    assert_keywords_bind(
        &call[..call.find("            ),").expect("end")],
        16,
        &fields,
    );
}

/// A variant inheriting its tag property from a referenced base, typed by its
/// one value and declaring no default (ctrlX's `LoadTask`): the certified
/// pair's docstring passes the tag the example gives as its string, and its
/// `reference.md` constructs the variant bare.
const INHERITED_LITERAL_TAG: &str = "\
openapi: 3.0.0
info: {title: Kiln tasks, version: \"1\"}
paths:
  /tasks:
    post:
      operationId: create_task
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/FireTask'
                - $ref: '#/components/schemas/CoolTask'
              discriminator:
                propertyName: action
                mapping:
                  fire_async: '#/components/schemas/FireTask'
                  cool_async: '#/components/schemas/CoolTask'
            examples:
              fire:
                value: {action: fire_async}
      responses:
        '204': {description: ok}
components:
  schemas:
    Task:
      type: object
      discriminator: {propertyName: action}
      properties:
        id: {type: string, readOnly: true}
        action: {type: string}
    FireTask:
      allOf:
        - $ref: '#/components/schemas/Task'
        - $ref: '#/components/schemas/FireTask_allOf'
    FireTask_allOf:
      properties:
        action: {type: string, enum: [fire_async]}
        cone: {type: integer}
    CoolTask:
      allOf:
        - $ref: '#/components/schemas/Task'
        - $ref: '#/components/schemas/CoolTask_allOf'
    CoolTask_allOf:
      properties:
        action: {type: string, enum: [cool_async]}
";

#[test]
fn an_inherited_literal_tag_is_passed_in_the_docstring_only() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), INHERITED_LITERAL_TAG, mode);
        let client = read(&out, "src/fern/client.py");
        assert_holds(
            &client,
            "            request=CreateTaskRequest_FireAsync(
                action=\"fire_async\",
            ),",
        );
        let reference = read(&out, "reference.md");
        assert_holds(&reference, "    request=CreateTaskRequest_FireAsync(),\n");
        // The string is the one value the variant's `Literal` admits.
        let types = read(&out, "src/fern/types/create_task_request.py");
        assert_holds(
            &types,
            "    action: typing.Literal[\"fire_async\"] = \"fire_async\"",
        );
    }
}

/// A body requiring a typeless property takes no importer example, and Fern's
/// IR fallback works it (idun's `RunAgentInput`): a list of a model requiring
/// an untyped field is two items passing it `{"key": "value"}`, and a named
/// free-form map is keyed by its own name.
const FALLBACK_UNTYPED_FIELDS: &str = "\
openapi: 3.1.0
info: {title: Agent runs, version: \"1\"}
paths:
  /agent/run:
    post:
      operationId: run_agent
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/RunInput'}
      responses:
        '204': {description: ok}
components:
  schemas:
    RunInput:
      type: object
      required: [state, notes, tools]
      properties:
        state: {title: State}
        notes:
          type: array
          items: {$ref: '#/components/schemas/Note'}
        tools:
          type: array
          items: {$ref: '#/components/schemas/Tool'}
    Note:
      type: object
      required: [id, content]
      properties:
        id: {type: string}
        content: {type: object, additionalProperties: true}
    Tool:
      type: object
      required: [name, parameters]
      properties:
        name: {type: string}
        parameters: {title: Parameters}
";

#[test]
fn the_fallback_builds_untyped_items_and_keys_a_free_form_map_by_its_name() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), FALLBACK_UNTYPED_FIELDS, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(&client, "        from fern import FernApi, Note, Tool\n");
    assert_holds(
        &client,
        "                Note(
                    id=\"id\",
                    content={\"content\": {\"key\": \"value\"}},
                ),",
    );
    assert_holds(
        &client,
        "            tools=[
                Tool(
                    name=\"name\",
                    parameters={\"key\": \"value\"},
                ),
                Tool(
                    name=\"name\",
                    parameters={\"key\": \"value\"},
                ),
            ],",
    );
    let reference = read(&out, "reference.md");
    assert_holds(
        &reference,
        "            content={
                \"content\": {\"key\": \"value\"}
            },",
    );
    assert_holds(&reference, "from fern import FernApi, Note, Tool\n");
    // `content` is `Dict[str, Any]` and `parameters` `Any`: both admit the
    // values, and the keywords are the models' fields.
    let note = read(&out, "src/fern/types/note.py");
    assert_holds(&note, "    content: typing.Dict[str, typing.Any]");
    let tool = read(&out, "src/fern/types/tool.py");
    assert_holds(&tool, "    parameters: typing.Any");
    assert_holds(&tool, "    name: str");
}

/// A union member's required property the example leaves out takes its own
/// declared example (ctrlX's deprecated `TaskPing.address`).
const OMITTED_REQUIRED_PROPERTY: &str = "\
openapi: 3.0.3
info: {title: Network tasks, version: \"1\"}
paths:
  /tasks:
    post:
      operationId: create_task
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/TaskPing'
                - $ref: '#/components/schemas/TaskArp'
            examples:
              ping:
                value: {action: ping, parameters: {count: 4}}
      responses:
        '204': {description: ok}
components:
  schemas:
    Task:
      type: object
      properties:
        id: {type: string, readOnly: true}
        action: {type: string}
    TaskPing:
      allOf:
        - $ref: '#/components/schemas/Task'
        - $ref: '#/components/schemas/TaskPing_allOf'
      required: [action, address]
    TaskPing_allOf:
      properties:
        action: {type: string, enum: [ping], example: ping}
        parameters:
          type: object
          properties:
            count: {type: integer}
        address: {type: string, deprecated: true, example: 192.168.0.1}
    TaskArp:
      allOf:
        - $ref: '#/components/schemas/Task'
        - type: object
          properties:
            action: {type: string, enum: [arp]}
      required: [action]
";

#[test]
fn a_required_property_the_example_omits_takes_its_own_declared_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), OMITTED_REQUIRED_PROPERTY, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(&client, "                address=\"192.168.0.1\",\n");
    let reference = read(&out, "reference.md");
    assert_holds(&reference, "        address=\"192.168.0.1\",\n");
    assert!(!client.contains("address=\"address\""), "{client}");
    // `address` is a plain string field of the model, which the declared
    // string satisfies.
    let model = read(&out, "src/fern/types/task_ping.py");
    assert_holds(&model, "    address: str");
}

/// A nullable request model built from its schema-level example (Infobip's
/// `WhatsappUpdateTemplateRequest`, `anyOf: []`, `nullable: true`): an enum
/// field the example names is that member, not the enum's first.
const NULLABLE_BODY_ENUM_EXAMPLE: &str = "\
openapi: 3.0.3
info: {title: Templates, version: \"1\"}
paths:
  /t/{id}:
    put:
      operationId: update_template
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/UpdateRequest'}
      responses:
        '204': {description: ok}
components:
  schemas:
    Category:
      type: string
      enum: [authentication, marketing, utility]
      example: utility
    UpdateRequest:
      anyOf: []
      nullable: true
      type: object
      example: {category: utility, name: hello}
      properties:
        category: {$ref: '#/components/schemas/Category'}
        name: {type: string}
";

#[test]
fn a_nullable_body_model_passes_the_enum_member_its_example_names() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), NULLABLE_BODY_ENUM_EXAMPLE, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(
        &client,
        "            request=UpdateRequest(
                category=Category.UTILITY,
                name=\"hello\",
            ),",
    );
    let reference = read(&out, "reference.md");
    assert_holds(&reference, "        category=Category.UTILITY,\n");
    let category = read(&out, "src/fern/types/category.py");
    assert_holds(&category, "UTILITY = \"utility\"");
    let literals = generate(dir.path(), NULLABLE_BODY_ENUM_EXAMPLE, "literals");
    assert_holds(
        &read(&literals, "src/fern/client.py"),
        "                category=\"utility\",\n",
    );
}

/// Three shapes of one document: a required nullable model (EOS's
/// `pv_akku`), an array query parameter declaring a scalar example (Better
/// Stack's `customField`), and an operation answering only a schemaless vendor
/// media type (Modal's `step_v1steps_post`).
const IMPORTED_SHAPES: &str = "\
openapi: 3.1.0
info: {title: Energy, version: \"1\"}
paths:
  /optimize:
    post:
      operationId: optimize
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/OptimizeParameters'}
      responses:
        '204': {description: ok}
  /monitors:
    get:
      operationId: list_monitors
      parameters:
        - name: customField
          in: query
          required: false
          schema: {type: array, items: {type: string}, example: 'environment:production'}
        - name: limit
          in: query
          required: false
          schema: {type: integer, example: 50}
      responses:
        '204': {description: ok}
  /steps:
    post:
      operationId: run_steps
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/StepRequest'}
      responses:
        '200':
          description: ok
          content:
            application/vnd.kiln.step;v=1: {}
components:
  schemas:
    OptimizeParameters:
      type: object
      required: [hours, battery]
      properties:
        hours: {type: integer}
        battery:
          anyOf:
            - $ref: '#/components/schemas/BatteryParameters'
            - type: 'null'
    BatteryParameters:
      type: object
      required: [device_id, capacity_wh]
      properties:
        device_id: {type: string, examples: [battery1]}
        capacity_wh: {type: integer, exclusiveMinimum: 0, examples: [8000]}
        hours:
          anyOf: [{type: integer}, {type: 'null'}]
    StepRequest:
      type: object
      required: [actions]
      properties:
        actions:
          type: array
          items: {$ref: '#/components/schemas/Action'}
    Action:
      oneOf:
        - $ref: '#/components/schemas/ClickAction'
        - $ref: '#/components/schemas/TypeAction'
      discriminator:
        propertyName: type
        mapping:
          click: '#/components/schemas/ClickAction'
          type: '#/components/schemas/TypeAction'
    ClickAction:
      type: object
      properties:
        type: {type: string, const: click}
        x: {type: integer}
    TypeAction:
      type: object
      properties:
        type: {type: string, const: type}
        text: {type: string}
";

#[test]
fn imported_examples_build_a_nullable_model_drop_a_scalar_array_example_and_keep_one_item() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), IMPORTED_SHAPES, "python-enums");
    let client = read(&out, "src/fern/client.py");
    let reference = read(&out, "reference.md");
    // The nullable model is built from its fields' declared examples in
    // every writer; `capacity_wh` 8000 is above its exclusive minimum.
    let battery = "            battery=BatteryParameters(
                device_id=\"battery1\",
                capacity_wh=8000,
            ),";
    assert_holds(&client, battery);
    assert_holds(&reference, "    battery=BatteryParameters(\n        device_id=\"battery1\",\n        capacity_wh=8000,\n    ),");
    assert!(!reference.contains("battery=None"), "{reference}");
    let model = read(&out, "src/fern/types/battery_parameters.py");
    assert_holds(&model, "    device_id: str");
    assert_holds(&model, "    capacity_wh: int");
    // The array parameter's scalar example is not an array: no argument.
    assert_holds(
        &client,
        "        client.list_monitors(\n            limit=50,\n        )",
    );
    assert!(!client.contains("custom_field=\"environment"), "{client}");
    assert!(!reference.contains("custom_field="), "{reference}");
    // The schemaless vendor response leaves the importer's one item.
    assert_holds(&client, "            actions=[Action_Click()],\n");
    assert_holds(&reference, "    actions=[\n        Action_Click()\n    ],");
    // Every keyword is a parameter of its method.
    let signature = |name: &str| {
        let start = client.find(&format!("    def {name}(")).expect("method");
        declared_names(&client[start..start + client[start..].find(") ->").expect("end")])
    };
    let call = &client[client.find("        client.optimize(").expect("call")..];
    assert_keywords_bind(
        &call[..call.find("\n        )").expect("end")],
        12,
        &signature("optimize"),
    );
    assert!(signature("list_monitors").contains(&"limit".to_string()));
    assert!(signature("run_steps").contains(&"actions".to_string()));
}

/// An optional field the example gives a discriminated union's variant whose
/// fields the narrowing drops (Sonic's `analyticsEvent`) is that variant,
/// constructed bare, in every writer.
const EXAMPLE_VARIANT_FIELD: &str = "\
openapi: 3.0.3
info: {title: Plays, version: \"1\"}
paths:
  /report:
    post:
      operationId: report
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Report'}
            example:
              events:
                - userId: \"123\"
                  event: {type: previewed, trackId: abc}
      responses:
        '204': {description: ok}
components:
  schemas:
    Report:
      type: object
      required: [events]
      properties:
        events:
          type: array
          items: {$ref: '#/components/schemas/ReportEvent'}
    ReportEvent:
      type: object
      required: [userId]
      properties:
        userId: {type: string}
        event: {$ref: '#/components/schemas/Event'}
    Event:
      type: object
      oneOf:
        - $ref: '#/components/schemas/Previewed'
        - $ref: '#/components/schemas/Downloaded'
    Previewed:
      type: object
      properties:
        trackId: {type: string}
        type: {type: string, enum: [previewed]}
    Downloaded:
      type: object
      properties:
        format: {type: string}
        type: {type: string, enum: [downloaded]}
";

#[test]
fn an_example_variant_with_no_fields_left_is_still_passed() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), EXAMPLE_VARIANT_FIELD, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(
        &client,
        "                ReportEvent(
                    user_id=\"123\",
                    event=Event_Previewed(),
                )",
    );
    assert_holds(
        &client,
        "        from fern import Event_Previewed, FernApi, ReportEvent\n",
    );
    let reference = read(&out, "reference.md");
    assert_holds(&reference, "            event=Event_Previewed(),\n");
    assert_holds(
        &reference,
        "from fern import FernApi, ReportEvent, Event_Previewed\n",
    );
    // Every field of the variant is optional, so the bare constructor is valid.
    let event = read(&out, "src/fern/types/event.py");
    let variant = &event[event.find("class Event_Previewed").expect("variant")..];
    let variant = &variant[..variant.find("if IS_PYDANTIC_V2").expect("end")];
    assert_holds(
        variant,
        "    type: typing.Literal[\"previewed\"] = \"previewed\"",
    );
    assert_holds(
        variant,
        "typing.Optional[str], FieldMetadata(alias=\"trackId\")",
    );
}

/// A free-form body's example spelling a whole number with a fraction (Open
/// Wearables' sync body, `altitudeM: 142.0`): the certified pair passes it as
/// the integer, the same JSON number, and keeps a fractional one as written.
const FREE_FORM_WHOLE_NUMBER: &str = r#"{"openapi": "3.1.0", "info": {"title": "Sync", "version": "1"},
 "paths": {"/sync": {"post": {"operationId": "sync_samples",
   "requestBody": {"required": true, "content": {"application/json": {
     "schema": {"type": "object", "additionalProperties": true},
     "example": {"samples": [{"altitudeM": 142.0, "speed": 1.5}]}}}},
   "responses": {"204": {"description": "ok"}}}}}}
"#;

#[test]
fn a_free_form_example_s_whole_number_is_written_without_a_fraction() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), FREE_FORM_WHOLE_NUMBER, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(
        &client,
        "            request={\"samples\": [{\"altitudeM\": 142, \"speed\": 1.5}]},\n",
    );
    let reference = read(&out, "reference.md");
    assert_holds(
        &reference,
        "        \"samples\": [{\"altitudeM\": 142, \"speed\": 1.5}]\n",
    );
    // The body is `Dict[str, typing.Any]`, which any JSON object satisfies.
    assert_holds(&client, "request: typing.Dict[str, typing.Any]");
}

/// A body requiring a typeless property leaves Fern's importer no example, and
/// its IR fallback writes the call (EvalOps' `add_evaluation_case`): each
/// top-level string the body bounds is sized by its lengths, each bounded
/// integer is its `maximum`, and a string path parameter keeps its name.
const FALLBACK_BOUNDED_FIELDS: &str = r##"{"openapi": "3.1.0", "info": {"title": "Evals", "version": "1"},
 "paths": {"/datasets/{dataset_id}/cases": {"post": {"operationId": "add_case",
   "parameters": [{"name": "dataset_id", "in": "path", "required": true,
     "schema": {"type": "string", "minLength": 1, "maxLength": 64}}],
   "requestBody": {"required": true, "content": {"application/json": {
     "schema": {"$ref": "#/components/schemas/CaseCreate"}}}},
   "responses": {"204": {"description": "ok"}}}}},
 "components": {"schemas": {"CaseCreate": {"type": "object",
   "required": ["case_key", "evaluator_key", "input_version", "input_json"],
   "properties": {
     "case_key": {"type": "string", "minLength": 1, "maxLength": 128, "examples": ["place_1"]},
     "evaluator_key": {"type": "string", "minLength": 4, "maxLength": 128},
     "input_version": {"type": "integer", "minimum": 1, "maximum": 2147483647},
     "input_json": {"title": "Input"}}}}}}
"##;

#[test]
fn the_fallback_sizes_bounded_body_fields_and_names_a_string_path_parameter() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), FALLBACK_BOUNDED_FIELDS, "python-enums");
    let client = read(&out, "src/fern/client.py");
    let reference = read(&out, "reference.md");
    for (text, indent) in [(&client, 12), (&reference, 4)] {
        let pad = " ".repeat(indent);
        for line in [
            "dataset_id=\"dataset_id\",",
            "case_key=\"x\",",
            "evaluator_key=\"buzz\",",
            "input_version=2147483647,",
        ] {
            assert_holds(text, &format!("{pad}{line}\n"));
        }
    }
    // Each value meets its bounds: "x" and "buzz" are within 1..=128 and
    // 4..=128 code points, 2147483647 within 1..=2147483647, and "dataset_id"
    // within 1..=64; every keyword is a parameter of `add_case`.
    let call = &client[client.find("        client.add_case(").expect("call")..];
    let call = &call[..call.find("\n        )\n").expect("the call closes")];
    assert_keywords_bind(
        call,
        12,
        &declared_names(&client[client.find("def add_case").expect("def")..]),
    );
}

/// A typeless property of a body whose schema declares an object example takes
/// the value that example gives it (yeti's `NewUserRequest`), where it used to
/// take the `{"key": "value"}` placeholder.
const TYPELESS_SCHEMA_EXAMPLE: &str = r##"{"openapi": "3.1.0", "info": {"title": "Users", "version": "1"},
 "paths": {"/users": {"post": {"operationId": "new_user",
   "requestBody": {"required": true, "content": {"application/json": {
     "schema": {"$ref": "#/components/schemas/NewUserRequest"}}}},
   "responses": {"204": {"description": "ok"}}}}},
 "components": {"schemas": {"NewUserRequest": {"additionalProperties": {},
   "example": {"password": "password", "admin": true, "username": "username", "page": 6},
   "properties": {"username": {"title": "Username"}, "password": {"title": "Password"},
     "admin": {"title": "Admin"}, "page": {"default": 0, "title": "Page"}},
   "required": ["admin", "password", "username"]}}}}
"##;

#[test]
fn a_typeless_property_takes_its_body_schema_example_value() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), TYPELESS_SCHEMA_EXAMPLE, "python-enums");
    let client = read(&out, "src/fern/client.py");
    let reference = read(&out, "reference.md");
    for (text, pad) in [(&client, "            "), (&reference, "    ")] {
        for line in [
            "username=\"username\",",
            "password=\"password\",",
            "admin=True,",
            "page=6,",
        ] {
            assert_holds(text, &format!("{pad}{line}\n"));
        }
        assert!(!text.contains("{\"key\": \"value\"}"), "{text}");
    }
    // Each property is `typing.Any`, which admits the example's values.
    assert_holds(&client, "        username: typing.Any,\n");
    assert_holds(
        &client,
        "        page: typing.Optional[typing.Any] = OMIT,\n",
    );
    let call = &client[client.find("        client.new_user(").expect("call")..];
    let call = &call[..call.find("\n        )\n").expect("the call closes")];
    assert_keywords_bind(
        call,
        12,
        &declared_names(&client[client.find("def new_user").expect("def")..]),
    );
}

/// Yeti's `NewObservableRequest` and `GraphSearchRequest`: typeless list
/// properties (`items: {}`, no `type`) and properties typed by an alias of
/// typeless members (`Hops`: `anyOf: [{}, {}]`), each worked from the body
/// schema's example. The certified pair passes the example's values, and its
/// Markdown keeps each typeless list on one line where it spreads a typed
/// list's items.
const TYPELESS_LISTS_AND_ALIASES: &str = r##"{"openapi": "3.1.0", "info": {"title": "Observables", "version": "1"},
 "paths": {"/observables": {"post": {"operationId": "new_observable",
   "requestBody": {"required": true, "content": {"application/json": {
     "schema": {"$ref": "#/components/schemas/NewObservableRequest"}}}},
   "responses": {"204": {"description": "ok"}}}}},
 "components": {"schemas": {"NewObservableRequest": {"additionalProperties": {},
   "example": {"value": "value", "tags": ["tags", "tags", "tags"], "sorting": [["", ""], ["", ""]],
     "hops": 0, "name": "Name", "labels": ["a", "b"]},
   "properties": {"tags": {"default": [], "items": {}, "maxItems": 50, "title": "Tags"},
     "value": {"title": "Value"},
     "sorting": {"default": [], "items": {"items": {}, "maxItems": 2, "minItems": 2}, "title": "Sorting"},
     "hops": {"$ref": "#/components/schemas/Hops"}, "name": {"$ref": "#/components/schemas/Name"},
     "labels": {"type": "array", "items": {"type": "string"}}},
   "required": ["value"]},
  "Hops": {"anyOf": [{}, {}], "title": "Hops"},
  "Name": {"anyOf": [{}, {}], "title": "Name"}}}}
"##;

#[test]
fn typeless_lists_and_typeless_aliases_take_the_body_example_and_stay_flat() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), TYPELESS_LISTS_AND_ALIASES, "python-enums");
    let client = read(&out, "src/fern/client.py");
    let reference = read(&out, "reference.md");
    for (text, pad) in [(&client, "            "), (&reference, "    ")] {
        for line in [
            "tags=[\"tags\", \"tags\", \"tags\"],",
            "sorting=[[\"\", \"\"], [\"\", \"\"]],",
            "hops=0,",
            "name=\"Name\",",
        ] {
            assert_holds(text, &format!("{pad}{line}\n"));
        }
        assert!(!text.contains("{\"key\": \"value\"}"), "{text}");
    }
    // A typed list's items are still spread one per line in the Markdown.
    assert_holds(
        &reference,
        "    labels=[\n        \"a\",\n        \"b\"\n    ],\n",
    );
}

/// A discriminated union's variant built from its schema-level example, which
/// gives a date-time field and a map of date-times the OpenAPI-generator
/// sentinel `2000-01-23T04:56:07` (a ThreatQ-style observable): the certified
/// pair writes its date-time placeholder for each, as it does for an object
/// body's field.
const SENTINEL_VARIANT: &str = "\
openapi: 3.1.0
info: {title: Observables, version: \"1\"}
paths:
  /observables:
    post:
      operationId: new_observable
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/NewObservable'}
      responses:
        '204': {description: ok}
components:
  schemas:
    NewObservable:
      type: object
      required: [observable]
      properties:
        observable:
          oneOf:
            - $ref: '#/components/schemas/Cidr'
            - $ref: '#/components/schemas/Url'
          discriminator:
            propertyName: type
            mapping:
              cidr: '#/components/schemas/Cidr'
              url: '#/components/schemas/Url'
    Cidr:
      type: object
      required: [type, value, created]
      properties:
        type: {type: string, enum: [cidr]}
        value: {type: string}
        created: {type: string, format: date-time}
        last_analysis:
          type: object
          additionalProperties: {type: string, format: date-time}
      example:
        type: cidr
        value: 10.0.0.0/8
        created: 2000-01-23T04:56:07.000+00:00
        last_analysis:
          key: 2000-01-23T04:56:07.000+00:00
    Url:
      type: object
      required: [type, value]
      properties:
        type: {type: string, enum: [url]}
        value: {type: string}
";

#[test]
fn a_variant_s_sentinel_date_times_take_the_placeholder() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SENTINEL_VARIANT, "python-enums");
    for path in ["reference.md", "src/fern/client.py"] {
        let text = read(&out, path);
        assert!(!text.contains("2000-01-23"), "{path}: {text}");
        assert!(text.contains("2024-01-15"), "{path}: {text}");
    }
    let reference = read(&out, "reference.md");
    assert_holds(
        &reference,
        "        last_analysis={\n            \"key\": datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\")\n        },",
    );
    // The declared value beside them stays.
    assert_holds(&reference, "        value=\"10.0.0.0/8\",");
}

/// A shared `requestBodies` entry whose schema `$ref`s a free-form map
/// component and whose media type declares the request (witness
/// 9521065c320b's `JSON` body).
const SHARED_FREE_FORM_BODY: &str = "\
openapi: 3.0.3
info: {title: Panel, version: \"1\"}
paths:
  /config:
    put:
      operationId: save_config
      requestBody: {$ref: '#/components/requestBodies/JSON'}
      responses:
        '200': {description: ok}
components:
  requestBodies:
    JSON:
      required: false
      description: Generic JSON request body.
      content:
        application/json:
          schema: {$ref: '#/components/schemas/Object'}
          example: {name: example, status: active, settings: {}}
  schemas:
    Object:
      type: object
      additionalProperties: true
";

#[test]
fn a_shared_free_form_body_s_declared_example_is_the_request() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SHARED_FREE_FORM_BODY, "python-enums");
    let client = read(&out, "src/fern/client.py");
    assert_holds(
        &client,
        "request={\"name\": \"example\", \"status\": \"active\", \"settings\": {}},",
    );
    for path in ["reference.md", "README.md", "src/fern/client.py"] {
        let text = read(&out, path);
        assert!(!text.contains("\"key\": \"value\""), "{path}: {text}");
    }
}

/// A path-item parameter whose example holds a `/`, shared by a body-less
/// read and a `text/plain` write naming its body's examples (witness
/// 04fd537b9e81's `/fs/{path}`).
const SLASHED_PATH_EXAMPLE: &str = "\
openapi: 3.0.3
info: {title: Sim, version: \"1\"}
paths:
  /fs/{path}:
    parameters:
      - name: path
        in: path
        required: true
        schema: {type: string}
        example: vessels/active/altitude/radar
    get:
      tags: [fields]
      operationId: readField
      responses:
        '200':
          description: The value.
          content:
            text/plain:
              schema: {type: string}
    post:
      tags: [fields]
      operationId: writeField
      requestBody:
        required: true
        content:
          text/plain:
            schema: {type: string}
            examples:
              fraction: {summary: A fraction, value: '0.8'}
              flag: {summary: A flag, value: '1'}
      responses:
        '200': {description: Written.}
";

#[test]
fn a_declined_write_naming_body_examples_passes_its_slashed_path_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SLASHED_PATH_EXAMPLE, "python-enums");
    let client = read(&out, "src/fern/fields/client.py");
    assert_holds(
        &client,
        "        client.fields.write_field(\n            path=\"vessels/active/altitude/radar\",\n        )",
    );
    // The body-less read on the same parameter still takes the name.
    assert_holds(
        &client,
        "        client.fields.read_field(\n            path=\"path\",\n        )",
    );
}

/// A multipart part naming a component that declares its own example, beside
/// a media example giving the part another value (witness 2af57889ca35's
/// `UPLOADCARE_PUB_KEY`).
const MULTIPART_COMPONENT_EXAMPLE: &str = "\
openapi: 3.0.3
info: {title: Up, version: \"1\"}
paths:
  /start:
    post:
      tags: [upload]
      operationId: start
      requestBody: {$ref: '#/components/requestBodies/Start'}
      responses:
        '200': {description: ok}
components:
  requestBodies:
    Start:
      content:
        multipart/form-data:
          schema:
            type: object
            required: [PUB_KEY, filename]
            properties:
              PUB_KEY: {$ref: '#/components/schemas/Key'}
              filename: {type: string, example: myfile.mp4}
          example: {PUB_KEY: YOUR_PUBLIC_KEY, filename: other.mp4}
  schemas:
    Key: {type: string, example: caa9d29da887ee88ffe6}
";

#[test]
fn a_multipart_part_s_component_example_outranks_the_media_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MULTIPART_COMPONENT_EXAMPLE, "python-enums");
    for path in ["reference.md", "src/fern/upload/client.py"] {
        let text = read(&out, path);
        assert!(
            text.contains("pub_key=\"caa9d29da887ee88ffe6\","),
            "{path}: {text}"
        );
        assert!(!text.contains("YOUR_PUBLIC_KEY"), "{path}: {text}");
        // The media example still gives the inline part its value.
        assert!(text.contains("filename=\"other.mp4\","), "{path}: {text}");
    }
}

/// An optional query parameter typed by a nullable pair whose one scalar
/// member declares an `examples` array (witness a4fdbfae9311's `start_date`).
const NULLABLE_PAIR_QUERY_EXAMPLE: &str = "\
openapi: 3.1.0
info: {title: W, version: \"1\"}
paths:
  /users/{user_id}/summary:
    get:
      tags: [summaries]
      operationId: get_summary
      parameters:
        - {name: user_id, in: path, required: true, schema: {type: string, format: uuid}}
        - name: start_date
          in: query
          required: false
          schema:
            anyOf:
              - {type: string, format: date-time, examples: ['2023-11-07T05:31:56Z', '2023-11-07']}
              - {type: 'null'}
            title: Start Date
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {a: {type: string}}}
";

#[test]
fn a_nullable_pair_query_parameter_passes_its_member_s_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), NULLABLE_PAIR_QUERY_EXAMPLE, "python-enums");
    assert_holds(
        &read(&out, "reference.md"),
        "    start_date=datetime.datetime.fromisoformat(\"2023-11-07T05:31:56+00:00\"),",
    );
    let client = read(&out, "src/fern/summaries/client.py");
    assert!(
        client.contains("start_date=datetime.datetime.fromisoformat("),
        "{client}"
    );
}

/// A field naming a property-less object component that declares its own
/// example (witness 9bc850753fcf's `PolicyDesiredState.content`, a `$ref` to
/// `PolicyData`).
const FREE_FORM_COMPONENT_FIELD_EXAMPLE: &str = "\
openapi: 3.0.3
info: {title: Ctl, version: \"1\"}
paths:
  /policies:
    post:
      tags: [policies]
      operationId: create
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Policy'}
      responses:
        '200': {description: ok}
components:
  schemas:
    Policy:
      type: object
      required: [desiredState]
      properties:
        desiredState: {$ref: '#/components/schemas/PolicyDesiredState'}
    PolicyDesiredState:
      type: object
      required: [content]
      properties:
        content: {type: object, $ref: '#/components/schemas/PolicyData'}
    PolicyData:
      type: object
      description: Contains the policy to upload.
      example: {policy: {name: mynappolicy, enforcementMode: blocking}}
";

#[test]
fn a_free_form_component_field_passes_its_declared_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(
        dir.path(),
        FREE_FORM_COMPONENT_FIELD_EXAMPLE,
        "python-enums",
    );
    for path in ["reference.md", "src/fern/policies/client.py"] {
        let text = read(&out, path);
        assert!(text.contains("\"mynappolicy\""), "{path}: {text}");
        assert!(!text.contains("\"key\": \"value\""), "{path}: {text}");
    }
}

/// A multipart upload of a braced-name file list whose media names its parts
/// in an object example, beside one whose example is an HTTP transcript
/// (witness 2af57889ca35's `baseUpload`; microcks' `uploadArtifact`).
const MULTIPART_OBJECT_EXAMPLE_UPLOAD: &str = "\
openapi: 3.0.3
info: {title: Up, version: \"1\"}
paths:
  /base:
    post:
      tags: [upload]
      operationId: baseUpload
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: ['{filename}', PUB_KEY]
              properties:
                PUB_KEY: {type: string}
                '{filename}':
                  type: array
                  items: {type: string, format: binary}
            examples:
              one-file:
                value: {PUB_KEY: demo, my_file.jpg: '@my_file.jpg'}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {file: {type: string}}}
  /artifact:
    post:
      tags: [upload]
      operationId: uploadArtifact
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [file]
              properties:
                file: {type: string, format: binary}
            examples:
              transcript:
                value: \"POST /artifact HTTP/1.1\\nHost: example\\n\"
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {file: {type: string}}}
";

#[test]
fn a_multipart_object_example_keeps_its_worked_call_and_a_transcript_drops_it() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MULTIPART_OBJECT_EXAMPLE_UPLOAD, "python-enums");
    let reference = read(&out, "reference.md");
    assert_holds(
        &reference,
        "client.upload.base_upload(\n    filename=[\"example_{filename}\"],\n    pub_key=\"demo\",\n)",
    );
    assert!(
        reference.contains("client.upload.artifact(...)"),
        "{reference}"
    );
}

/// A body typed by a map of free-form objects (witness 72b30bc63c9e's
/// `SignalKMetadataMap`).
const MAP_OF_FREE_FORM_OBJECTS: &str = "\
openapi: 3.0.3
info: {title: Sk, version: \"1\"}
paths:
  /meta:
    post:
      operationId: registerMeta
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/MetaMap'}
      responses:
        '200': {description: ok}
components:
  schemas:
    MetaMap:
      type: object
      additionalProperties:
        type: object
        additionalProperties: true
";

#[test]
fn the_readme_spreads_a_map_s_free_form_value_as_the_reference_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MAP_OF_FREE_FORM_OBJECTS, "python-enums");
    let spread =
        "    request={\n        \"key\": {\n            \"key\": \"value\"\n        }\n    },";
    assert_holds(&read(&out, "README.md"), spread);
    assert_holds(&read(&out, "reference.md"), spread);
    // The docstrings keep it on one line.
    assert_holds(
        &read(&out, "src/fern/client.py"),
        "            request={\"key\": {\"key\": \"value\"}},",
    );
}

sdk_env_full_schema!("gap_ledger_example_causes.rs";
    an_optional_enum_tag_trails_the_docstring_call_and_is_left_out_of_the_reference,
    an_inherited_literal_tag_is_passed_in_the_docstring_only,
    the_fallback_builds_untyped_items_and_keys_a_free_form_map_by_its_name,
    a_required_property_the_example_omits_takes_its_own_declared_example,
    a_nullable_body_model_passes_the_enum_member_its_example_names,
    imported_examples_build_a_nullable_model_drop_a_scalar_array_example_and_keep_one_item,
    an_example_variant_with_no_fields_left_is_still_passed,
    a_free_form_example_s_whole_number_is_written_without_a_fraction,
    the_fallback_sizes_bounded_body_fields_and_names_a_string_path_parameter,
    a_typeless_property_takes_its_body_schema_example_value,
    typeless_lists_and_typeless_aliases_take_the_body_example_and_stay_flat,
    a_variant_s_sentinel_date_times_take_the_placeholder,
    a_shared_free_form_body_s_declared_example_is_the_request,
    a_declined_write_naming_body_examples_passes_its_slashed_path_example,
    a_multipart_part_s_component_example_outranks_the_media_example,
    a_nullable_pair_query_parameter_passes_its_member_s_example,
    a_free_form_component_field_passes_its_declared_example,
    a_multipart_object_example_keeps_its_worked_call_and_a_transcript_drops_it,
    the_readme_spreads_a_map_s_free_form_value_as_the_reference_does,
);
