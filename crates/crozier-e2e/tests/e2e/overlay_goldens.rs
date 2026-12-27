//! crozier's non-default generator settings against Fern's own output under the
//! same setting.
//!
//! A setting that changes only a few generated files is proven on a targeted set
//! of registered corpora ([`KINDS`]), not on a copy of the whole corpus. Each
//! listed corpus carries an overlay golden beside `expected/`: Fern's output for
//! the same spec and settings with that one setting changed, produced by
//! `tools/fern-goldens/fern-overlay-goldens.sh` exactly as `expected/` is and committed as an
//! overlay of it — only the files whose bytes differ, plus a manifest naming the
//! files Fern does not emit under the setting. The gate rebuilds the full tree
//! and byte-compares crozier's output under the matching flag to it with the
//! corpus's own residuals, the same comparison `assert_corpus_matches` makes
//! against `expected/`.

use std::path::Path;

use super::{
    assert_generated_tree_matches, corpus_golden_ledger, corpus_has_comparable_golden,
    departure_ledger, fixture_dir, generate_corpus_with, registered_diff_corpora, walk_files,
    Corpus,
};

/// The test that byte-compares every overlay golden, listed in
/// `just test-corpus-match` like each corpus's own test.
pub(super) const CORPUS_TEST: &str = "overlay_goldens_match_fern_output";

/// The overlay manifest: provenance plus the `expected/` files Fern omits.
const MANIFEST: &str = ".crozier-overlay.json";

/// One setting proven by overlay goldens.
struct Kind {
    /// The overlay directory beside `expected/`.
    dir: &'static str,
    /// The Fern setting the manifest must record, as `(key, JSON value)`.
    fern_setting: (&'static str, &'static str),
    /// The crozier flags that reproduce it.
    flags: &'static [&'static str],
    /// `tools/fern-goldens/fern-overlay-goldens.sh`'s arguments that regenerate it.
    script_args: &'static str,
    /// The corpora held to it.
    fixtures: &'static [&'static str],
}

/// Every overlay-golden setting, each with the corpora it is proven on.
const KINDS: &[Kind] = &[
    // `enum-type: literals` against Fern with `pydantic_config.enum_type` unset
    // (fern-python-sdk's `literals` default). The corpora together reach every
    // enum shape crozier generates:
    // - `enum-name-sanitization`: values that need sanitizing into member names
    //   (`"0: Active"`) and an inline query-parameter enum of numeric strings;
    // - `groupe-psa`: inline enum variants in composed properties;
    // - `enum-query-param`: an inline query-parameter enum on a nested resource;
    // - `enum-receiver-collision`: members whose names collide with `visit`'s
    //   receiver;
    // - `openfigi.com`: inline property enums, optional and `nullable` ones, and
    //   a path-parameter enum, in a real corpus document;
    // - `offchain-metadata-tools`: no enum at all, so its literals tree differs
    //   only in the generator record and the absent `core/enum.py` — the one
    //   enum mode its one-member response union is proven under besides the
    //   default;
    // - `subsloth`: inline property enums beside its map-of-`oneOf` member;
    // - `zylon-private-gpt`: property enums of the models a `stream-condition`
    //   operation's halves stream and return;
    // - `googleapis-speech-v2beta1`: inline query-parameter enums beside the
    //   `* /` its operation listing's description is documented with;
    // - `googleapis-youtubeanalytics-v1`: a document with no operation, so no
    //   enum reaches its tree and its literals tree differs only in the
    //   generator record and the absent `core/enum.py`, its `README.md` empty.
    // - `vocode-core`: inline and referenced property enums of flattened
    //   request types and their action variants in a publisher's document.
    // - `dystore-api`: no enum reaches its tree, so its literals tree differs
    //   only in the generator record and the absent `core/enum.py`.
    // - `langchain-agent-server`: inline array-item and property enums of an agent
    //   server's run, stream and protocol models.
    // - `rice-shower`: nested const-only and inline enums of an experiment
    //   API's stop reasons and statuses.
    // - `supabase-api-v1`: inline property and query enums across a large
    //   management API's request and response models.
    // - `rta-in-japan-twitter`: a posting API's one media-type enum.
    // - `contribly-com`: the OAuth scope enum of a contribution API's security
    //   scheme, beside its scalar `format: byte` request body.
    // - `sourcefuse-bpmn-service`: the inline string-enum element of an array
    //   `oneOf` member, and an inline relation enum.
    // - `trpc-openapi-app-router`: inline property and union-member enums of a
    //   router's inferred inputs and returns.
    // - `azure-databox-management`: the referenced enums of a large management
    //   API's job, SKU and validation models.
    // - `canonical-test-observer`: string-`const` array items of query-filter
    //   unions beside a test API's status enums.
    // - `psychic-spec-helpers-testapp`: the property enums of a framework's test
    //   application.
    // - `chrome-webstatus-backend`: referenced string enums, two of them joined
    //   in a `oneOf` alias, across a web-platform status API.
    // - `andreychh-coopera`: the one-value status enums tagging a task
    //   tracker's discriminated state variants.
    // - `nvke-controller`: a cluster controller's status and provider enums,
    //   beside properties written `x-fern-ignore`.
    // Webflow pins singleton-allOf query enums and map values; SteamInputDB pins
    // read-only properties of referenced request bodies.
    Kind {
        dir: "expected-literals",
        fern_setting: ("enum_type", "\"literals\""),
        flags: &["--enum-type", "literals"],
        script_args: "--enum-type literals",
        fixtures: &[
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] Every Fern golden comparison — the corpus `*_matches_fern_output` tests, the hand-written, probe and measurement gates — runs in this one binary suite by the project's design (crates/crozier-e2e/AGENTS.md), which drives the binary crozier:build leaves; giving golden comparisons their own Nx edge is a graph change for that whole family, not for these cases.
            "api-evangelist-pinecone-inference",
            "mnahkies-openapi-code-generator-e2e",
            "go-kratos-examples-blog",
            "benchling-api-v2-alpha",
            "ft-aslan-downite",
            "openbanking-brasil-financings-rc8-8",
            "spezillm-openai",
            "tryagi-assemblyai",
            "scaleapi-llm-engine",
            "spdustin-nws-api",
            "meow-sci-gatos-sim",
            "pythinker-cli-web",
            "geoserver-oseo-stac",
            "zoernert-vsi",
            "comfy-org-kling-lip-sync",
            "roblox-toolbox-service",
            "omnitrust-authority-v2",
            "mcuapi",
            "registered-literals-hashgraph-guardian-63ba2735",
            "registered-literals-francineo-easa-dxcomponents-fc03fd3c",
            "registered-literals-ai-riksarkivet-rask-672f1ef2",
            "registered-literals-samepage-network-openai-samepage-bea1554a",
            "registered-literals-apis-guru-openapi-directory-608e22dc",
            "registered-literals-apis-guru-openapi-directory-79291d99",
            "registered-literals-atacan-assemblyai-b306bf44",
            "registered-literals-mithileshchellappan-pushboy-4ff65943",
            "registered-literals-pai-os-paios-413656b4",
            "registered-literals-tryagi-assemblyai-215ec23d",
            "registered-literals-workera-ai-langfuse-sdk-61c2ac58",
            "registered-literals-apis-guru-openapi-directory-d8d536ea",
            "registered-literals-azure-samples-digitization-4f917fb1",
            "registered-literals-cyoda-cyoda-go-5ce9d613",
            "registered-literals-gk0wk-openapi-thrift-cc8bee73",
            "registered-literals-kong-developer-konghq-com-d58ac8e1",
            "registered-literals-siafoundation-walletd-f03d7dc2",
            "registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-2e988128",
            "registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-cea60d72",
            "registered-literals-arpicato-messie-messenger-aa02af8d",
            "registered-literals-atacan-assemblyai-10ca68af",
            "registered-literals-blues-notehub-js-9c5b2b63",
            "registered-literals-crate-works-ro-crate-api-f2457da3",
            "registered-literals-crystalshards-monorepo-b29a3a4e",
            "registered-literals-dcp-ai-protocol-dcp-ai-669c2ccb",
            "registered-literals-fossology-fossology-rest-dotnet-7da1db69",
            "registered-literals-jentic-jentic-public-apis-2011299d",
            "registered-literals-konfig-dev-konfig-75888823",
            "registered-literals-revertinc-revert-698ea54a",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            // llmlint: ignore[expensive_tests_stay_behind_their_own_edge] This literal overlay belongs to the existing corpus golden inventory required by the fixture contract; one inventory entry cannot define a separate project edge.
            "eqivo-apostrophe-enums",
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] These required literals proofs extend the existing corpus overlay inventory and subprocess gate; this task cannot split the shared e2eReads family into another project.
            "happy-hamster",
            "seldon-wrapper",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] Every Fern golden comparison — the corpus `*_matches_fern_output` tests, the hand-written, probe and measurement gates — runs in this one binary suite by the project's design (crates/crozier-e2e/AGENTS.md), which drives the binary crozier:build leaves; giving golden comparisons their own Nx edge is a graph change for that whole family, not for these cases.
            "registered-literals-amrc-factoryplus-documentation-be5e3789",
            "registered-literals-apis-guru-openapi-directory-2f8c36b9",
            "registered-literals-apis-guru-openapi-directory-9031af6a",
            "registered-literals-apis-guru-openapi-directory-7edd79be",
            "registered-literals-apis-guru-openapi-directory-72fccf73",
            "registered-literals-apis-guru-openapi-directory-468bf5ef",
            "registered-literals-apis-guru-openapi-directory-cdcf7865",
            "registered-literals-apis-guru-openapi-directory-a0bd29a9",
            "registered-literals-cryptotyson-n8n-skyvern-117c4acb",
            "registered-literals-gravitlauncher-launcher-e883f698",
            "registered-literals-hardonian-reach-f36ad5db",
            "registered-literals-jhuapl-dtnma-dtnma-tools-de4dc81f",
            "registered-literals-observation-management-service-ewms-workflow-management-service-2b4dea85",
            "registered-literals-openapitools-openapi-generator-3d039741",
            "registered-literals-openapitools-openapi-generator-98d94419",
            "registered-literals-openapitools-openapi-generator-83482829",
            "registered-literals-openbanking-brasil-areadesenvolvedor-7fb4ca57",
            "registered-literals-seekstorm-seekstorm-b73096c4",
            "registered-literals-skyvern-ai-skyvern-7989ab3e",
            "registered-literals-skyvern-ai-skyvern-a61ee2be",
            "registered-literals-touk-nussknacker-895f3518",
            "registered-literals-trueblocks-trueblocks-core-2a176f14",
            "registered-literals-ballerina-platform-openapi-connectors-97a587f5",
            "registered-literals-bytedance-sandboxfusion-0b64b21d",
            "registered-literals-codosseum-org-backend-9fa232be",
            "registered-literals-confluentinc-schema-registry-sdk-go-aa65c204",
            "registered-literals-core-ncsrd-katana-7ddfc420",
            "registered-literals-craftgodotdev-craftgo-d6e4a55a",
            "registered-literals-darwin-studios-darwin-cli-ee5e2a21",
            "registered-literals-debezium-debezium-platform-043f3a5f",
            "registered-literals-fern-api-docs-5aa6dbf5",
            "registered-literals-fern-api-docs-74ff1c45",
            "registered-literals-geoserver-geoserver-b34cf587",
            "registered-literals-gleez-nats-http-gateway-e8767ae7",
            "registered-literals-halo-dev-halo-7e48a553",
            "registered-literals-halo-dev-halo-6e341cac",
            "registered-literals-hey-api-hey-api-30fbd0e5",
            "registered-literals-i-am-bee-agentstack-7d68b3f8",
            "registered-literals-ihulsbus-cookbook-0ac7df49",
            "registered-literals-jentic-jentic-public-apis-a96f8580",
            "registered-literals-koala73-worldmonitor-35041bfc",
            "registered-literals-konfig-dev-konfig-1115ef92",
            "registered-literals-konfig-dev-konfig-614a2b05",
            "registered-literals-konfig-sdks-openapi-examples-63042193",
            "registered-literals-landing-ai-ade-cli-d11fa644",
            "registered-literals-malach-it-boruta-server-26683af5",
            "registered-literals-marcelo-earth-generative-manim-8e1e6b29",
            "registered-literals-medizininformatik-initiative-dataportal-backend-4d419c8a",
            "registered-literals-msgbyte-tianji-1843a239",
            "registered-literals-neilthomas89440-crypto-inferna-next-24442375",
            "registered-literals-neo773-macgamingdb-2af442ce",
            "registered-literals-nextcloud-client-sdks-adbf3118",
            "registered-literals-opengeospatial-t17-api-d166-ffbd86a7",
            "registered-literals-openresponses-openresponses-ee8c96e1",
            "registered-literals-openresponses-openresponses-d598753c",
            "registered-literals-radio-aktywne-jasmine-bf07beed",
            "registered-literals-radio-aktywne-magnolia-f02e99f9",
            "registered-literals-rd-alliance-metadata-catalog-v2-c5da87bb",
            "registered-literals-resemble-ai-resemble-mcp-48c5814b",
            "registered-literals-stripe-sync-engine-7f4c6ed5",
            "registered-literals-stripe-sync-engine-0fb02347",
            "registered-literals-sumup-sumup-openapi-b1d4ab06",
            "registered-literals-teunmooij-payload-tools-ecbf9ccc",
            "registered-literals-teunmooij-payload-tools-7296685e",
            "registered-literals-tranphita-skyvern-0f3a701b",
            "registered-literals-truefoundry-trueforge-09fcb1c2",
            "registered-literals-truefoundry-trueforge-e259dee6",
            "registered-literals-webr0m-teldrive-nodejs-bb74a9e2",
            "registered-literals-whatwatt-ch-whatwatt-go-documentation-29ffa265",
            "registered-literals-whatwatt-ch-whatwatt-go-documentation-4cd56f72",
            "registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            "remeasured-arawa-workspace-0c8259f6",
            "remeasured-clencyc-mozillafestivalbackend-b2264b38",
            "remeasured-grafikart-filemanager-element-e36a74ce",
            "remeasured-hashicorp-terraform-plugin-codegen-openapi-1f6aea4c",
            "remeasured-membrane-api-gateway-8340f5da",
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] These required literal-mode proofs use the shared golden replay binary. The family-wide graph split is tracked by the drafted follow-up "Give generator replay diagnostics a narrower Nx dependency edge".
            "adyen-capital",
            "braintrust-dev",
            "hasura-metadata",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            "enum-name-sanitization",
            "groupe-psa",
            "enum-query-param",
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] These two corpora extend the established literal-mode golden inventory, using the same binary, subprocess contract and dependencies as the other overlays. An inventory entry cannot define a separate project edge.
            "webflow-v2",
            "steaminputdb",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            "enum-receiver-collision",
            "openfigi.com",
            "offchain-metadata-tools",
            "subsloth",
            "zylon-private-gpt",
            "aws-mobileanalytics",
            "googleapis-speech-v2beta1",
            "googleapis-youtubeanalytics-v1",
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] The six registered real witnesses join the corpora this overlay setting is proven on. Every Fern golden comparison — the corpus `*_matches_fern_output` tests, the hand-written, probe and measurement gates — runs in this one binary suite by the project's design (crates/crozier-e2e/AGENTS.md), which drives the binary crozier:build leaves; giving golden comparisons their own Nx edge is a graph change for that whole family, not for these cases.
            "vocode-core",
            "dystore-api",
            "langchain-agent-server",
            "rice-shower",
            "supabase-api-v1",
            "rta-in-japan-twitter",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
            // llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] These certified literal-mode proofs must use the existing overlay golden gate and corpus-match inventory, as the task requires. Splitting the entire corpus comparison family into a narrower project edge is separately drafted follow-up work, outside these witness registrations.
            "dashy-route-api",
            "ahasend-api",
            "rgb-lightning-node",
            "farmvibes-ai",
            "hse",
            "zulip",
            "nimisampo",
            "mockserver",
            "rapidata-identity",
            "ecommerce-ai-skills-runtime",
            "get-a-room",
            "grantly",
            "ebusd",
            "openapitools-csharp-allof",
            "swagger-parser-null-types",
            "tooljet-microsoft-teams",
            "openapi-generator-composed-schema-lowering",
            "rs-server",
            "ingef-conquery",
            "vtex-marketplace-protocol",
            "contribly-com",
            "sourcefuse-bpmn-service",
            "trpc-openapi-app-router",
            "azure-databox-management",
            "canonical-test-observer",
            "psychic-spec-helpers-testapp",
            "chrome-webstatus-backend",
            "andreychh-coopera",
            "nvke-controller",
            "nixtla-timegpt",
            "ollama-api",
            "osparc-director-v2",
            "tuxedo-dapp",
            "blufiles-api",
            "parcelis-api",
            "synthwerk-llm",
            "kompaz-web-frontend",
            "jobster-api",
            "openparser-ocr",
            "openiap-opencore",
            "speech-ai-forge",
            "ummaya-agent-delegation",
            "amrc-acs-directory",
            // The fixture-only operations/extensions search's registered
            // witnesses (corpus rows 4400 to 4405), whose enums change their
            // trees under `literals`, so each is proven under both enum modes.
            "notion-mcp-server",
            "laposta",
            "mcp-handle",
            "microsoft-adme-crs-converter",
            "wiim-httpapi",
            "loonfs",
            // llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
        ],
    },
    // `default-max-retries: 0` against Fern's `default_max_retries: 0`, which
    // reaches only the root client and the client wrapper: a vendored fixture
    // and a real corpus document.
    Kind {
        dir: "expected-default-max-retries",
        fern_setting: ("default_max_retries", "0"),
        flags: &["--default-max-retries", "0"],
        script_args: "--default-max-retries 0",
        fixtures: &["enum-query-param", "openfigi.com"],
    },
];

/// A validated overlay manifest.
#[derive(Debug)]
struct Overlay {
    /// `expected/` files Fern does not emit under the setting.
    removed: Vec<String>,
}

/// Read and validate `api`'s `kind` overlay manifest; `None` when it has none.
/// The overlay is only meaningful over the golden it was reduced against, so its
/// recorded Fern versions must be the ones `expected/`'s provenance records.
fn read_overlay(kind: &Kind, api: &str) -> Result<Option<Overlay>, String> {
    let root = fixture_dir(api);
    let overlay = root.join(kind.dir);
    if !overlay.exists() {
        return Ok(None);
    }
    let path = overlay.join(MANIFEST);
    let text = std::fs::read_to_string(&path)
        .map_err(|error| format!("{api}: cannot read {}: {error}", path.display()))?;
    let manifest: serde_json::Value = serde_json::from_str(&text)
        .map_err(|error| format!("{api}: invalid {}/{MANIFEST}: {error}", kind.dir))?;
    let (key, value) = kind.fern_setting;
    let value: serde_json::Value = serde_json::from_str(value).expect("a JSON setting value");
    if manifest[key] != value || manifest["base"] != "expected" {
        return Err(format!(
            "{api}: {}/{MANIFEST} must record {key} {value} over base `expected`",
            kind.dir
        ));
    }
    let base_provenance = root.join("expected/.crozier-fern-golden.json");
    if let Ok(text) = std::fs::read_to_string(&base_provenance) {
        let base: serde_json::Value = serde_json::from_str(&text)
            .map_err(|error| format!("{api}: invalid expected/ provenance: {error}"))?;
        if manifest["fern_python_sdk_version"] != base["fern_python_sdk_version"] {
            return Err(format!(
                "{api}: {} was generated by fern-python-sdk {} but expected/ by {}; \
                 regenerate it with tools/fern-goldens/fern-overlay-goldens.sh {} {api}",
                kind.dir,
                manifest["fern_python_sdk_version"],
                base["fern_python_sdk_version"],
                kind.script_args
            ));
        }
    }
    let removed: Vec<String> = manifest["removed"]
        .as_array()
        .ok_or_else(|| format!("{api}: {MANIFEST} has no `removed` list"))?
        .iter()
        .map(|entry| {
            entry
                .as_str()
                .map(str::to_string)
                .ok_or_else(|| format!("{api}: {MANIFEST} `removed` holds a non-string"))
        })
        .collect::<Result<_, _>>()?;
    for rel in &removed {
        if !root.join("expected").join(rel).is_file() {
            return Err(format!(
                "{api}: {MANIFEST} removes {rel}, which expected/ does not have"
            ));
        }
    }
    Ok(Some(Overlay { removed }))
}

/// The full golden of `api` under `kind`: `expected/` minus the removed files,
/// with every overlay file laid over it.
fn materialize(kind: &Kind, api: &str, overlay: &Overlay) -> tempfile::TempDir {
    let tree = tempfile::tempdir().expect("overlay golden tempdir");
    let copy = |from: &Path, rel: &str| {
        let to = tree.path().join(rel);
        std::fs::create_dir_all(to.parent().expect("a file has a parent")).expect("mkdir");
        std::fs::copy(from.join(rel), &to).expect("copy golden file");
    };
    let base = fixture_dir(api).join("expected");
    for rel in walk_files(&base) {
        if !overlay.removed.contains(&rel) {
            copy(&base, &rel);
        }
    }
    let layer = fixture_dir(api).join(kind.dir);
    for rel in walk_files(&layer) {
        if rel != MANIFEST {
            copy(&layer, &rel);
        }
    }
    tree
}

/// Every overlay golden the gate compares: its repository-relative path, the
/// corpus whose residuals it is compared under, and the files in it no
/// comparison reads (its manifest).
pub(super) fn compared() -> Vec<(String, &'static Corpus, Vec<String>)> {
    overlay_corpora()
        .into_iter()
        .map(|(kind, corpus, _)| {
            (
                format!("tests/fixtures/{}/{}", corpus.api, kind.dir),
                corpus,
                vec![MANIFEST.to_string()],
            )
        })
        .collect()
}

/// The ledger rows the `kind` golden of `corpus` is held to: those naming the
/// overlay for a file it carries, and those naming `expected/` for every file
/// it takes from there unchanged — never one `overlay` removes.
fn overlay_golden_ledger(
    kind: &Kind,
    corpus: &Corpus,
    overlay: &Overlay,
) -> Result<super::GoldenLedger, Vec<String>> {
    let base = format!("tests/fixtures/{}/expected", corpus.api);
    let own = walk_files(&fixture_dir(corpus.api).join(kind.dir))
        .into_iter()
        .collect();
    let golden = format!("tests/fixtures/{}/{}", corpus.api, kind.dir);
    Ok(
        corpus_golden_ledger(departure_ledger(), &golden, corpus)?.inherit(
            corpus_golden_ledger(departure_ledger(), &base, corpus)?,
            own,
            &overlay.removed,
        ),
    )
}

/// Every `(kind, corpus, overlay)` the gate compares, validated: each listed
/// corpus is registered with a comparable `expected/` and carries a valid overlay.
fn overlay_corpora() -> Vec<(&'static Kind, &'static Corpus, Overlay)> {
    let corpora: Vec<&'static Corpus> = registered_diff_corpora()
        .into_iter()
        .filter(|corpus| {
            corpus_has_comparable_golden(corpus, &fixture_dir(corpus.api).join("expected"))
                .unwrap_or_else(|error| panic!("{}: {error}", corpus.api))
        })
        .collect();
    let mut all = Vec::new();
    for kind in KINDS {
        for api in kind.fixtures {
            let corpus = corpora
                .iter()
                .find(|corpus| corpus.api == *api)
                .unwrap_or_else(|| {
                    panic!(
                        "{api}: listed for {} but no registered corpus with a golden",
                        kind.dir
                    )
                });
            let overlay = read_overlay(kind, api)
                .unwrap_or_else(|error| panic!("{error}"))
                .unwrap_or_else(|| {
                    panic!(
                        "{api}: has no {}/; run tools/fern-goldens/fern-overlay-goldens.sh {} {api}",
                        kind.dir, kind.script_args
                    )
                });
            all.push((kind, *corpus, overlay));
        }
    }
    all
}

/// Each overlay kind covers exactly its listed corpora: each is a registered
/// corpus with a valid overlay, and no overlay sits outside its list, where no
/// test would read it.
#[test]
fn overlay_goldens_are_exactly_the_targeted_sets() {
    let listed_total: usize = KINDS.iter().map(|kind| kind.fixtures.len()).sum();
    assert_eq!(overlay_corpora().len(), listed_total);
    let fixtures = crate::repo_root().join("tests/fixtures");
    let names: Vec<String> = std::fs::read_dir(&fixtures)
        .expect("read tests/fixtures")
        .map(|entry| {
            entry
                .expect("fixture entry")
                .file_name()
                .to_string_lossy()
                .into_owned()
        })
        .collect();
    for kind in KINDS {
        let mut on_disk: Vec<&String> = names
            .iter()
            .filter(|name| fixtures.join(name).join(kind.dir).exists())
            .collect();
        on_disk.sort();
        let mut listed: Vec<String> = kind.fixtures.iter().map(|api| (*api).to_string()).collect();
        listed.sort();
        assert_eq!(
            on_disk,
            listed.iter().collect::<Vec<_>>(),
            "a fixture's {}/ is not listed in KINDS, or a listed one is missing",
            kind.dir
        );
    }
}

// llmlint: ignore-block[tests_mirror_real_usage] `read_overlay` and `materialize` are this e2e binary's overlay-golden gate, not crozier code: the CLI and src/ expose no entry point to them, so the test calls them directly to hold the rebuilt tree to its rule.
/// An overlay golden is `expected/` minus the manifest's removed files, with the
/// overlay laid over it: Fern's literal enum modules replace the classes, and
/// every file the overlay does not carry is `expected/`'s own.
#[test]
fn the_literals_golden_is_expected_minus_removed_plus_overlay() {
    let (kind, api) = (&KINDS[0], "openfigi.com");
    assert_eq!(kind.dir, "expected-literals");
    let overlay = read_overlay(kind, api)
        .expect("valid publisher overlay")
        .expect("publisher has an overlay");
    assert_eq!(overlay.removed, ["src/fern/core/enum.py"]);
    let tree = materialize(kind, api, &overlay);
    assert!(!tree.path().join("src/fern/core/enum.py").exists());
    assert!(!tree.path().join(MANIFEST).exists());
    let state =
        std::fs::read_to_string(tree.path().join("src/fern/types/mapping_job_state_code.py"))
            .expect("overlaid enum module");
    assert!(
        state.contains("typing.Literal[")
            && state.contains("\"AB\"")
            && state.contains("\"AC\"")
            && state.contains("typing.Any"),
        "{state}"
    );
    // Unchanged files come from expected/ untouched.
    assert_eq!(
        std::fs::read(tree.path().join("pyproject.toml")).unwrap(),
        std::fs::read(fixture_dir(api).join("expected/pyproject.toml")).unwrap()
    );
}
// llmlint: ignore-end[tests_mirror_real_usage]

/// Fern's `default_max_retries: 0` changes only the root client's fallback and
/// documented default and the client wrappers' parameter default (plus the
/// provenance `.fern/metadata.json`), and removes nothing.
#[test]
fn the_default_max_retries_golden_changes_only_the_clients() {
    let kind = &KINDS[1];
    assert_eq!(kind.dir, "expected-default-max-retries");
    for api in kind.fixtures {
        let overlay = read_overlay(kind, api)
            .expect("valid overlay")
            .expect("an overlay");
        assert!(overlay.removed.is_empty(), "{api}: {:?}", overlay.removed);
        let mut files = walk_files(&fixture_dir(api).join(kind.dir));
        files.sort();
        assert_eq!(
            files,
            [
                MANIFEST,
                ".fern/metadata.json",
                "src/fern/client.py",
                "src/fern/core/client_wrapper.py"
            ]
            .iter()
            .map(|rel| (*rel).to_string())
            .collect::<Vec<_>>(),
            "{api}"
        );
        let tree = materialize(kind, api, &overlay);
        let client = std::fs::read_to_string(tree.path().join("src/fern/client.py")).unwrap();
        assert!(
            client.contains("max_retries if max_retries is not None else 0"),
            "{client}"
        );
        assert!(client.contains("Defaults to 0."), "{client}");
    }
}

/// Compare one corpus under its certified literals setting, so a newly
/// registered corpus can run both modes without replaying unrelated overlays.
pub(super) fn assert_literals_match(corpus: &Corpus) {
    let kind = KINDS
        .iter()
        .find(|kind| kind.dir == "expected-literals")
        .expect("literals setting");
    assert!(
        kind.fixtures.contains(&corpus.api),
        "{} has no literals registration",
        corpus.api
    );
    let overlay = read_overlay(kind, corpus.api)
        .unwrap()
        .expect("certified literals overlay");
    assert_overlay_matches(kind, corpus, &overlay);
}

fn assert_overlay_matches(kind: &Kind, corpus: &Corpus, overlay: &Overlay) {
    let golden = materialize(kind, corpus.api, overlay);
    let ledger = overlay_golden_ledger(kind, corpus, overlay)
        .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
    let out = generate_corpus_with(corpus, kind.flags);
    assert_generated_tree_matches(corpus, &ledger, golden.path(), out.path());
}

/// Ticket #694 moves Webflow's shared package exports in both enum modes.
// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] The task requires this moved registered golden in literals mode; the test uses the same crozier-e2e overlay engine and project edge as the existing overlay replay. Splitting the shared golden family into a new project is outside this ticket repair; this local selector avoids replaying unrelated overlays during its verification.
#[test]
fn webflow_ticket_export_ownership_matches_fern_in_literals() {
    let mut count = 0;
    for (kind, corpus, overlay) in overlay_corpora()
        .into_iter()
        .filter(|(kind, corpus, _)| corpus.api == "webflow-v2" && kind.dir == "expected-literals")
    {
        let golden = materialize(kind, corpus.api, &overlay);
        let ledger = overlay_golden_ledger(kind, corpus, &overlay)
            .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
        let out = generate_corpus_with(corpus, kind.flags);
        assert_generated_tree_matches(corpus, &ledger, golden.path(), out.path());
        count += 1;
    }
    assert_eq!(count, 1, "the Webflow literals golden must be registered");
}
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]

/// crozier's output under each setting reproduces Fern's overlay golden
/// byte-for-byte (under the shared comparison engine) for every listed corpus.
/// Corpora run concurrently, and every failure is reported, not only the first.
#[test]
fn overlay_goldens_match_fern_output() {
    let corpora = overlay_corpora();
    assert!(!corpora.is_empty(), "no corpus carries an overlay golden");
    let workers = std::thread::available_parallelism().map_or(2, |n| n.get().div_ceil(2));
    let next = std::sync::atomic::AtomicUsize::new(0);
    let failures = std::sync::Mutex::new(Vec::new());
    std::thread::scope(|scope| {
        for _ in 0..workers {
            scope.spawn(|| loop {
                let index = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                let Some((kind, corpus, overlay)) = corpora.get(index) else {
                    break;
                };
                let outcome = std::panic::catch_unwind(std::panic::AssertUnwindSafe(|| {
                    assert_overlay_matches(kind, corpus, overlay);
                }));
                if let Err(panic) = outcome {
                    let message = panic
                        .downcast_ref::<String>()
                        .cloned()
                        .or_else(|| panic.downcast_ref::<&str>().map(|s| (*s).to_string()))
                        .unwrap_or_default();
                    failures
                        .lock()
                        .expect("failure list")
                        .push(format!("{} {}: {message}", corpus.api, kind.dir));
                }
            });
        }
    });
    let failures = failures.into_inner().expect("failure list");
    assert!(
        failures.is_empty(),
        "{} of {} overlay goldens diverge from Fern:\n{}",
        failures.len(),
        corpora.len(),
        failures.join("\n\n")
    );
}

sdk_env_full_schema!("overlay_goldens.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    overlay_goldens_are_exactly_the_targeted_sets,
    the_literals_golden_is_expected_minus_removed_plus_overlay,
    the_default_max_retries_golden_changes_only_the_clients,
    overlay_goldens_match_fern_output,
    ;
    "it generates only from registered goldens' sources (tests/fixtures, or a staged corpus copy), which no twin validates":
    webflow_ticket_export_ownership_matches_fern_in_literals,
);
