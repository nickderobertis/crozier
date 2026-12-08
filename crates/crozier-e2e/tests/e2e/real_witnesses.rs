//! The registered real specifications that prove parity shapes with no
//! hand-written fixture of their own.
//!
//! Each witness's golden is byte-compared whole by its corpus test; this holds
//! the claim that the golden is a proof of the shape: the committed source
//! still declares the shape's whole trigger, and the golden still carries the
//! output the shape is about. The witnesses and the search that found them are
//! `docs/openapi-surface/witness-search-prove-matches/README.md`'s.

use super::{corpus_spec, fixture_dir};

/// One witness: the shape, the registered corpus, what its source declares and
/// what its golden says.
struct Witness {
    shape: &'static str,
    corpus: &'static str,
    /// The source's trigger, read off the parsed document; `Err` names what is
    /// missing.
    declares: fn(&serde_json::Value) -> Result<(), String>,
    /// `(golden-relative file, text it must contain, text it must not)`.
    golden: &'static [(
        &'static str,
        &'static [&'static str],
        &'static [&'static str],
    )],
}

fn at<'a>(value: &'a serde_json::Value, pointer: &str) -> Result<&'a serde_json::Value, String> {
    value
        .pointer(pointer)
        .ok_or_else(|| format!("declares nothing at {pointer}"))
}

fn expect(holds: bool, what: &str) -> Result<(), String> {
    if holds {
        Ok(())
    } else {
        Err(what.to_string())
    }
}

fn not_required(schema: &serde_json::Value, name: &str) -> bool {
    !schema["required"]
        .as_array()
        .is_some_and(|required| required.iter().any(|entry| entry == name))
}

const WITNESSES: &[Witness] = &[
    Witness {
        shape: "dotted-mapping-key-variant-class-name",
        corpus: "truefoundry-trueforge",
        declares: |doc| {
            let union = at(doc, "/components/schemas/ActionRequiredEvent")?;
            expect(union["oneOf"].is_array(), "ActionRequiredEvent is a oneOf")?;
            expect(
                union["discriminator"]["mapping"]["mcp.auth_required"]
                    == "#/components/schemas/MCPAuthRequiredEvent",
                "the dotted mapping key mcp.auth_required names MCPAuthRequiredEvent",
            )
        },
        golden: &[(
            "src/fern/types/action_required_event.py",
            &[
                "class ActionRequiredEvent_McpAuthRequired(UniversalBaseModel):",
                "type: typing.Literal[\"mcp.auth_required\"] = \"mcp.auth_required\"",
            ],
            &["ActionRequiredEvent_McpAuthRequiredEvent"],
        )],
    },
    Witness {
        shape: "literal-enum-description-omitted",
        corpus: "groupe-psa",
        declares: |doc| {
            let schema = at(doc, "/components/schemas/ChargingStatusEnum")?;
            expect(
                schema["type"] == "string"
                    && schema["enum"].is_array()
                    && schema["description"] == "status of charging system.",
                "ChargingStatusEnum is a described string enum",
            )
        },
        golden: &[(
            "expected-literals/src/fern/types/charging_status_enum.py",
            &["ChargingStatusEnum = typing.Union[\n    typing.Literal[\"Disconnected\", \"InProgress\", \"Failure\", \"Stopped\", \"Finished\"], typing.Any\n]"],
            &["status of charging system."],
        ), (
            "expected/src/fern/types/charging_status_enum.py",
            &["class ChargingStatusEnum(enum.StrEnum):\n    \"\"\"\n    status of charging system.\n    \"\"\""],
            &[],
        )],
    },
    Witness {
        shape: "multipart-single-value-enum-part-kept-optional",
        corpus: "mermade-openapi-converter",
        declares: |doc| {
            let schema = at(
                doc,
                "/paths/~1convert/post/requestBody/content/multipart~1form-data/schema",
            )?;
            let part = &schema["properties"]["validate"];
            expect(
                part["type"] == "string"
                    && part["enum"].as_array().is_some_and(|values| values.len() == 1)
                    && not_required(schema, "validate"),
                "`validate` is an optional one-value string enum part",
            )
        },
        golden: &[(
            "src/fern/conversion/client.py",
            &["        validate: typing.Optional[ConvertRequestValidate] = OMIT,\n"],
            &[],
        )],
    },
    Witness {
        shape: "open-object-body-example-extra-keys-dropped",
        corpus: "mockserver",
        declares: |doc| {
            let media = at(
                doc,
                "/paths/~1mockserver~1oidc/put/requestBody/content/application~1json",
            )?;
            let properties = media["schema"]["properties"]
                .as_object()
                .ok_or("the body declares no properties")?;
            expect(
                media["schema"]["additionalProperties"] == true,
                "the body is open (additionalProperties: true)",
            )?;
            expect(
                media["example"]["subject"].is_string() && !properties.contains_key("subject"),
                "the example's `subject` is outside the body's properties",
            )
        },
        golden: &[(
            "src/fern/oidc/client.py",
            &["client.oidc.mock_oidc_provider(\n            issuer=\"http://localhost:1080\",\n            client_id=\"my-app\",\n            scopes=[\"openid\", \"profile\", \"email\"],\n            token_expiry_seconds=7200,\n        )"],
            &["subject=", "audience="],
        )],
    },
    Witness {
        shape: "required-and-nullable-property-defaults-none",
        corpus: "apideck.com-crm",
        declares: |doc| {
            expect(
                doc["openapi"].as_str().is_some_and(|v| v.starts_with("3.0")),
                "the document is OpenAPI 3.0",
            )?;
            let lead = at(doc, "/components/schemas/Lead")?;
            expect(
                !not_required(lead, "company_name")
                    && lead["properties"]["company_name"]["nullable"] == true,
                "Lead.company_name is required and nullable: true",
            )
        },
        golden: &[(
            "src/fern/types/lead.py",
            &["    company_name: typing.Optional[str] = None\n"],
            &[],
        )],
    },
    Witness {
        shape: "snake-case-component-name-pascal-class",
        corpus: "paloalto-remote-networks",
        declares: |doc| {
            expect(
                at(doc, "/components/schemas/generic_error")?["type"] == "object",
                "generic_error is an object component",
            )
        },
        golden: &[(
            "src/fern/types/generic_error.py",
            &["class GenericError(UniversalBaseModel):"],
            &[],
        )],
    },
    Witness {
        shape: "variant-optional-const-discriminant-merged",
        corpus: "letta",
        declares: |doc| {
            let union = at(doc, "/components/schemas/LettaStreamingResponse")?;
            expect(
                union["discriminator"]["propertyName"] == "message_type",
                "LettaStreamingResponse is discriminated on message_type",
            )?;
            let variant = at(doc, "/components/schemas/SystemMessage")?;
            expect(
                variant["properties"]["message_type"]["const"] == "system_message"
                    && not_required(variant, "message_type"),
                "SystemMessage declares message_type as an optional const",
            )
        },
        golden: &[(
            "src/fern/types/letta_streaming_response.py",
            &["class LettaStreamingResponse_SystemMessage(UniversalBaseModel):\n    \"\"\"\n    Streaming response type for Server-Sent Events (SSE) endpoints.\n    Each event in the stream will be one of these types.\n    \"\"\"\n\n    message_type: typing.Literal[\"system_message\"] = \"system_message\"\n    id: str\n"],
            &[],
        )],
    },
];

/// The witnesses `docs/openapi-surface/witness-search-examples-docs/README.md`
/// records.
const EXAMPLES_DOCS_WITNESSES: &[Witness] = &[
    Witness {
        shape: "description-comment-close-not-split",
        corpus: "googleapis-speech-v2beta1",
        declares: |doc| {
            let description = at(doc, "/paths/~1v2beta1~1{name}~1operations/get/description")?;
            expect(
                description
                    .as_str()
                    .is_some_and(|text| text.contains("`users/*/operations`")),
                "the operation listing's description names `users/*/operations`",
            )
        },
        golden: &[
            (
                "src/fern/projects/client.py",
                &["such as `users/* /operations`"],
                &["`users/*/operations`"],
            ),
            (
                "src/fern/projects/raw_client.py",
                &["such as `users/* /operations`"],
                &["`users/*/operations`"],
            ),
            (
                "reference.md",
                &["such as `users/* /operations`"],
                &["`users/*/operations`"],
            ),
        ],
    },
    Witness {
        shape: "readme-omitted-without-demonstrable-endpoint",
        corpus: "googleapis-youtubeanalytics-v1",
        declares: |doc| {
            expect(
                at(doc, "/paths")?
                    .as_object()
                    .is_some_and(serde_json::Map::is_empty),
                "the document declares no operation",
            )
        },
        golden: &[
            ("expected/README.md", &[], &["client."]),
            ("expected-flat/client.py", &["class FernApi:"], &[]),
        ],
    },
];

/// The registered witnesses the fixture-only `schemas` search found for rows a
/// hand-written fixture alone proved before:
/// `docs/openapi-surface/witness-search-fixture-only-schemas/README.md`.
const SCHEMAS_FIXTURE_ONLY_WITNESSES: &[Witness] = &[
    Witness {
        shape: "described-ref-oneof-alias-without-docstring",
        corpus: "ecommerce-ai-skills-runtime",
        declares: |doc| {
            let union = at(doc, "/components/schemas/ProviderSmokeRequest")?;
            expect(
                union["description"].as_str().is_some_and(|text| text.starts_with("Strict provider-target union."))
                    && union["oneOf"].as_array().is_some_and(|members| {
                        members.len() == 2 && members.iter().all(|member| member["$ref"].is_string())
                    })
                    && union.get("discriminator").is_none(),
                "ProviderSmokeRequest is a described, undiscriminated oneOf of two $refs",
            )
        },
        golden: &[(
            "src/fern/types/provider_smoke_request.py",
            &["ProviderSmokeRequest = typing.Union[OpenAiProviderSmokeRequest, MarketplaceProviderSmokeRequest]\n"],
            &["Strict provider-target union", "\"\"\""],
        )],
    },
    Witness {
        shape: "described-ref-oneof-alias-without-docstring",
        corpus: "tamoss",
        declares: |doc| {
            let union = at(doc, "/components/schemas/Flow")?;
            expect(
                union["description"] == "Describes a Flow" && union["oneOf"].is_array(),
                "Flow is a described oneOf",
            )
        },
        golden: &[(
            "src/fern/types/flow.py",
            &["Flow = typing.Union[FlowVideo, FlowAudio, FlowImage, FlowData, FlowMulti]\n"],
            &["Describes a Flow"],
        )],
    },
    Witness {
        shape: "variant-own-fields-before-allof-parent-fields",
        corpus: "ingef-conquery",
        declares: |doc| {
            let variant = at(doc, "/components/schemas/FilterValueInteger")?;
            expect(
                variant["properties"]["value"].is_object()
                    && variant["allOf"][0]["$ref"] == "#/components/schemas/FilterValueBase",
                "FilterValueInteger declares value and extends FilterValueBase",
            )?;
            expect(
                at(doc, "/components/schemas/FilterValueBase/properties/filter")?.is_object(),
                "FilterValueBase declares filter",
            )
        },
        golden: &[(
            "src/fern/types/filter_value.py",
            &["    type: typing.Literal[\"INTEGER\"] = \"INTEGER\"\n    value: typing.Optional[int] = None\n    filter: typing.Optional[FilterId] = None\n"],
            &[],
        )],
    },
    Witness {
        shape: "anyof-array-variant-inline-enum-item",
        corpus: "langchain-agent-server",
        declares: |doc| {
            let members = at(doc, "/components/schemas/RunCreateStateful/properties/stream_mode/anyOf")?;
            expect(
                members[0]["type"] == "array"
                    && members[0]["items"]["enum"].is_array()
                    && members[1]["enum"].is_array(),
                "stream_mode is an anyOf of an inline-enum array and an inline enum",
            )
        },
        golden: &[(
            "src/fern/types/run_create_stateful_stream_mode.py",
            &["RunCreateStatefulStreamModeZeroItem", "RunCreateStatefulStreamModeOne"],
            &[],
        )],
    },
    Witness {
        shape: "enum-visit-kwargs-parameter",
        corpus: "langchain-agent-server",
        declares: |doc| {
            let items = at(doc, "/paths/~1threads~1{thread_id}~1runs/get/parameters/4/schema/items/enum")?;
            expect(
                items.as_array().is_some_and(|values| values.iter().any(|value| value == "kwargs")),
                "the runs select enum holds kwargs",
            )
        },
        golden: &[(
            "src/fern/thread_runs/types/list_runs_http_threads_thread_id_runs_get_request_select_item.py",
            &["        kwargs_: typing.Callable[[], T_Result],\n", "            return kwargs_()\n"],
            &["        kwargs: typing.Callable"],
        )],
    },
    Witness {
        shape: "cycle-into-cycle",
        corpus: "ingef-conquery",
        declares: |doc| expect(at(doc, "/components/schemas/Concept")?.is_object(), "Concept is declared"),
        golden: &[(
            "src/fern/types/concept.py",
            &["from .concept_tree_child import ConceptTreeChild\n\nupdate_forward_refs(Concept, ConceptTreeChild=ConceptTreeChild)\n"],
            &[],
        )],
    },
    Witness {
        shape: "type-misspelled-scalar",
        corpus: "panoptes",
        declares: |doc| {
            expect(
                at(doc, "/components/schemas/TextFacet/properties/startOpen/type")? == "bool",
                "TextFacet.startOpen is type: bool",
            )
        },
        golden: &[(
            "src/fern/types/text_facet.py",
            &["    start_open: typing_extensions.Annotated[\n        typing.Optional[typing.Any],"],
            &["typing.Optional[bool]"],
        )],
    },
    Witness {
        shape: "empty-description-inline-response-docstring",
        corpus: "stellastra-com",
        declares: |doc| {
            let schema = at(
                doc,
                "/paths/~1post-review/post/responses/200/content/application~1json/schema",
            )?;
            expect(
                schema["type"] == "object" && schema["description"] == "",
                "POST /post-review's 200 schema is an inline object with description: ''",
            )
        },
        golden: &[(
            "src/fern/types/post_post_review_response.py",
            &["class PostPostReviewResponse(UniversalBaseModel):\n    \"\"\" \"\"\"\n"],
            &[],
        )],
    },
    Witness {
        shape: "unread-date-time-example",
        corpus: "netgsm-sms",
        declares: |doc| {
            let start = at(doc, "/components/schemas/ReportRequest/allOf/1/properties/startdate")?;
            expect(
                start["format"] == "date-time" && start["example"] == "dd.MM.yyyy HH:mm:ss",
                "ReportRequest.startdate is a date-time exampled dd.MM.yyyy HH:mm:ss",
            )
        },
        golden: &[(
            "reference.md",
            &["startdate=datetime.datetime.fromisoformat(\"2024-01-15T09:30:00+00:00\"),"],
            &["dd.MM.yyyy"],
        )],
    },
    Witness {
        shape: "format-byte",
        corpus: "contribly-com",
        declares: |doc| {
            let node = at(doc, "/paths/~1media/post/requestBody/content/application~1json/schema")?;
            expect(node["type"] == "string" && node["format"] == "byte", "POST /media takes a format: byte string body")
        },
        golden: &[
            ("src/fern/media/raw_client.py", &["self, *, request: str, request_options"], &[])
        ],
    },
    Witness {
        shape: "component-same-primitive-union",
        corpus: "openapi-generator-oneof-two-primitives",
        declares: |doc| {
            let node = at(doc, "/components/schemas/_myExample_post_request/oneOf")?;
            expect(node.as_array().is_some_and(|members| members.len() == 2 && members.iter().all(|member| member["type"] == "string")), "_myExample_post_request is a oneOf of two strings")
        },
        golden: &[
            ("src/fern/types/my_example_post_request_one.py", &["MyExamplePostRequestOne = str"], &[])
        ],
    },
    Witness {
        shape: "oneof-array-variant-inline-enum-item",
        corpus: "sourcefuse-bpmn-service",
        declares: |doc| {
            let node = at(doc, "/components/schemas/workflows.Filter/properties/fields/oneOf/1/items")?;
            expect(node["type"] == "string" && node["enum"].is_array(), "workflows.Filter.fields' array member has inline string-enum items")
        },
        golden: &[
            ("src/fern/types/workflows_filter_fields.py", &["typing.List[WorkflowsFilterFieldsOneItem]"], &[])
        ],
    },
    Witness {
        shape: "oneof-duplicate-members-collapsed",
        corpus: "readme-api-application-json",
        declares: |doc| {
            let node = at(doc, "/paths/~1anything/post/requestBody/content/application~1json/schema/properties/arr_mix/items/oneOf")?;
            expect(node[0] == node[1], "arr_mix's items repeat a oneOf member")
        },
        golden: &[
            ("src/fern/types/post_anything_request_arr_mix_item.py", &["typing.Union[float, str, PostAnythingRequestArrMixItemArrMixNested]"], &[])
        ],
    },
    Witness {
        shape: "schema-x-tags",
        corpus: "konfig-lucca-organization",
        declares: |doc| {
            let node = at(doc, "/components/schemas/Axis/x-tags")?;
            expect(node.is_array(), "the Axis component carries x-tags")
        },
        golden: &[],
    },
    Witness {
        shape: "combo-oneof-schema-example",
        corpus: "ably-sdk-test-proxy",
        declares: |doc| {
            let node = at(doc, "/components/schemas/FaultTypeDto")?;
            expect(node["example"].is_object() && node["oneOf"].is_array(), "FaultTypeDto carries an example beside a oneOf")
        },
        golden: &[],
    },
    Witness {
        shape: "format-binary",
        corpus: "dipjyotimetia-friday",
        declares: |doc| {
            let node = at(doc, "/components/schemas/Body_test_api_api_v1_testapi_post/properties/spec_upload/anyOf/0")?;
            expect(node["format"] == "binary", "spec_upload is an anyOf of a binary string and null")
        },
        golden: &[
            ("src/fern/api_testing/raw_client.py", &["spec_upload: typing.Optional[core.File] = OMIT"], &[])
        ],
    },
    Witness {
        shape: "nullable-single-allof-ref-component-not-optional",
        corpus: "openapi-generator-allof-extension-parent",
        declares: |doc| {
            let node = at(doc, "/components/schemas/allOfWithSingleItem")?;
            expect(node["nullable"] == true && node["allOf"].as_array().is_some_and(|members| members.len() == 1), "allOfWithSingleItem is a nullable allOf of one $ref")
        },
        golden: &[
            ("src/fern/types/all_of_with_single_item.py", &["AllOfWithSingleItem = typing.Optional[AnotherParent]"], &[])
        ],
    },
    Witness {
        shape: "integer-format-fallback",
        corpus: "trpc-openapi-app-router",
        declares: |doc| {
            let node = at(
                doc,
                "/paths/~1inferredReturns.bigintReturn/get/responses/200/content/application~1json/schema/properties/result/properties/data/properties/amount",
            )?;
            expect(
                node["type"] == "integer" && node["format"] == "bigint",
                "the bigint return's amount is an integer written format: bigint",
            )
        },
        golden: &[
            ("src/fern/inferred_returns/types/inferred_returns_bigint_return_response_result_data.py", &["    amount: int\n"], &[])
        ],
    },
    Witness {
        shape: "allof-single-ref-empty-properties-alias",
        corpus: "azure-databox-management",
        declares: |doc| {
            let node = at(doc, "/components/schemas/HeavyScheduleAvailabilityRequest")?;
            expect(node["properties"].as_object().is_some_and(serde_json::Map::is_empty) && node["allOf"].as_array().is_some_and(|members| members.len() == 1), "HeavyScheduleAvailabilityRequest writes properties: {} beside one allOf $ref")
        },
        golden: &[
            ("src/fern/types/heavy_schedule_availability_request.py", &["HeavyScheduleAvailabilityRequest = ScheduleAvailabilityRequest"], &[])
        ],
    },
    Witness {
        shape: "anyof-array-variant-inline-const-item",
        corpus: "canonical-test-observer",
        declares: |doc| {
            let node = at(doc, "/paths/~1v1~1test-executions/get/parameters/9/schema/anyOf/1/items")?;
            expect(node["const"] == "any", "reviewer_ids' second anyOf member is an array of the const any")
        },
        golden: &[
            ("src/fern/test_executions/types/search_test_executions_v1test_executions_get_request_reviewer_ids.py", &["typing.List[SearchTestExecutionsV1TestExecutionsGetRequestReviewerIdsOneItem]"], &[])
        ],
    },
    Witness {
        shape: "bigint-format-string-typed-str",
        corpus: "psychic-spec-helpers-testapp",
        declares: |doc| {
            let node = at(doc, "/components/schemas/Balloon/properties/id")?;
            expect(node["type"] == "string" && node["format"] == "bigint", "Balloon.id is a format: bigint string")
        },
        golden: &[
            ("src/fern/types/balloon.py", &["    id: str\n"], &[])
        ],
    },
    Witness {
        shape: "union-of-two-enum-refs-alias",
        corpus: "chrome-webstatus-backend",
        declares: |doc| {
            let node = at(doc, "/components/schemas/SubscriptionTriggerResponseValue/oneOf")?;
            expect(node.as_array().is_some_and(|members| members.len() == 2), "SubscriptionTriggerResponseValue is a oneOf of two $refs")
        },
        golden: &[
            ("src/fern/types/subscription_trigger_response_value.py", &["typing.Union[SubscriptionTriggerWritable, EnumUnknown]"], &[])
        ],
    },
    Witness {
        shape: "variant-nullable-value-optional-default-none",
        corpus: "andreychh-coopera",
        declares: |doc| {
            let node = at(doc, "/components/schemas/ActiveInviteLinkState")?;
            expect(node["properties"]["expires_at"]["nullable"] == true && node["required"].as_array().is_some_and(|names| names.iter().any(|name| name == "expires_at")), "ActiveInviteLinkState requires the nullable expires_at")
        },
        golden: &[
            ("src/fern/types/invite_link_state.py", &["expires_at: typing.Optional[dt.datetime] = None"], &[])
        ],
    },
    Witness {
        shape: "ignore-extension-on-property-kept",
        corpus: "nvke-controller",
        declares: |doc| {
            let node = at(doc, "/components/schemas/Cluster/properties/teleportEnabled")?;
            expect(node["x-fern-ignore"] == true, "Cluster.teleportEnabled writes x-fern-ignore: true")
        },
        golden: &[
            ("src/fern/types/cluster.py", &["cni_plugin"], &["teleport_enabled"])
        ],
    },
    Witness {
        shape: "schema-name-builtin-complex",
        corpus: "openapi-generator-model-deprecated",
        declares: |doc| {
            let node = at(doc, "/components/schemas/complex")?;
            expect(node["properties"].is_object(), "a component is named complex")
        },
        golden: &[
            ("src/fern/types/complex_.py", &["class Complex(UniversalBaseModel):"], &[])
        ],
    },
];

fn parse(path: &std::path::Path) -> serde_json::Value {
    let text =
        std::fs::read_to_string(path).unwrap_or_else(|error| panic!("{}: {error}", path.display()));
    if path.extension().is_some_and(|ext| ext == "json") {
        serde_json::from_str(&text).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
    } else {
        crate::yaml::from_str(&text).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
    }
}

/// What keeps `witness` from proving its shape, read off its committed source
/// and golden.
fn witness_failures(witness: &Witness) -> Vec<String> {
    let name = format!("{} ({})", witness.shape, witness.corpus);
    let Some(spec) = corpus_spec(witness.corpus) else {
        return vec![format!("{name}: no committed source")];
    };
    let mut failures = Vec::new();
    if let Err(missing) = (witness.declares)(&parse(&spec)) {
        failures.push(format!(
            "{name}: its source no longer declares the shape: {missing}"
        ));
    }
    for (file, present, absent) in witness.golden {
        let path = if file.starts_with("expected") {
            fixture_dir(witness.corpus).join(file)
        } else {
            fixture_dir(witness.corpus).join("expected").join(file)
        };
        let Ok(text) = std::fs::read_to_string(&path) else {
            failures.push(format!("{name}: its golden has no {file}"));
            continue;
        };
        for needle in *present {
            if !text.contains(needle) {
                failures.push(format!("{name}: {file} no longer carries {needle:?}"));
            }
        }
        for needle in *absent {
            if text.contains(needle) {
                failures.push(format!("{name}: {file} now carries {needle:?}"));
            }
        }
    }
    failures
}

/// Every registered witness still declares its shape's whole trigger, and its
/// golden — which its corpus test compares byte for byte — still carries the
/// output the shape is about.
#[test]
fn prove_matches_real_witnesses_declare_their_shapes() {
    let failures: Vec<String> = WITNESSES.iter().flat_map(witness_failures).collect();
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// The check is not vacuous: a source that stops declaring the trigger, or a
/// golden that stops carrying the output, is reported.
#[test]
fn a_witness_that_stops_declaring_its_shape_fails() {
    let source = Witness {
        declares: |_| Err("the trigger".into()),
        ..WITNESSES[0]
    };
    assert!(witness_failures(&source)
        .iter()
        .any(|failure| failure.contains("no longer declares the shape")),);
    let golden = Witness {
        golden: &[(
            "src/fern/types/action_required_event.py",
            &["class ActionRequiredEvent_NoSuchVariant("],
            &["class ActionRequiredEvent_McpAuthRequired("],
        )],
        ..WITNESSES[0]
    };
    let failures = witness_failures(&golden);
    assert_eq!(2, failures.len(), "{failures:?}");
}

/// Every examples-and-docs witness still declares its shape and carries its
/// output; the flat tree of a document with no operation has no `README.md`,
/// where its packaged tree's is empty.
#[test]
fn examples_docs_real_witnesses_declare_their_shapes() {
    let mut failures: Vec<String> = EXAMPLES_DOCS_WITNESSES
        .iter()
        .flat_map(witness_failures)
        .collect();
    let youtube = fixture_dir("googleapis-youtubeanalytics-v1");
    if youtube.join("expected-flat/README.md").exists() {
        failures.push("googleapis-youtubeanalytics-v1: its flat golden now has a README.md".into());
    }
    if std::fs::read_to_string(youtube.join("expected/README.md"))
        .map_or(true, |text| !text.is_empty())
    {
        failures.push("googleapis-youtubeanalytics-v1: its packaged README.md is not empty".into());
    }
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// Every registered witness the fixture-only `schemas` search found still
/// declares its row's trigger, and its golden — compared whole by its corpus
/// test — still carries the output the row is about.
#[test]
fn schemas_fixture_only_real_witnesses_declare_their_shapes() {
    let failures: Vec<String> = SCHEMAS_FIXTURE_ONLY_WITNESSES
        .iter()
        .flat_map(witness_failures)
        .collect();
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// The witnesses
/// `docs/openapi-surface/witness-search-fixture-only-operations-extensions/README.md`
/// records, each replacing a hand-written fixture.
const FIXTURE_ONLY_WITNESSES: &[Witness] = &[Witness {
    shape: "path-parameters-template-order-31",
    corpus: "formbricks",
    declares: |doc| {
        expect(
            doc["openapi"].as_str().is_some_and(|v| v.starts_with("3.1.")),
            "the document is OpenAPI 3.1",
        )?;
        let item = at(doc, "/paths/~1organizations~1{organizationId}~1teams~1{id}")?;
        expect(
            item.get("parameters").is_none(),
            "the path item declares no path-level parameters",
        )?;
        for method in ["get", "put", "delete"] {
            let names: Vec<&str> = item[method]["parameters"]
                .as_array()
                .map(|list| {
                    list.iter()
                        .filter(|p| p["in"] == "path")
                        .filter_map(|p| p["name"].as_str())
                        .collect()
                })
                .unwrap_or_default();
            expect(
                names == ["id", "organizationId"],
                &format!("{method} declares `id` before `organizationId`"),
            )?;
        }
        Ok(())
    },
    golden: &[
        (
            "src/fern/organizations_api_teams/client.py",
            &[
                "def get_team(\n        self, organization_id: OrganizationId, id: TeamId, *,",
                "def update_team(\n        self,\n        organization_id: OrganizationId,\n        id: TeamId,",
                "def delete_team(\n        self, organization_id: OrganizationId, id: TeamId, *,",
            ],
            &["id: TeamId, organization_id: OrganizationId"],
        ),
        (
            "src/fern/organizations_api_teams/raw_client.py",
            &["def get_team(\n        self, organization_id: OrganizationId, id: TeamId, *,"],
            &["id: TeamId, organization_id: OrganizationId"],
        ),
    ],
},
Witness {
    shape: "header-subset-string-default",
    corpus: "notion-mcp-server",
    declares: |doc| {
        let header = at(doc, "/components/parameters/notionVersion")?;
        expect(
            header["in"] == "header"
                && header["name"] == "Notion-Version"
                && header["schema"]["type"] == "string"
                && header["schema"]["default"] == "2025-09-03",
            "`Notion-Version` is a header defaulting to the string `2025-09-03`",
        )?;
        let methods = ["get", "put", "post", "patch", "delete"];
        let (mut total, mut carrying) = (0, 0);
        for item in at(doc, "/paths")?.as_object().into_iter().flat_map(|paths| paths.values()) {
            for method in methods {
                let Some(operation) = item.get(method) else {
                    continue;
                };
                total += 1;
                let names_header = operation["parameters"].as_array().is_some_and(|list| {
                    list.iter()
                        .any(|p| p["$ref"] == "#/components/parameters/notionVersion")
                });
                carrying += usize::from(names_header);
            }
        }
        expect(
            carrying * 4 >= total * 3 && carrying < total,
            "the header rides at least three quarters, but not all, of the operations",
        )
    },
    golden: &[(
        "src/fern/core/client_wrapper.py",
        &[
            "notion_version: typing.Optional[typing.Literal[\"2025-09-03\"]] = None,",
            "headers[\"Notion-Version\"] = self._notion_version",
        ],
        &[],
    )],
},
Witness {
    shape: "security-scheme-basic-extension-named",
    corpus: "laposta",
    declares: |doc| {
        let scheme = at(doc, "/components/securitySchemes/apiKey")?;
        expect(
            scheme["type"] == "http"
                && scheme["scheme"] == "basic"
                && scheme["x-fern-basic"]["username"]["name"] == "api_key"
                && scheme["x-fern-basic"]["password"]["name"] == "leave_empty",
            "the basic scheme names its username `api_key` and password `leave_empty`",
        )
    },
    golden: &[(
        "src/fern/core/client_wrapper.py",
        &[
            "api_key: typing.Union[str, typing.Callable[[], str]],",
            "leave_empty: typing.Union[str, typing.Callable[[], str]],",
            "httpx.BasicAuth(self._get_api_key(), self._get_leave_empty())",
        ],
        &["username: typing.Union[str"],
    )],
},
Witness {
    shape: "security-scheme-bearer-extension-named",
    corpus: "mcp-handle",
    declares: |doc| {
        let scheme = at(doc, "/components/securitySchemes/HTTPBearer")?;
        expect(
            scheme["type"] == "http"
                && scheme["scheme"] == "bearer"
                && scheme["x-fern-bearer"]["name"] == "api_key",
            "the bearer scheme names its credential `api_key`",
        )
    },
    golden: &[(
        "src/fern/core/client_wrapper.py",
        &[
            "api_key: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,",
            "self._api_key = api_key",
        ],
        &["token: typing.Optional[typing.Union[str"],
    )],
},
Witness {
    shape: "security-scheme-capitalised-http",
    corpus: "microsoft-adme-crs-converter",
    declares: |doc| {
        let scheme = at(doc, "/components/securitySchemes/Authorization")?;
        expect(
            scheme["type"] == "http" && scheme["scheme"] == "Bearer",
            "the http scheme spells `Bearer` with a capital",
        )
    },
    golden: &[(
        "src/fern/core/client_wrapper.py",
        &["headers[\"Authorization\"] = f\"Bearer {self._get_token()}\""],
        &[],
    )],
},
Witness {
    shape: "literal-prefixed-integer-path-segment",
    corpus: "wiim-httpapi",
    declares: |doc| {
        let operation = at(doc, "/paths/~1setPlayerCmd:vol:{value}/get")?;
        expect(
            operation["parameters"].as_array().is_some_and(|list| {
                list.iter().any(|p| {
                    p["name"] == "value" && p["in"] == "path" && p["schema"]["type"] == "integer"
                })
            }),
            "`/setPlayerCmd:vol:{value}` types `value` as an integer path parameter",
        )
    },
    golden: &[(
        "src/fern/playback_control/raw_client.py",
        &["f\"setPlayerCmd:vol:{encode_path_param(value)}\","],
        &[],
    )],
},
Witness {
    shape: "global-headers-extension",
    corpus: "loonfs",
    declares: |doc| {
        let headers = at(doc, "/x-fern-global-headers")?;
        expect(
            headers.as_array().is_some_and(|list| {
                list.iter().any(|h| h["header"] == "Loonfs-Actor" && h["name"] == "actorId" && h["optional"] == true)
            }),
            "`Loonfs-Actor` is an optional global header named `actorId`",
        )
    },
    golden: &[(
        "src/fern/core/client_wrapper.py",
        &["actor_id: typing.Optional[str] = None,", "if self._actor_id is not None:"],
        &["actor_id: str,"],
    )],
},
Witness {
    shape: "operation-retries-disabled",
    corpus: "loonfs",
    declares: |doc| {
        let operation = at(doc, "/paths/~1v0~1namespaces~1{namespace_id}~1uploads/post")?;
        expect(
            operation["x-fern-retries"]["disabled"] == true,
            "`create_upload` disables retries",
        )
    },
    golden: &[(
        "src/fern/uploads/raw_client.py",
        &["{**request_options, \"max_retries\": 0} if request_options is not None else {\"max_retries\": 0}"],
        &[],
    )],
},
];

/// Every fixture-only-search witness still declares its shape and carries its
/// output.
#[test]
fn fixture_only_real_witnesses_declare_their_shapes() {
    let failures: Vec<String> = FIXTURE_ONLY_WITNESSES
        .iter()
        .flat_map(witness_failures)
        .collect();
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

sdk_env_full_schema!("real_witnesses.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    prove_matches_real_witnesses_declare_their_shapes,
    a_witness_that_stops_declaring_its_shape_fails,
    examples_docs_real_witnesses_declare_their_shapes,
    schemas_fixture_only_real_witnesses_declare_their_shapes,
    fixture_only_real_witnesses_declare_their_shapes,
);
