//! Resolving `$ref`s that point at another document over HTTP(S) or a local path.
//!
//! Most OpenAPI documents are self-contained. Others name a schema, parameter,
//! or Path Item in a sibling file or by absolute URL. Fern resolves those
//! references before generation; this module does the same at load time. The
//! Raybot and FOLIO corpus trees pin the relative-file forms, while Helios pins
//! the absolute-URL schema form.
//!
//! Seven rules follow from what Fern was measured to do (see the
//! `helios-verifiable-api` corpus row, whose 27 component schemas are all remote
//! references into `ethereum/execution-apis`, and the `mockserver` row):
//!
//! - **Resolution is transitive.** A fetched schema may itself carry a remote
//!   `$ref`, which is fetched in turn.
//! - **A fetched schema takes its pointer's name.** The local key that named the
//!   reference is left as an alias to it, and every other reference to that key
//!   is renamed, so the SDK agrees with Fern on which class each one means.
//! - **A local pointer resolves from the document that contains it.** A
//!   `#/components/schemas/…` pointer inside a sibling file or a fetched
//!   document names *that* document's component, which is imported beside the
//!   root's, as OpenAPI resolves a relative reference and as the certified pair
//!   (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) was measured to on
//!   `docs/fern-measurements/naming-acceptance/relative-response-ref/` (issue
//!   #942): a `./components.yml#/components/responses/NotFound` response whose
//!   schema points at that file's `Problem`, which points at its `Detail`, types
//!   the error with both. A Response Object in another file is read from it the
//!   same way. Only a pointer the containing document does not carry falls back
//!   to the root's `components` (Helios's fragments are assembled by the root);
//!   an unresolvable local ref there degrades to the unknown type rather than
//!   failing generation. A pointer into one container of a local sibling file
//!   (`./shared_definitions.yaml#/schemas/GUID`, or that file's own
//!   `#/schemas/ErrorResponse`) is imported under its last segment, as Fern
//!   names it (cloudfoundry/app-autoscaler, `3a8dc3a8efd7`).
//! - **A fetch that fails is a hard error.** A silently dropped schema would
//!   generate a plausible SDK with the wrong types in it.
//! - **A schema naming a relative file that does not exist is the unknown
//!   type**, as Fern types it (`outstack/enveloper`; measured in
//!   `docs/fern-measurements/handed-off/empty-sdk-documents/missing-relative-file/`).
//!   Each one is reported on stderr as a `warning:` naming the file and the `$ref`'s
//!   location, so a mistyped path is not silent. A file that exists but cannot
//!   be read, and every other reference kind, stay errors.
//! - **A `$ref` in `components.schemas` itself joins another document's map**
//!   (`../openflow.openapi.yaml#/components/schemas` beside Windmill's own
//!   schemas): each of its schemas is a component of the root, and a reference
//!   written to either document names the one component
//!   (`Resolver::join_component_schemas`).
//! - **A reference naming a whole document is one component named after its
//!   file** (MockServer's draft-04 meta-schema is `Schema`), with `#` inside it
//!   meaning that component and `#/definitions/<name>` a component of its own.
//!
//! Fetching is a *generation-time* capability, exercised only by a document that
//! actually carries a remote `$ref`; a self-contained spec never opens a socket.
//! It runs through `curl`, the same shell-out shape [`crate::pyfmt`] uses for
//! `ruff` — crozier ships one static binary and a TLS stack in-process would be a
//! large supply-chain addition for a rarely-taken path, so a missing `curl`
//! surfaces as an actionable [`Error::RemoteRef`] instead. The fetcher is a
//! trait so the resolution rules above are unit-testable without a network.

use std::collections::{BTreeSet, HashMap, HashSet};
use std::path::{is_separator, Path, PathBuf};
use std::process::Command;

use indexmap::IndexMap;

use crate::error::{Error, Result};
use crate::openapi::{
    for_each_path_item_schema, for_each_root_schema, for_each_schema_in,
    referenced_component_schema, AdditionalProperties, OpenApi, Parameter, PathItem, Schema,
    SecurityScheme, StandIn,
};

/// How long `curl` may spend on one referenced document before crozier gives up
/// with an actionable error rather than hanging a generation run.
const FETCH_TIMEOUT_SECONDS: u32 = 60;

/// Fetches a referenced document's text by absolute URL.
///
/// Injected into [`resolve`] so the resolution rules can be tested against
/// in-memory documents; production uses [`CurlFetcher`].
pub trait RemoteFetcher {
    /// Return the document at `url`, or a human-readable reason it could not be
    /// retrieved. The reason is surfaced verbatim in [`Error::RemoteRef`].
    fn fetch(&self, url: &str) -> std::result::Result<String, String>;
}

/// The production fetcher: `curl --fail --location`, one process per document.
pub struct CurlFetcher;

impl RemoteFetcher for CurlFetcher {
    fn fetch(&self, url: &str) -> std::result::Result<String, String> {
        curl_fetch(CURL, url)
    }
}

/// The program [`CurlFetcher`] runs. Named so the tests can drive the same
/// invocation against a program that is not installed.
const CURL: &str = "curl";

fn curl_fetch(program: &str, url: &str) -> std::result::Result<String, String> {
    let mut curl = crate::profile::spawn(crate::profile::Program::Curl);
    let output = Command::new(program)
        .arg("--silent")
        .arg("--show-error")
        // Fail loudly on a 4xx/5xx instead of writing the error page into the
        // spec, and follow redirects the way an importer is expected to.
        .arg("--fail")
        .arg("--location")
        .arg("--max-time")
        .arg(FETCH_TIMEOUT_SECONDS.to_string())
        // `--` so a URL beginning with `-` can never be read as an option.
        .arg("--")
        .arg(url)
        .output()
        .map_err(|error| match error.kind() {
            std::io::ErrorKind::NotFound => "`curl` was not found on PATH; install it — \
                     crozier fetches documents named by an absolute-URL `$ref` with curl"
                .to_string(),
            _ => format!("could not run `curl`: {error}"),
        })?;
    curl.started();
    if !output.status.success() {
        return Err(format!(
            "curl failed ({}): {}",
            output.status,
            String::from_utf8_lossy(&output.stderr).trim()
        ));
    }
    String::from_utf8(output.stdout).map_err(|error| format!("not valid UTF-8: {error}"))
}

/// Replace every remote `$ref` in `doc` with the schema it names, fetching each
/// referenced document at most once. `spec` names the document being loaded, for
/// error messages. A document with no remote `$ref` fetches nothing.
///
/// Returns the `components.schemas` keys that a remote `$ref` declared, under the
/// names they carry *after* resolution. That set is what
/// [`crate::openapi`]'s response-alias normalization is confined to: a local
/// alias to one of these is followed when it types an operation response, and a
/// local alias to an ordinary local schema is not — see that function for the
/// measurement.
pub fn resolve(
    doc: &mut OpenApi,
    fetcher: &dyn RemoteFetcher,
    spec: &Path,
) -> Result<BTreeSet<String>> {
    let mut resolver = Resolver {
        fetcher,
        spec,
        documents: HashMap::new(),
        active: Vec::new(),
        imported: IndexMap::new(),
        importing: HashSet::new(),
        root_schemas: doc.components.schemas.keys().cloned().collect(),
        root_declared: doc
            .components
            .schemas
            .iter()
            .filter(|(_, schema)| {
                schema
                    .reference
                    .as_deref()
                    .is_none_or(|reference| split_external(reference).is_none())
            })
            .map(|(name, _)| name.clone())
            .collect(),
        registered: HashMap::new(),
        joined: HashMap::new(),
        missing: Vec::new(),
    };
    resolver.join_component_schemas(doc)?;
    let remote_origin = register_component_schemas(doc, &mut resolver)?;
    for scheme in doc.components.security_schemes.values_mut() {
        if let Some(resolved) = resolver.resolve_security_scheme(scheme) {
            *scheme = resolved;
        }
    }
    let root_spec = DocumentLocation::Local(spec.to_path_buf());
    // Fern reads the component schemas ahead of the paths, which decides the
    // definition that keeps its bare name (see [`Resolver::definition_name`]).
    for schema in doc.components.schemas.values_mut() {
        resolver.resolve_schema(schema, &root_spec)?;
    }
    for parameter in doc.components.parameters.values_mut() {
        resolver.resolve_parameter(parameter, &root_spec)?;
    }
    for item in doc.paths.values_mut() {
        resolver.resolve_path_item(item, &root_spec)?;
    }
    doc.components
        .schemas
        .extend(std::mem::take(&mut resolver.imported));
    let mut failure = None;
    for_each_root_schema(doc, &mut |schema| {
        if failure.is_none() {
            if let Err(error) = resolver.resolve_schema(schema, &root_spec) {
                failure = Some(error);
            }
        }
    });
    if let Some(error) = failure {
        return Err(error);
    }
    // A component schema can name a whole remote document too (MockServer's
    // `jsonSchema` properties), which imports it during the pass above; import
    // those as well, resolving what each of them brought in.
    while !resolver.imported.is_empty() {
        let mut imported = std::mem::take(&mut resolver.imported);
        for schema in imported.values_mut() {
            resolver.resolve_schema(schema, &root_spec)?;
        }
        for (name, schema) in imported {
            doc.components.schemas.entry(name).or_insert(schema);
        }
    }
    for warning in resolver.missing_file_warnings() {
        eprintln!("crozier: warning: {warning}");
    }
    Ok(remote_origin)
}

/// Register the component schemas a remote `$ref` names — under the *pointer's*
/// name, not the local key.
///
/// Fern names a fetched schema after the pointer it came from and leaves the
/// local key as an alias to it. The two coincide for most references
/// (`address: $ref …#/address` declares `address`), and where they differ
/// (`TransactionReceipt: $ref …#/ReceiptInfo`) the document gains a
/// `ReceiptInfo` schema and `TransactionReceipt` becomes `$ref
/// #/components/schemas/ReceiptInfo`, with every other reference to the local key
/// renamed to the fetched one (see [`rename_references`]).
///
/// A pointer name the document already uses keeps the schema in place under the
/// local key rather than silently rebinding an existing name.
fn register_component_schemas(
    doc: &mut OpenApi,
    resolver: &mut Resolver,
) -> Result<BTreeSet<String>> {
    let names: Vec<String> = doc.components.schemas.keys().cloned().collect();
    let mut fetched: Vec<(String, Schema)> = Vec::new();
    let mut renamed: Vec<(String, String)> = Vec::new();
    let mut remote_origin: BTreeSet<String> = BTreeSet::new();
    for name in names {
        let Some(reference) = doc.components.schemas[&name].reference.clone() else {
            continue;
        };
        let Some((_, fragment)) = split_external(&reference) else {
            continue;
        };
        let target = fragment.rsplit('/').next().unwrap_or_default().to_string();
        let source = DocumentLocation::Local(resolver.spec.to_path_buf());
        let resolved = resolver.resolve_reference(&reference, &source)?;
        if target.is_empty()
            || target == name
            || doc.components.schemas.contains_key(&target)
            || fetched.iter().any(|(taken, _)| *taken == target)
        {
            doc.components.schemas[&name] = resolved;
            remote_origin.insert(name);
        } else {
            doc.components.schemas[&name] = Schema {
                reference: Some(format!("#/components/schemas/{target}")),
                ..Schema::default()
            };
            renamed.push((name, target.clone()));
            remote_origin.insert(target.clone());
            fetched.push((target, resolved));
        }
    }
    doc.components.schemas.extend(fetched);
    rename_references(doc, &renamed);
    Ok(remote_origin)
}

/// Point every reference at the name the fetched schema was registered under.
///
/// The local key keeps its own declaration — `TransactionReceipt = ReceiptInfo`
/// — but it is the fetched name that the rest of the SDK is generated against,
/// so the two agree on which class each reference means. The alias declarations
/// themselves already point at their target and so are left alone.
fn rename_references(doc: &mut OpenApi, renamed: &[(String, String)]) {
    if renamed.is_empty() {
        return;
    }
    for_each_root_schema(doc, &mut |schema| {
        for_each_schema_in(schema, &mut |node| {
            let Some(reference) = node.reference.as_deref() else {
                return;
            };
            let Some(name) = referenced_component_schema(reference) else {
                return;
            };
            let Some((_, target)) = renamed.iter().find(|(from, _)| from == name) else {
                return;
            };
            let suffix = &reference["#/components/schemas/".len() + name.len()..];
            node.reference = Some(format!("#/components/schemas/{target}{suffix}"));
        });
    });
}

/// The URL and JSON-pointer fragment of a `$ref` that names another document
/// over HTTP(S), or `None` for a local pointer. Only `http`/`https` qualify, so
/// no other URL scheme can reach the fetcher.
fn split_remote(reference: &str) -> Option<(&str, &str)> {
    if !(reference.starts_with("http://") || reference.starts_with("https://")) {
        return None;
    }
    Some(match reference.split_once('#') {
        Some((url, fragment)) => (url, fragment),
        None => (reference, ""),
    })
}

/// A reference to another document, addressed either by HTTP(S) or by a path
/// relative to the document that writes it. A leading `#` stays local.
fn split_external(reference: &str) -> Option<(&str, &str)> {
    if let Some(remote) = split_remote(reference) {
        return Some(remote);
    }
    let (path, fragment) = reference.split_once('#').unwrap_or((reference, ""));
    if path.is_empty() || path.contains(':') {
        return None;
    }
    Some((path, fragment))
}

/// Whether `reference` names a node of another document.
pub(crate) fn names_other_document(reference: &str) -> bool {
    split_external(reference).is_some()
}

/// Declare in `root`, the document at `spec` read schema-less, each schema of the
/// map its `components.schemas` names by a `$ref` of its own, as a reference to
/// where it stands. The refusal checks that follow a local pointer then find
/// every component [`resolve`] joins. A map that cannot be read joins nothing
/// here; [`resolve`] reports it.
pub(crate) fn declare_joined_schemas(root: &mut serde_json::Value, spec: &Path) {
    let Some(schemas) = root
        .pointer_mut("/components/schemas")
        .and_then(serde_json::Value::as_object_mut)
    else {
        return;
    };
    let mut next = schemas
        .get("$ref")
        .and_then(serde_json::Value::as_str)
        .map(str::to_owned);
    let mut source = DocumentLocation::Local(spec.to_path_buf());
    let mut seen = HashSet::new();
    while let Some(reference) = next.take() {
        let Some((_, fragment)) = split_external(&reference) else {
            return;
        };
        let location = DocumentLocation::from_reference(&reference, &source);
        let DocumentLocation::Local(file) = &location else {
            return;
        };
        if !seen.insert(location.key()) {
            return;
        }
        let Some(document) = std::fs::read_to_string(file)
            .ok()
            .and_then(|text| crate::yaml::from_str::<serde_json::Value>(&text).ok())
        else {
            return;
        };
        // Written from the document's own directory, as its references are.
        let address = file
            .strip_prefix(spec.parent().unwrap_or_else(|| Path::new("")))
            .unwrap_or(file)
            .to_path_buf();
        let map = pointer(&document, fragment).and_then(serde_json::Value::as_object);
        for (name, value) in map.into_iter().flatten() {
            if name == "$ref" {
                next = value.as_str().map(str::to_owned);
            } else if !schemas.contains_key(name) {
                let declared = format!("{}#{fragment}/{name}", slashed(&address, is_separator));
                schemas.insert(name.clone(), serde_json::json!({ "$ref": declared }));
            }
        }
        source = location;
    }
}

/// A resolved document retains whether its address is a URL or a local file.
#[derive(Clone)]
enum DocumentLocation {
    Remote(String),
    Local(PathBuf),
}

impl DocumentLocation {
    fn from_reference(reference: &str, source: &Self) -> Self {
        let (address, _) = split_external(reference).expect("external reference");
        if split_remote(reference).is_some() {
            return Self::Remote(address.to_string());
        }
        match source {
            Self::Local(path) => Self::Local(
                path.parent()
                    .unwrap_or_else(|| Path::new("."))
                    .join(address),
            ),
            Self::Remote(url) => {
                let (scheme, rest) = url.split_once("://").expect("HTTP(S) URL");
                let (authority, path) = rest.split_once('/').unwrap_or((rest, ""));
                let mut segments: Vec<&str> = path.split('/').collect();
                segments.pop();
                for segment in address.split('/') {
                    match segment {
                        "." | "" => {}
                        ".." => {
                            segments.pop();
                        }
                        value => segments.push(value),
                    }
                }
                Self::Remote(format!("{scheme}://{authority}/{}", segments.join("/")))
            }
        }
    }

    fn key(&self) -> String {
        match self {
            Self::Remote(url) => url.clone(),
            Self::Local(path) => slashed(path, is_separator),
        }
    }
}

/// One load's resolution state: the fetcher, the documents already retrieved,
/// and the references currently being resolved (for cycle detection).
struct Resolver<'a> {
    fetcher: &'a dyn RemoteFetcher,
    spec: &'a Path,
    documents: HashMap<String, serde_json::Value>,
    active: Vec<String>,
    imported: IndexMap<String, Schema>,
    importing: HashSet<(String, String)>,
    /// The root document's own component schema names, which a sibling file's
    /// component never displaces.
    root_schemas: HashSet<String>,
    /// The root's component schema names it declares itself rather than by a
    /// `$ref` to another document: a fetched document's component of the same
    /// name is a different type, and is registered under
    /// [`Self::remote_component_name`].
    root_declared: HashSet<String>,
    /// Each component name an import registered, and the document and pointer
    /// it came from, so a second, different schema never takes a taken name.
    registered: HashMap<String, (String, String)>,
    /// The component a schema of a joined map is, by the document and pointer
    /// that declare it (see [`Self::join_component_schemas`]).
    joined: HashMap<(String, String), String>,
    /// Each schema `$ref` naming a relative file that does not exist, typed as
    /// unknown: the referring document, the reference, and the file it names.
    missing: Vec<(DocumentLocation, String, PathBuf)>,
}

impl Resolver<'_> {
    /// Whether `source` is a document other than the root: a fetched URL, or a
    /// local file the root names. A `#/components/schemas/…` pointer inside one
    /// names that document's component, as OpenAPI resolves a relative reference
    /// from the document that contains it and as the certified pair does
    /// (issue #942).
    fn is_other_document(&self, source: &DocumentLocation) -> bool {
        match source {
            DocumentLocation::Remote(_) => true,
            DocumentLocation::Local(path) => {
                path != self.spec
                    && std::fs::canonicalize(path).ok() != std::fs::canonicalize(self.spec).ok()
            }
        }
    }

    /// Replace the `$ref` that `doc`'s `components.schemas` map holds beside its
    /// own schemas with the schemas of the map it names, in its place. A name the
    /// root declares keeps the root's schema.
    fn join_component_schemas(&mut self, doc: &mut OpenApi) -> Result<()> {
        let schemas = &doc.components.schemas;
        let Some(at) = schemas
            .get_index_of("$ref")
            .filter(|at| schemas[*at].stand_in == Some(StandIn::SchemasMap))
        else {
            return Ok(());
        };
        let reference = schemas[at].reference.clone().unwrap_or_default();
        let root = DocumentLocation::Local(self.spec.to_path_buf());
        let mut joined = IndexMap::new();
        self.join_map(&reference, &root, &mut joined, &mut HashSet::new())?;
        for (name, (mut schema, source)) in joined {
            if !schemas.contains_key(&name) {
                self.resolve_schema(&mut schema, &source)?;
                self.imported.insert(name, schema);
            }
        }
        let mut whole = std::mem::take(&mut doc.components.schemas);
        let after = whole.split_off(at + 1);
        whole.pop();
        whole.append(&mut std::mem::take(&mut self.imported));
        whole.extend(after);
        doc.components.schemas = whole;
        self.root_schemas = doc.components.schemas.keys().cloned().collect();
        Ok(())
    }

    /// Collect the schemas of the map `reference` names, and of the map that one
    /// names in turn, each with the document declaring it.
    fn join_map(
        &mut self,
        reference: &str,
        source: &DocumentLocation,
        joined: &mut IndexMap<String, (Schema, DocumentLocation)>,
        seen: &mut HashSet<(String, String)>,
    ) -> Result<()> {
        let (_, fragment) = split_external(reference).expect("the loader kept an external one");
        let location = DocumentLocation::from_reference(reference, source);
        if !seen.insert((location.key(), fragment.to_string())) {
            return Ok(());
        }
        let node = pointer(self.document(&location, reference)?, fragment)
            .cloned()
            .ok_or_else(|| {
                self.error(
                    reference,
                    "the referenced document has no component schemas at that pointer",
                )
            })?;
        let components: crate::openapi::Components = self.deserialize_object(
            serde_json::json!({ "schemas": node }),
            reference,
            "a map of component schemas",
        )?;
        for (name, schema) in components.schemas {
            if schema.stand_in == Some(StandIn::SchemasMap) {
                let next = schema.reference.unwrap_or_default();
                self.join_map(&next, &location, joined, seen)?;
                continue;
            }
            self.joined
                .insert((location.key(), format!("{fragment}/{name}")), name.clone());
            joined
                .entry(name)
                .or_insert_with(|| (schema, location.clone()));
        }
        Ok(())
    }

    /// The component a schema `reference`, written in `source`, names in a joined
    /// map.
    fn joined_component(&self, reference: &str, source: &DocumentLocation) -> Option<&String> {
        if self.joined.is_empty() {
            return None;
        }
        let (location, fragment) = match reference.strip_prefix('#') {
            Some(fragment) => (source.clone(), fragment),
            None => (
                DocumentLocation::from_reference(reference, source),
                split_external(reference)?.1,
            ),
        };
        self.joined.get(&(location.key(), fragment.to_string()))
    }

    /// Reference targets are objects; serde's defaulted structs also accept
    /// empty arrays, so check the document shape before typed deserialization.
    fn deserialize_object<T: serde::de::DeserializeOwned>(
        &self,
        node: serde_json::Value,
        reference: &str,
        kind: &str,
    ) -> Result<T> {
        if !node.is_object() {
            return Err(self.error(reference, &format!("not {kind}: expected an object")));
        }
        serde_json::from_value(node)
            .map_err(|error| self.error(reference, &format!("not {kind}: {error}")))
    }

    fn resolve_path_item(&mut self, item: &mut PathItem, source: &DocumentLocation) -> Result<()> {
        let mut source_path = source.clone();
        if let Some(reference) = item.reference.clone() {
            if let Some((_, fragment)) = split_external(&reference) {
                source_path = DocumentLocation::from_reference(&reference, source);
                // Fern drops a Path Item whose relative sibling file is absent
                // (the CyberArk corpus pins this). A present sibling still
                // resolves, and other missing reference kinds remain errors.
                if let DocumentLocation::Local(file) = &source_path {
                    if matches!(std::fs::metadata(file), Err(error) if error.kind() == std::io::ErrorKind::NotFound)
                    {
                        *item = PathItem::default();
                        return Ok(());
                    }
                }
                let node = pointer(self.document(&source_path, &reference)?, fragment)
                    .cloned()
                    .ok_or_else(|| {
                        self.error(
                            &reference,
                            "the referenced document has no Path Item at that pointer",
                        )
                    })?;
                *item = self.deserialize_object(node, &reference, "a Path Item")?;
            }
        }
        for parameter in &mut item.parameters {
            self.resolve_parameter(parameter, &source_path)?;
        }
        for slot in item.operation_slots() {
            if let Some(operation) = slot.as_mut() {
                for parameter in &mut operation.parameters {
                    self.resolve_parameter(parameter, &source_path)?;
                }
                for response in operation.responses.values_mut() {
                    self.resolve_response(response, &source_path)?;
                }
            }
        }
        let mut failure = None;
        for_each_path_item_schema(item, &mut |schema| {
            if failure.is_none() {
                if let Err(error) = self.resolve_schema(schema, &source_path) {
                    failure = Some(error);
                }
            }
        });
        if let Some(error) = failure {
            return Err(error);
        }
        Ok(())
    }

    /// The Security Scheme Object a `components.securitySchemes` Reference Object
    /// names in another local document, which Fern imports under the referencing
    /// key exactly as it does an in-document one. A reference inside that document
    /// is followed relative to it, so a chain ending in a declaration resolves.
    /// `None` leaves the entry as written: an in-document or absolute-URL
    /// reference, a cycle, or a target that is not a Security Scheme Object. A
    /// relative document that is absent never reaches here, because
    /// `unresolved-reference` has already refused it.
    fn resolve_security_scheme(&mut self, scheme: &SecurityScheme) -> Option<SecurityScheme> {
        let mut reference = scheme.reference.clone()?;
        if split_external(&reference).is_none() || split_remote(&reference).is_some() {
            return None;
        }
        let mut source = DocumentLocation::Local(self.spec.to_path_buf());
        let mut seen = HashSet::new();
        loop {
            let location = if reference.starts_with('#') {
                source.clone()
            } else if split_remote(&reference).is_some() {
                return None;
            } else {
                DocumentLocation::from_reference(&reference, &source)
            };
            if !seen.insert((location.key(), reference.clone())) {
                return None;
            }
            let fragment = reference
                .split_once('#')
                .map_or("", |(_, fragment)| fragment);
            let node = pointer(self.document(&location, &reference).ok()?, fragment)?.clone();
            let resolved: SecurityScheme = self
                .deserialize_object(node, &reference, "a security scheme")
                .ok()?;
            let Some(next) = resolved.reference.clone() else {
                return Some(resolved);
            };
            source = location;
            reference = next;
        }
    }

    /// A Response Object another local document declares
    /// (`./components.yml#/components/responses/NotFound`), read from that file
    /// with every schema in it resolved from that file, so the file's own
    /// `#/components/schemas/…` pointers name its components (issue #942). An
    /// in-document or absolute-URL reference is left as written.
    fn resolve_response(
        &mut self,
        response: &mut crate::openapi::Response,
        source: &DocumentLocation,
    ) -> Result<()> {
        self.resolve_response_chain(response, source, &mut HashSet::new())
    }

    /// [`Self::resolve_response`], following a chain of Response Objects that
    /// each name another file's; `seen` holds the chain's references, so one
    /// naming a response already on it is an actionable error, not a loop.
    fn resolve_response_chain(
        &mut self,
        response: &mut crate::openapi::Response,
        source: &DocumentLocation,
        seen: &mut HashSet<(String, String)>,
    ) -> Result<()> {
        let Some(reference) = response.reference.clone() else {
            return Ok(());
        };
        if split_remote(&reference).is_some() {
            return Ok(());
        }
        // A local pointer names the containing document's response: the root's
        // is left to `normalize_responses`, a sibling's is read from it.
        let (path, fragment) = match split_external(&reference) {
            Some((_, fragment)) => (
                DocumentLocation::from_reference(&reference, source),
                fragment.to_string(),
            ),
            None if self.is_other_document(source) => match reference.strip_prefix('#') {
                Some(fragment) => (source.clone(), fragment.to_string()),
                None => return Ok(()),
            },
            None => return Ok(()),
        };
        let fragment = fragment.as_str();
        if !seen.insert((path.key(), fragment.to_string())) {
            return Err(self.error(
                &reference,
                "the response references form a cycle; point one of them at a Response Object",
            ));
        }
        let node = pointer(self.document(&path, &reference)?, fragment)
            .cloned()
            .ok_or_else(|| {
                self.error(
                    &reference,
                    "the referenced document has no response at that pointer",
                )
            })?;
        let mut resolved: crate::openapi::Response =
            self.deserialize_object(node, &reference, "a response")?;
        if resolved.reference.is_some() {
            self.resolve_response_chain(&mut resolved, &path, seen)?;
        }
        for media in resolved.content.values_mut() {
            if let Some(schema) = &mut media.schema {
                self.resolve_schema(schema, &path)?;
            }
        }
        *response = resolved;
        Ok(())
    }

    fn resolve_parameter(
        &mut self,
        parameter: &mut Parameter,
        source: &DocumentLocation,
    ) -> Result<()> {
        let Some(reference) = parameter.reference.clone() else {
            return Ok(());
        };
        let Some((_, fragment)) = split_external(&reference) else {
            return Ok(());
        };
        let path = DocumentLocation::from_reference(&reference, source);
        let node = pointer(self.document(&path, &reference)?, fragment)
            .cloned()
            .ok_or_else(|| {
                self.error(
                    &reference,
                    "the referenced document has no parameter at that pointer",
                )
            })?;
        *parameter = self.deserialize_object(node, &reference, "a parameter")?;
        Ok(())
    }

    /// Resolve `schema` in place, then every schema nested inside it.
    fn resolve_schema(&mut self, schema: &mut Schema, source: &DocumentLocation) -> Result<()> {
        if let Some(reference) = schema.reference.clone() {
            if let Some(name) = self.joined_component(&reference, source) {
                schema.reference = Some(format!("#/components/schemas/{name}"));
                return Ok(());
            }
            // A component pointer in a fetched document names that document's
            // component. Only a pointer the defining document actually carries
            // is promoted; legacy fragments absent there keep the root fallback.
            if self.is_other_document(source) {
                if let Some(fragment) = reference.strip_prefix('#') {
                    if let Some(name) = fragment
                        .strip_prefix("/components/schemas/")
                        .filter(|name| !name.is_empty() && !name.contains('/'))
                    {
                        if pointer(self.document(source, &reference)?, fragment).is_some() {
                            let name = self.remote_component_name(source, name);
                            self.import_pointer_at_path(source, &name, fragment, None, &reference)?;
                            schema.reference = Some(format!("#/components/schemas/{name}"));
                            return Ok(());
                        }
                    }
                    // A sibling file's own `#/schemas/ErrorResponse` names that
                    // file's definition, imported under its last segment.
                    if let (DocumentLocation::Local(_), Some(name)) =
                        (source, container_member(fragment))
                    {
                        if !self.root_schemas.contains(name)
                            && pointer(self.document(source, &reference)?, fragment).is_some()
                        {
                            let name = self.definition_name(source, fragment, name);
                            self.import_pointer_at_path(source, &name, fragment, None, &reference)?;
                            schema.reference = Some(format!("#/components/schemas/{name}"));
                            return Ok(());
                        }
                    }
                }
            }
            if split_external(&reference).is_some() {
                // A schema naming a relative file that is absent is unknown to
                // Fern, which generates the rest of the document: NDW's sibling
                // component pointer and enveloper's whole-file references.
                if self.missing_local_file(&reference, source) {
                    *schema = Schema::default();
                    return Ok(());
                }
                if let Some(name) = self.import_remote_property(&reference, source)? {
                    schema.reference = Some(format!("#/components/schemas/{name}"));
                    return Ok(());
                }
                if let Some(name) = self.import_external_component(&reference, source)? {
                    schema.reference = Some(format!("#/components/schemas/{name}"));
                    return Ok(());
                }
                if let Some(name) = self.import_named_schema(&reference, source)? {
                    schema.reference = Some(format!("#/components/schemas/{name}"));
                    return Ok(());
                }
                if let Some(name) = self.import_external_document(&reference, source)? {
                    schema.reference = Some(format!("#/components/schemas/{name}"));
                    return Ok(());
                }
                *schema = self.resolve_reference(&reference, source)?;
                return Ok(());
            }
        }
        for property in schema.properties.values_mut() {
            self.resolve_schema(property, source)?;
        }
        if let Some(items) = &mut schema.items {
            self.resolve_schema(items, source)?;
        }
        if let Some(AdditionalProperties::Schema(value)) = &mut schema.additional_properties {
            self.resolve_schema(value, source)?;
        }
        for members in [&mut schema.one_of, &mut schema.any_of, &mut schema.all_of] {
            for member in members.iter_mut().flatten() {
                self.resolve_schema(member, source)?;
            }
        }
        Ok(())
    }

    /// An external document's component schema (`../components.yaml#/components/schemas/ErrorResponse`)
    /// is imported as the component it names, as Fern imports it, with each
    /// component of that file it points at imported beside it: HuaTuo's node and
    /// server descriptions share `ErrorResponse`, `Error`, `ErrorCode` and
    /// `ObservationScope` this way. A name the root document already declares is
    /// not displaced: a fetched document's component of that name is registered
    /// under [`Self::remote_component_name`], and a sibling file's is inlined.
    fn import_external_component(
        &mut self,
        reference: &str,
        source: &DocumentLocation,
    ) -> Result<Option<String>> {
        let Some((_, fragment)) = split_external(reference) else {
            return Ok(None);
        };
        if matches!(source, DocumentLocation::Remote(_)) {
            return Ok(None);
        }
        let Some(name) = fragment.strip_prefix("/components/schemas/") else {
            return Ok(None);
        };
        if name.is_empty() || name.contains('/') {
            return Ok(None);
        }
        let path = DocumentLocation::from_reference(reference, source);
        let name = self.remote_component_name(&path, name);
        if self.root_schemas.contains(&name) {
            return Ok(None);
        }
        self.import_pointer_at_path(&path, &name, fragment, None, reference)
    }

    /// The component name a fetched document's `#/components/schemas/<name>`
    /// is registered under. Fern keeps a fetched component apart from a root
    /// component of the same name by prefixing the pointer segment above it —
    /// `Schemas{name}` — and points the fetched document's own references at
    /// that name, as the certified pair was measured to on the spec pool's
    /// `lqepoch/market-data-platform` document, whose root and fetched
    /// `trading-core` contract both declare `UtcTimestamp` and `BarsResponseV1`.
    /// A root key that is itself a `$ref` into another document is not a
    /// declaration of its own (Helios's aliases), and a sibling file keeps the
    /// bare name, as before.
    fn remote_component_name(&self, path: &DocumentLocation, name: &str) -> String {
        if matches!(path, DocumentLocation::Remote(_)) && self.root_declared.contains(name) {
            format!("Schemas{name}")
        } else {
            name.to_string()
        }
    }

    /// The component name the definition at `fragment` (`/$defs/governedJson`) of a
    /// sibling file is registered under, claiming it for that definition. Where
    /// another definition took the name first, the pointer segments above it are
    /// prefixed one at a time, nearest first, and then the file's own name:
    /// OpenSlack's two plan schemas each define `governedJson`, and the certified
    /// pair's second is `DefsGovernedJson`; a third file's was measured as
    /// `PlanNoteV1SchemaDefsGovernedJson`.
    ///
    /// A root component that already has the prefixed name is replaced by the
    /// definition, as the pair replaces it: a known Fern bug crozier matches.
    fn definition_name(&mut self, path: &DocumentLocation, fragment: &str, name: &str) -> String {
        let identity = (path.key(), fragment.to_string());
        let document = identity.0.rsplit(['/', '\\']).next().unwrap_or_default();
        let stem = document.rsplit_once('.').map_or(document, |(stem, _)| stem);
        let mut prefixes = fragment
            .rsplit('/')
            .skip(1)
            .filter(|segment| !segment.is_empty())
            .chain([stem])
            .map(crate::naming::class_name)
            .collect::<Vec<_>>()
            .into_iter();
        let mut candidate = name.to_string();
        while self
            .registered
            .get(&candidate)
            .is_some_and(|taken| *taken != identity)
        {
            let Some(prefix) = prefixes.next() else {
                break;
            };
            let mut letters = candidate.chars();
            let upper = letters.next().map(|first| first.to_ascii_uppercase());
            candidate = prefix.chars().chain(upper).chain(letters).collect();
        }
        self.registered.insert(candidate.clone(), identity);
        candidate
    }

    /// An absolute-URL pointer *into* a fetched component's properties
    /// (`…/openapi.json#/components/schemas/BarsRequestV1/properties/start`) is
    /// imported as a component named after its last segment (`start`, the class
    /// `Start`), carrying the property schema and its description, as the
    /// certified pair was measured to on the spec pool's
    /// `lqepoch/market-data-platform` query parameters. An in-document property
    /// pointer is instead copied where it is used (see
    /// `openapi::normalize_schema_pointer_refs`). A name the root document or an
    /// earlier, different import already holds keeps the inline copy: Fern's
    /// name for that collision is unmeasured.
    fn import_remote_property(
        &mut self,
        reference: &str,
        source: &DocumentLocation,
    ) -> Result<Option<String>> {
        let Some((_, fragment)) = split_remote(reference) else {
            return Ok(None);
        };
        let Some((component, property)) = fragment
            .strip_prefix("/components/schemas/")
            .and_then(|rest| rest.split_once("/properties/"))
        else {
            return Ok(None);
        };
        if component.is_empty()
            || component.contains('/')
            || property.is_empty()
            || property.contains('/')
            || property.contains('~')
        {
            return Ok(None);
        }
        let path = DocumentLocation::from_reference(reference, source);
        let identity = (path.key(), fragment.to_string());
        if self.root_schemas.contains(property)
            || self
                .registered
                .get(property)
                .is_some_and(|taken| *taken != identity)
        {
            return Ok(None);
        }
        self.import_pointer_at_path(&path, property, fragment, None, reference)
    }

    /// A sibling schema file often holds several named definitions at its top
    /// level. Fern imports the named target and its local dependencies as types.
    fn import_named_schema(
        &mut self,
        reference: &str,
        source: &DocumentLocation,
    ) -> Result<Option<String>> {
        let Some((_, fragment)) = split_external(reference) else {
            return Ok(None);
        };
        // Absolute-URL schema fragments have Helios's root-document pointer
        // semantics. Only relative files promote their named local definitions.
        if split_remote(reference).is_some() {
            return Ok(None);
        }
        let path = DocumentLocation::from_reference(reference, source);
        // `./shared_definitions.yaml#/schemas/GUID` names a definition grouped
        // under one container key; Fern imports it as `GUID` (cloudfoundry's
        // app-autoscaler). A name the root already declares stays inlined.
        if let (DocumentLocation::Local(_), Some(name)) = (&path, container_member(fragment)) {
            if self.root_schemas.contains(name) {
                return Ok(None);
            }
            let name = self.definition_name(&path, fragment, name);
            return self.import_pointer_at_path(&path, &name, fragment, None, reference);
        }
        let Some(name) = fragment.strip_prefix('/') else {
            return Ok(None);
        };
        if name.is_empty() || name.contains('/') {
            return Ok(None);
        }
        self.import_named_schema_at_path(&path, name, reference)
    }

    fn import_named_schema_at_path(
        &mut self,
        path: &DocumentLocation,
        name: &str,
        reference: &str,
    ) -> Result<Option<String>> {
        self.import_pointer_at_path(path, name, &format!("/{name}"), None, reference)
    }

    /// A reference naming a whole external JSON Schema document — MockServer's
    /// `$ref: http://json-schema.org/draft-04/schema` — is that document imported
    /// as one component named after its file (`schema`), as Fern names it, with
    /// each `#/definitions/<name>` it points at imported beside it and `#` read as
    /// the document itself. A reference into a fragment keeps Helios's
    /// root-document pointer semantics instead. Local copies use the same
    /// import and naming rules as their remote originals.
    fn import_external_document(
        &mut self,
        reference: &str,
        source: &DocumentLocation,
    ) -> Result<Option<String>> {
        let Some((address, fragment)) = split_external(reference) else {
            return Ok(None);
        };
        if !(fragment.is_empty() || fragment == "/") {
            return Ok(None);
        }
        let file = address.rsplit('/').next().unwrap_or_default();
        // Only the last extension goes: `governed-plan.v1.schema.json` is the
        // component `governed-plan.v1.schema`, so `GovernedPlanV1Schema`.
        let name = file.rsplit_once('.').map_or(file, |(stem, _)| stem);
        if name.is_empty() {
            return Ok(None);
        }
        let path = DocumentLocation::from_reference(reference, source);
        self.import_pointer_at_path(&path, name, "", Some(name), reference)
    }

    /// Import the schema at `fragment` of the document at `path` as the component
    /// `name`, importing each local definition it points at beside it. Where the
    /// document is imported whole (`document` names its component), `#` is that
    /// component and `#/definitions/<name>` a definition.
    fn import_pointer_at_path(
        &mut self,
        path: &DocumentLocation,
        name: &str,
        fragment: &str,
        document: Option<&str>,
        reference: &str,
    ) -> Result<Option<String>> {
        let Some(node) = pointer(self.document(path, reference)?, fragment).cloned() else {
            return Ok(None);
        };
        let identity = (path.key(), name.to_string());
        if self.imported.contains_key(name) || !self.importing.insert(identity.clone()) {
            return Ok(Some(name.to_string()));
        }
        self.registered
            .entry(name.to_string())
            .or_insert_with(|| (path.key(), fragment.to_string()));
        let mut schema: Schema = self.deserialize_object(node, reference, "a schema")?;
        let mut locals: Vec<(String, String)> = Vec::new();
        let component_name = |local: &str| self.remote_component_name(path, local);
        for_each_schema_in(&mut schema, &mut |node| {
            let Some(value) = node.reference.as_deref() else {
                return;
            };
            if let Some(document) = document {
                if value == "#" || value == "#/" {
                    node.reference = Some(format!("#/components/schemas/{document}"));
                    return;
                }
                if let Some(local) = value.strip_prefix("#/definitions/") {
                    if !local.is_empty() && !local.contains('/') {
                        locals.push((local.to_string(), format!("/definitions/{local}")));
                        node.reference = Some(format!("#/components/schemas/{local}"));
                    }
                    return;
                }
            }
            // Inside a sibling file's component, its own component pointers name
            // components of that file.
            if fragment.starts_with("/components/schemas/") {
                if let Some(local) = value.strip_prefix("#/components/schemas/") {
                    if !local.is_empty() && !local.contains('/') {
                        let name = component_name(local);
                        locals.push((name.clone(), format!("/components/schemas/{local}")));
                        node.reference = Some(format!("#/components/schemas/{name}"));
                    }
                    return;
                }
            }
            if let Some(local) = value.strip_prefix("#/") {
                if !local.is_empty() && !local.contains('/') {
                    locals.push((local.to_string(), format!("/{local}")));
                    node.reference = Some(format!("#/components/schemas/{local}"));
                }
            }
        });
        for (local, local_fragment) in locals {
            // Keep the document location as a path. Turning it into a `$ref`
            // would put a Windows drive prefix in the reference string.
            self.import_pointer_at_path(path, &local, &local_fragment, document, reference)?;
        }
        self.resolve_schema(&mut schema, path)?;
        self.imported.insert(name.to_string(), schema);
        self.importing.remove(&identity);
        Ok(Some(name.to_string()))
    }

    /// Whether `reference`, written in `source`, names a relative file that does
    /// not exist, recording it for [`Self::missing_file_warnings`] when it does.
    /// A remote address, or a file that exists but cannot be read, is not
    /// missing: its fetch or read reports its own error.
    fn missing_local_file(&mut self, reference: &str, source: &DocumentLocation) -> bool {
        if split_external(reference).is_none() || split_remote(reference).is_some() {
            return false;
        }
        let DocumentLocation::Local(file) = DocumentLocation::from_reference(reference, source)
        else {
            return false;
        };
        let absent = matches!(
            std::fs::metadata(&file),
            Err(error) if error.kind() == std::io::ErrorKind::NotFound
        );
        if absent
            && !self.missing.iter().any(|(document, written, _)| {
                document.key() == source.key() && written == reference
            })
        {
            let file = file
                .components()
                .filter(|part| !matches!(part, std::path::Component::CurDir))
                .collect();
            self.missing
                .push((source.clone(), reference.to_string(), file));
        }
        absent
    }

    /// One line per missing file a schema `$ref` names: the referring document,
    /// the JSON pointer of each `$ref` writing it there, and the file.
    fn missing_file_warnings(&mut self) -> Vec<String> {
        let missing = std::mem::take(&mut self.missing);
        let mut warnings = Vec::new();
        for (document, reference, file) in missing {
            let parsed = match &document {
                DocumentLocation::Local(path) if path == self.spec => std::fs::read_to_string(path)
                    .ok()
                    .and_then(|text| crate::yaml::from_str::<serde_json::Value>(&text).ok()),
                _ => self.documents.get(&document.key()).cloned(),
            };
            let mut pointers = Vec::new();
            if let Some(parsed) = &parsed {
                reference_pointers(parsed, &reference, String::new(), &mut pointers);
            }
            let location = if pointers.is_empty() {
                document.key()
            } else {
                format!("{}#{}", document.key(), pointers.join(", #"))
            };
            warnings.push(format!(
                "{location}: $ref `{reference}` names {}, which does not exist; \
                 that schema is typed as unknown (`typing.Any`), as Fern types it",
                file.display()
            ));
        }
        warnings
    }

    /// Fetch, locate and fully resolve the schema `reference` names.
    fn resolve_reference(&mut self, reference: &str, source: &DocumentLocation) -> Result<Schema> {
        // A reference cycle across documents has no name to emit, so it degrades
        // to the unknown type — the same shape an unresolvable local pointer
        // takes — rather than recursing forever.
        if self.active.iter().any(|active| active == reference) {
            return Ok(Schema::default());
        }
        let (_, fragment) =
            split_external(reference).expect("caller checked the reference is external");
        let path = DocumentLocation::from_reference(reference, source);
        let node = pointer(self.document(&path, reference)?, fragment).cloned();
        let node = node.ok_or_else(|| {
            self.error(
                reference,
                "the referenced document has no node at that pointer",
            )
        })?;
        let mut resolved: Schema = self.deserialize_object(node, reference, "a schema")?;
        self.active.push(reference.to_string());
        let nested = self.resolve_schema(&mut resolved, &path);
        self.active.pop();
        nested?;
        Ok(resolved)
    }

    /// The parsed document at `url`, fetched once per load. YAML is a superset of
    /// JSON, so one parser reads both `.yaml` and `.json` references.
    fn document(&mut self, path: &DocumentLocation, reference: &str) -> Result<&serde_json::Value> {
        let key = path.key();
        if !self.documents.contains_key(&key) {
            let text = match path {
                DocumentLocation::Remote(url) => self
                    .fetcher
                    .fetch(url)
                    .map_err(|message| self.error(reference, &message))?,
                DocumentLocation::Local(file) => {
                    std::fs::read_to_string(file).map_err(|error| {
                        self.error(
                            reference,
                            // Fern prints `Failed to resolve <reference>` and writes
                            // its empty SDK (`missing-sibling-parameter` shape).
                            &format!(
                                "unresolved-reference: could not read {}: {error}",
                                file.display()
                            ),
                        )
                    })?
                }
            };
            let value = crate::yaml::from_str(&text)
                .map_err(|error| self.error(reference, &format!("could not parse it: {error}")))?;
            self.documents.insert(key.clone(), value);
        }
        Ok(&self.documents[&key])
    }

    fn error(&self, reference: &str, message: &str) -> Error {
        Error::RemoteRef {
            path: self.spec.to_path_buf(),
            reference: reference.to_string(),
            message: message.to_string(),
        }
    }
}

/// The JSON pointer (RFC 6901) of every `$ref` in `node` whose value is
/// `reference`, in document order.
fn reference_pointers(
    node: &serde_json::Value,
    reference: &str,
    at: String,
    found: &mut Vec<String>,
) {
    let escape = |key: &str| key.replace('~', "~0").replace('/', "~1");
    match node {
        serde_json::Value::Object(mapping) => {
            if mapping.get("$ref").and_then(serde_json::Value::as_str) == Some(reference) {
                found.push(at.clone());
            }
            for (key, child) in mapping {
                reference_pointers(child, reference, format!("{at}/{}", escape(key)), found);
            }
        }
        serde_json::Value::Array(items) => {
            for (index, child) in items.iter().enumerate() {
                reference_pointers(child, reference, format!("{at}/{index}"), found);
            }
        }
        _ => {}
    }
}

/// The member name of a two-segment pointer into one container of a sibling
/// file (`/schemas/GUID` is `GUID`), the shape Fern imports under that name.
/// `components` holds containers rather than schemas, and an escaped segment
/// is no plain name, so neither qualifies.
fn container_member(fragment: &str) -> Option<&str> {
    let (container, name) = fragment.strip_prefix('/')?.split_once('/')?;
    let plain = |segment: &str| !segment.is_empty() && !segment.contains(['/', '~']);
    (plain(container) && plain(name) && container != "components").then_some(name)
}

/// Walk a JSON pointer (RFC 6901) into a parsed document. An empty pointer is
/// the document itself.
fn pointer<'a>(document: &'a serde_json::Value, fragment: &str) -> Option<&'a serde_json::Value> {
    let mut node = document;
    for segment in fragment.split('/').skip_while(|segment| segment.is_empty()) {
        let key = segment.replace("~1", "/").replace("~0", "~");
        node = match node {
            serde_json::Value::Object(map) => map.get(&key)?,
            serde_json::Value::Array(items) => items.get(key.parse::<usize>().ok()?)?,
            _ => return None,
        };
    }
    Some(node)
}

/// `path` as a reference writes it: `/` between its segments, wherever
/// `is_separator` holds. A `\` that separates nothing (a legal character of a
/// file name on Unix) stays.
fn slashed(path: &Path, is_separator: fn(char) -> bool) -> String {
    let path = path.to_string_lossy();
    path.split(is_separator).collect::<Vec<_>>().join("/")
}

#[cfg(test)]
mod tests {
    use super::*;

    /// A fetcher backed by an in-memory URL → document map, recording what was
    /// asked for so the tests can assert each document is fetched once.
    struct FakeFetcher {
        documents: HashMap<String, String>,
        fetched: std::cell::RefCell<Vec<String>>,
    }

    impl FakeFetcher {
        fn new(documents: &[(&str, &str)]) -> Self {
            Self {
                documents: documents
                    .iter()
                    .map(|(url, body)| ((*url).to_string(), (*body).to_string()))
                    .collect(),
                fetched: std::cell::RefCell::new(Vec::new()),
            }
        }
    }

    impl RemoteFetcher for FakeFetcher {
        fn fetch(&self, url: &str) -> std::result::Result<String, String> {
            self.fetched.borrow_mut().push(url.to_string());
            self.documents
                .get(url)
                .cloned()
                .ok_or_else(|| format!("no such document {url}"))
        }
    }

    fn parse(spec: &str) -> OpenApi {
        crate::yaml::from_str(spec).expect("valid spec")
    }

    fn resolved(spec: &str, documents: &[(&str, &str)]) -> (OpenApi, Vec<String>) {
        let fetcher = FakeFetcher::new(documents);
        let mut doc = parse(spec);
        resolve(&mut doc, &fetcher, Path::new("spec.yml")).expect("resolvable spec");
        let fetched = fetcher.fetched.borrow().clone();
        (doc, fetched)
    }

    const REMOTE: &str = "https://example.test/schemas.yaml";

    #[test]
    fn a_component_schema_becomes_the_referenced_document_s_schema() {
        let (doc, fetched) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    address:
      $ref: {REMOTE}#/address
"#
            ),
            &[(REMOTE, "address:\n  type: string\n  pattern: '^0x'\n")],
        );
        let address = &doc.components.schemas["address"];
        assert_eq!(address.reference, None);
        assert_eq!(
            address.ty.as_ref().and_then(|t| t.primary()),
            Some("string")
        );
        assert_eq!(fetched, vec![REMOTE.to_string()]);
    }

    #[test]
    fn a_fetched_schema_takes_its_pointer_s_name_and_the_local_key_aliases_it() {
        let (doc, _) = resolved(
            &format!(
                r##"
openapi: 3.0.0
components:
  schemas:
    TransactionReceipt:
      $ref: {REMOTE}#/ReceiptInfo
    Receipts:
      type: array
      items:
        $ref: "#/components/schemas/TransactionReceipt"
"##
            ),
            &[(
                REMOTE,
                "ReceiptInfo:\n  type: object\n  properties:\n    status:\n      type: string\n",
            )],
        );
        // The fetched schema is declared under the name its pointer ends with...
        assert!(doc.components.schemas["ReceiptInfo"]
            .properties
            .contains_key("status"));
        // ...the local key stays as an alias to it...
        assert_eq!(
            doc.components.schemas["TransactionReceipt"]
                .reference
                .as_deref(),
            Some("#/components/schemas/ReceiptInfo")
        );
        // ...and every other reference to the local key names the fetched schema.
        assert_eq!(
            doc.components.schemas["Receipts"]
                .items
                .as_ref()
                .and_then(|items| items.reference.as_deref()),
            Some("#/components/schemas/ReceiptInfo")
        );
    }

    #[test]
    fn a_pointer_name_the_document_already_declares_keeps_the_schema_in_place() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    Alias:
      $ref: {REMOTE}#/Taken
    Taken:
      type: boolean
"#
            ),
            &[(REMOTE, "Taken:\n  type: string\n")],
        );
        assert_eq!(
            doc.components.schemas["Alias"]
                .ty
                .as_ref()
                .and_then(|t| t.primary()),
            Some("string")
        );
        assert_eq!(
            doc.components.schemas["Taken"]
                .ty
                .as_ref()
                .and_then(|t| t.primary()),
            Some("boolean")
        );
    }

    #[test]
    fn resolution_is_transitive_across_documents() {
        let other = "https://example.test/other.yaml";
        let (doc, fetched) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    wrapper:
      $ref: {REMOTE}#/wrapper
"#
            ),
            &[
                (REMOTE, &format!("wrapper:\n  $ref: {other}#/leaf\n")),
                (other, "leaf:\n  type: integer\n"),
            ],
        );
        assert_eq!(
            doc.components.schemas["wrapper"]
                .ty
                .as_ref()
                .and_then(|t| t.primary()),
            Some("integer")
        );
        assert_eq!(fetched, vec![REMOTE.to_string(), other.to_string()]);
    }

    #[test]
    fn a_relative_ref_inside_a_remote_document_uses_that_documents_url() {
        let root_url = "https://example.test/api/schemas/root.yml";
        let leaf_url = "https://example.test/api/common/leaf.yml";
        let (doc, fetched) = resolved(
            &format!(
                "openapi: 3.0.3\ncomponents:\n  schemas:\n    Wrapper:\n      $ref: {root_url}#/Wrapper\n"
            ),
            &[
                (
                    root_url,
                    "Wrapper:\n  properties:\n    leaf:\n      $ref: ../common/leaf.yml#/components/schemas/Leaf\n",
                ),
                (
                    leaf_url,
                    "components:\n  schemas:\n    Leaf:\n      type: integer\n",
                ),
            ],
        );
        assert_eq!(
            doc.components.schemas["Wrapper"].properties["leaf"]
                .ty
                .as_ref()
                .and_then(|ty| ty.primary()),
            Some("integer")
        );
        assert_eq!(fetched, vec![root_url.to_string(), leaf_url.to_string()]);
    }

    #[test]
    fn an_external_component_inside_a_remote_document_keeps_its_inline_identity() {
        let leaf_url = "https://example.test/leaf.yml";
        let (doc, fetched) = resolved(
            &format!(
                "openapi: 3.0.3\ncomponents:\n  schemas:\n    Wrapper:\n      $ref: {REMOTE}#/Wrapper\n"
            ),
            &[
                (
                    REMOTE,
                    &format!(
                        "Wrapper:\n  properties:\n    leaf:\n      $ref: {leaf_url}#/components/schemas/Leaf\n"
                    ),
                ),
                (leaf_url, "components:\n  schemas:\n    Leaf:\n      type: integer\n"),
            ],
        );
        let leaf = &doc.components.schemas["Wrapper"].properties["leaf"];
        assert!(leaf.reference.is_none());
        assert_eq!(
            leaf.ty.as_ref().and_then(|ty| ty.primary()),
            Some("integer")
        );
        assert!(!doc.components.schemas.contains_key("Leaf"));
        assert_eq!(fetched, vec![REMOTE.to_string(), leaf_url.to_string()]);
    }

    #[test]
    fn each_referenced_document_is_fetched_once_however_many_refs_name_it() {
        let (doc, fetched) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    a:
      $ref: {REMOTE}#/a
    b:
      $ref: {REMOTE}#/b
    c:
      $ref: {REMOTE}#/a
"#
            ),
            &[(REMOTE, "a:\n  type: string\nb:\n  type: boolean\n")],
        );
        assert_eq!(doc.components.schemas.len(), 3);
        assert_eq!(fetched, vec![REMOTE.to_string()]);
    }

    #[test]
    fn a_local_pointer_inside_a_fetched_schema_is_left_for_the_root_document() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    addresses:
      $ref: {REMOTE}#/addresses
    Address:
      type: string
"#
            ),
            &[(
                REMOTE,
                "addresses:\n  type: array\n  items:\n    $ref: '#/components/schemas/Address'\n",
            )],
        );
        let items = doc.components.schemas["addresses"]
            .items
            .as_ref()
            .expect("array items");
        assert_eq!(
            items.reference.as_deref(),
            Some("#/components/schemas/Address")
        );
    }

    #[test]
    fn a_remote_ref_nested_in_a_composition_resolves() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    Either:
      oneOf:
        - $ref: {REMOTE}#/left
        - type: string
"#
            ),
            &[(REMOTE, "left:\n  type: number\n")],
        );
        let variants = doc.components.schemas["Either"]
            .one_of
            .as_ref()
            .expect("oneOf variants");
        assert_eq!(
            variants[0].ty.as_ref().and_then(|t| t.primary()),
            Some("number")
        );
    }

    #[test]
    fn remote_refs_resolve_in_parameters_bodies_and_responses() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
paths:
  /items:
    parameters:
      - name: shared
        in: query
        schema:
          $ref: {REMOTE}#/leaf
    post:
      parameters:
        - name: filter
          in: query
          schema:
            $ref: {REMOTE}#/leaf
      requestBody:
        content:
          application/json:
            schema:
              $ref: {REMOTE}#/leaf
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: {REMOTE}#/leaf
components:
  parameters:
    Reusable:
      name: reusable
      in: query
      schema:
        $ref: {REMOTE}#/leaf
  requestBodies:
    Body:
      content:
        application/json:
          schema:
            $ref: {REMOTE}#/leaf
  responses:
    Ok:
      description: ok
      content:
        application/json:
          schema:
            $ref: {REMOTE}#/leaf
"#
            ),
            &[(REMOTE, "leaf:\n  type: string\n")],
        );
        let item = &doc.paths["/items"];
        let is_leaf =
            |schema: &Schema| schema.ty.as_ref().and_then(|t| t.primary()) == Some("string");
        assert!(is_leaf(
            item.parameters[0]
                .schema
                .as_ref()
                .expect("path parameter schema")
        ));
        let post = item.post.as_ref().expect("post operation");
        assert!(is_leaf(
            post.parameters[0]
                .schema
                .as_ref()
                .expect("operation parameter schema")
        ));
        assert!(is_leaf(
            post.request_body.as_ref().expect("request body").content["application/json"]
                .schema
                .as_ref()
                .expect("body schema")
        ));
        assert!(is_leaf(
            post.responses["200"].content["application/json"]
                .schema
                .as_ref()
                .expect("response schema")
        ));
        assert!(is_leaf(
            doc.components.parameters["Reusable"]
                .schema
                .as_ref()
                .expect("component parameter schema")
        ));
        assert!(is_leaf(
            doc.components.request_bodies["Body"].content["application/json"]
                .schema
                .as_ref()
                .expect("component body schema")
        ));
        assert!(is_leaf(
            doc.components.responses["Ok"].content["application/json"]
                .schema
                .as_ref()
                .expect("component response schema")
        ));
    }

    #[test]
    fn a_remote_ref_inside_a_content_parameter_resolves() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  parameters:
    Query:
      name: query
      in: query
      content:
        application/json:
          schema:
            $ref: {REMOTE}#/leaf
"#
            ),
            &[(REMOTE, "leaf:\n  type: string\n")],
        );
        assert_eq!(
            doc.components.parameters["Query"].content["application/json"]
                .schema
                .as_ref()
                .and_then(|s| s.ty.as_ref())
                .and_then(|t| t.primary()),
            Some("string")
        );
    }

    #[test]
    fn a_reference_cycle_across_documents_degrades_to_the_unknown_type() {
        let (doc, _) = resolved(
            &format!(
                r#"
openapi: 3.0.0
components:
  schemas:
    node:
      $ref: {REMOTE}#/node
"#
            ),
            &[(
                REMOTE,
                &format!(
                    "node:\n  type: object\n  properties:\n    next:\n      $ref: {REMOTE}#/node\n"
                ),
            )],
        );
        let next = &doc.components.schemas["node"].properties["next"];
        assert_eq!(next.reference, None);
        assert_eq!(next.ty.as_ref().and_then(|t| t.primary()), None);
    }

    #[test]
    fn a_self_contained_document_fetches_nothing() {
        let (_, fetched) = resolved(
            r##"
openapi: 3.0.0
components:
  schemas:
    Local:
      $ref: "#/components/schemas/Other"
    Other:
      type: string
"##,
            &[],
        );
        assert!(fetched.is_empty(), "fetched {fetched:?}");
    }

    fn resolve_error(spec: &str, documents: &[(&str, &str)]) -> String {
        let fetcher = FakeFetcher::new(documents);
        let mut doc = parse(spec);
        resolve(&mut doc, &fetcher, Path::new("spec.yml"))
            .expect_err("unresolvable spec")
            .to_string()
    }

    #[test]
    fn a_document_that_cannot_be_fetched_is_an_actionable_error() {
        let message = resolve_error(
            &format!("openapi: 3.0.0\ncomponents:\n  schemas:\n    A:\n      $ref: {REMOTE}#/a\n"),
            &[],
        );
        assert!(message.contains(REMOTE), "{message}");
        assert!(message.contains("no such document"), "{message}");
        assert!(message.contains("spec.yml"), "{message}");
    }

    #[test]
    fn a_missing_pointer_in_a_fetched_document_is_an_actionable_error() {
        let message = resolve_error(
            &format!(
                "openapi: 3.0.0\ncomponents:\n  schemas:\n    A:\n      $ref: {REMOTE}#/missing\n"
            ),
            &[(REMOTE, "present:\n  type: string\n")],
        );
        assert!(message.contains("no node at that pointer"), "{message}");
    }

    #[test]
    fn a_document_that_is_not_parseable_is_an_actionable_error() {
        let message = resolve_error(
            &format!("openapi: 3.0.0\ncomponents:\n  schemas:\n    A:\n      $ref: {REMOTE}#/a\n"),
            &[(REMOTE, "a:\n  - unbalanced: [\n")],
        );
        assert!(message.contains("could not parse it"), "{message}");
    }

    #[test]
    fn a_pointer_at_a_non_schema_node_is_an_actionable_error() {
        let message = resolve_error(
            &format!("openapi: 3.0.0\ncomponents:\n  schemas:\n    A:\n      $ref: {REMOTE}#/a\n"),
            &[(REMOTE, "a: 7\n")],
        );
        assert!(message.contains("not a schema"), "{message}");
    }

    #[test]
    fn a_pointer_walks_sequences_escapes_and_the_whole_document() {
        let document: serde_json::Value =
            crate::yaml::from_str("a/b:\n  - first\n  - second\n").expect("valid yaml");
        assert_eq!(
            pointer(&document, "/a~1b/1").and_then(serde_json::Value::as_str),
            Some("second")
        );
        assert!(pointer(&document, "").is_some());
        assert_eq!(pointer(&document, "/a~1b/9"), None);
        assert_eq!(pointer(&document, "/a~1b/nope"), None);
        assert_eq!(pointer(&document, "/missing"), None);
        assert_eq!(pointer(&document, "/a~1b/0/deeper"), None);
    }

    /// A loopback server that answers one request with a fixed status and body,
    /// so the real `curl` invocation is exercised without leaving the machine.
    fn serve_once(status: &'static str, body: &'static str) -> String {
        use std::io::{BufRead, BufReader, Write};
        let listener = std::net::TcpListener::bind("127.0.0.1:0").expect("bind a loopback port");
        let url = format!(
            "http://{}/doc.yaml",
            listener.local_addr().expect("address")
        );
        std::thread::spawn(move || {
            let Ok((mut stream, _)) = listener.accept() else {
                return;
            };
            let mut reader = BufReader::new(stream.try_clone().expect("clone the socket"));
            let mut line = String::new();
            while reader.read_line(&mut line).is_ok() {
                if line.trim().is_empty() {
                    break;
                }
                line.clear();
            }
            let response = format!(
                "HTTP/1.1 {status}\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
                body.len()
            );
            let _ = stream.write_all(response.as_bytes());
        });
        url
    }

    #[test]
    fn the_curl_fetcher_returns_the_served_document() {
        let url = serve_once("200 OK", "address:\n  type: string\n");
        assert_eq!(
            CurlFetcher.fetch(&url).expect("a served document"),
            "address:\n  type: string\n"
        );
    }

    #[test]
    fn the_curl_fetcher_reports_an_error_status_rather_than_its_body() {
        let url = serve_once("404 Not Found", "<html>nope</html>");
        let message = curl_fetch(CURL, &url).expect_err("a 404 is not a document");
        assert!(message.starts_with("curl failed"), "{message}");
        assert!(!message.contains("<html>"), "{message}");
    }

    #[test]
    fn a_missing_curl_is_an_actionable_error() {
        let message = curl_fetch(
            "crozier-no-such-fetcher-on-path",
            "https://example.test/doc.yaml",
        )
        .expect_err("the program does not exist");
        assert!(message.contains("was not found on PATH"), "{message}");
    }

    #[test]
    fn only_http_and_https_references_are_fetched() {
        assert_eq!(
            split_remote("https://example.test/s.yaml#/a"),
            Some(("https://example.test/s.yaml", "/a"))
        );
        assert_eq!(
            split_remote("http://example.test/s.yaml"),
            Some(("http://example.test/s.yaml", ""))
        );
        assert_eq!(split_remote("#/components/schemas/A"), None);
        assert_eq!(split_remote("file:///etc/passwd"), None);
        assert_eq!(split_remote("./other.yaml#/A"), None);
    }

    #[test]
    fn a_path_item_in_a_sibling_file_imports_its_named_schema_dependencies() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::create_dir(directory.path().join("paths")).expect("paths directory");
        std::fs::create_dir(directory.path().join("schemas")).expect("schemas directory");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Real Tree, version: '1'}\npaths:\n  /health:\n    $ref: paths/health.yml\n",
        )
        .expect("root");
        std::fs::write(
            directory.path().join("paths/health.yml"),
            "get:\n  operationId: getHealth\n  responses:\n    '200':\n      description: OK\n      content:\n        application/json:\n          schema:\n            $ref: ../schemas/models.yml#/HealthResponse\n",
        )
        .expect("path item");
        std::fs::write(
            directory.path().join("schemas/models.yml"),
            "HealthResponse:\n  type: object\n  properties:\n    status:\n      $ref: '#/Status'\nStatus:\n  type: string\n  enum: [ok, down]\n",
        )
        .expect("schema file");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("resolve the complete tree");
        let item = &document.paths["/health"];
        assert!(item.get.is_some(), "the sibling supplied an operation");
        let response = item.get.as_ref().expect("get").responses["200"].content["application/json"]
            .schema
            .as_ref()
            .expect("response schema");
        assert_eq!(
            response.reference.as_deref(),
            Some("#/components/schemas/HealthResponse")
        );
        assert_eq!(
            document.components.schemas["HealthResponse"].properties["status"]
                .reference
                .as_deref(),
            Some("#/components/schemas/Status")
        );
        assert!(document.components.schemas.contains_key("Status"));
    }

    #[test]
    fn a_sibling_path_item_resolves_its_parameter_from_a_third_file() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::create_dir(directory.path().join("paths")).expect("paths directory");
        std::fs::create_dir(directory.path().join("parameters")).expect("parameters directory");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Real Tree, version: '1'}\npaths:\n  /health:\n    $ref: paths/health.yml#/Health\n",
        )
        .expect("root");
        std::fs::write(
            directory.path().join("paths/health.yml"),
            "Health:\n  parameters:\n    - $ref: ../parameters/query.yml#/Query\n  get:\n    operationId: getHealth\n    responses:\n      '200': {description: OK}\n",
        )
        .expect("path item");
        let parameter_file = directory.path().join("parameters/query.yml");
        std::fs::write(
            &parameter_file,
            "Query:\n  name: verbose\n  in: query\n  schema: {type: boolean}\n",
        )
        .expect("parameter");

        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("resolve the complete tree");
        assert_eq!(document.paths["/health"].parameters[0].name, "verbose");

        std::fs::write(&parameter_file, "Other: {name: other, in: query}\n")
            .expect("replace parameter");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        let error = resolve(&mut document, &CurlFetcher, &root)
            .expect_err("missing pointer in a present sibling document");
        assert!(
            error.to_string().contains("no parameter at that pointer"),
            "{error}"
        );
    }

    #[test]
    fn a_present_sibling_without_the_named_path_item_reports_the_pointer() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Real Tree, version: '1'}\npaths:\n  /health:\n    $ref: paths.yml#/Health\n",
        )
        .expect("root");
        std::fs::write(
            directory.path().join("paths.yml"),
            "Other: {get: {responses: {}}}\n",
        )
        .expect("present sibling");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        let error = resolve(&mut document, &CurlFetcher, &root)
            .expect_err("missing Path Item pointer must be diagnosed");
        let message = error.to_string();
        assert!(message.contains("paths.yml#/Health"), "{message}");
        assert!(
            message.contains("no Path Item at that pointer"),
            "{message}"
        );
    }

    #[test]
    fn a_sibling_path_item_reports_wrong_shapes_and_broken_nested_references() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        let sibling = directory.path().join("paths.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Real Tree, version: '1'}\npaths:\n  /health:\n    $ref: paths.yml#/Health\n",
        )
        .expect("root");
        for (body, expected) in [
            ("Health: []\n", "not a Path Item"),
            ("Health: 7\n", "not a Path Item"),
            (
                "Health:\n  get:\n    responses:\n      '200':\n        description: OK\n        content:\n          application/json:\n            schema:\n              $ref: broken.yml#/Model\n",
                "could not parse it",
            ),
        ] {
            std::fs::write(directory.path().join("broken.yml"), "Model: [unclosed\n")
                .expect("broken nested file");
            std::fs::write(&sibling, body).expect("sibling");
            let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
            let error = resolve(&mut document, &CurlFetcher, &root)
                .expect_err("a malformed sibling must be diagnosed");
            assert!(error.to_string().contains(expected), "{error}");
        }
        // A nested file that is absent is Fern's unknown type, not an error.
        std::fs::write(
            &sibling,
            "Health:\n  get:\n    responses:\n      '200':\n        description: OK\n        content:\n          application/json:\n            schema:\n              $ref: missing.yml#/Model\n",
        )
        .expect("sibling");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("an absent nested file is unknown");
        let schema = document.paths["/health"]
            .get
            .as_ref()
            .expect("get")
            .responses["200"]
            .content["application/json"]
            .schema
            .as_ref()
            .expect("response schema");
        assert_eq!(schema, &Schema::default());
    }

    #[test]
    fn a_windows_path_keeps_local_schema_dependencies_in_the_same_document() {
        let fetcher = FakeFetcher::new(&[]);
        let spec = Path::new("openapi.yml");
        let path = DocumentLocation::Local(PathBuf::from(r"C:\api\schemas\models.yml"));
        let mut resolver = Resolver {
            fetcher: &fetcher,
            spec,
            documents: HashMap::from([(
                path.key(),
                crate::yaml::from_str(
                    "HealthResponse:\n  type: object\n  properties:\n    status:\n      $ref: '#/Status'\nStatus:\n  type: string\n  enum: [ok, down]\n",
                )
                .expect("sibling document"),
            )]),
            active: Vec::new(),
            imported: IndexMap::new(),
            importing: HashSet::new(),
            root_schemas: HashSet::new(),
            root_declared: HashSet::new(),
            registered: HashMap::new(),
            joined: HashMap::new(),
            missing: Vec::new(),
        };
        assert_eq!(
            resolver
                .import_named_schema_at_path(&path, "HealthResponse", "models.yml#/HealthResponse")
                .expect("import the schema and its local dependency"),
            Some("HealthResponse".to_string())
        );
        assert_eq!(
            resolver.imported["HealthResponse"].properties["status"]
                .reference
                .as_deref(),
            Some("#/components/schemas/Status")
        );
        assert!(resolver.imported.contains_key("Status"));
        assert!(fetcher.fetched.borrow().is_empty());
    }

    #[test]
    fn a_missing_relative_path_item_is_discarded_like_fern() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Missing, version: '1'}\npaths:\n  /health:\n    $ref: paths/absent.yml\n",
        )
        .expect("root");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("Fern discards a missing Path Item");
        assert!(document.paths["/health"].get.is_none());
    }

    /// A resolver over `root` with no fetcher reachable, for the tests that
    /// read what it recorded.
    fn local_resolver(root: &Path) -> Resolver<'_> {
        Resolver {
            fetcher: &CurlFetcher,
            spec: root,
            documents: HashMap::new(),
            active: Vec::new(),
            imported: IndexMap::new(),
            importing: HashSet::new(),
            root_schemas: HashSet::new(),
            root_declared: HashSet::new(),
            registered: HashMap::new(),
            joined: HashMap::new(),
            missing: Vec::new(),
        }
    }

    #[test]
    fn a_missing_relative_schema_is_an_actionable_error() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Missing, version: '1'}\npaths: {}\ncomponents:\n  schemas:\n    Missing:\n      $ref: schemas/absent.yml#/Missing\n",
        )
        .expect("root");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        let error = resolve(&mut document, &CurlFetcher, &root).expect_err("missing schema");
        let message = error.to_string();
        assert!(message.contains("schemas/absent.yml"), "{message}");
        assert!(message.contains("could not read"), "{message}");
    }

    #[test]
    fn a_whole_missing_relative_file_is_the_unknown_type_and_is_reported() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Missing, version: '1'}\npaths:\n  /parcels:\n    post:\n      operationId: sendParcel\n      requestBody:\n        content:\n          application/json:\n            schema:\n              $ref: ./generated/parcel.yml\n      responses:\n        '202':\n          description: Accepted\n",
        )
        .expect("root");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("Fern types the body as unknown");
        let body = document.paths["/parcels"]
            .post
            .as_ref()
            .expect("post")
            .request_body
            .as_ref()
            .expect("body")
            .content["application/json"]
            .schema
            .as_ref()
            .expect("body schema");
        assert_eq!(body, &Schema::default());

        let mut resolver = local_resolver(&root);
        let source = DocumentLocation::Local(root.clone());
        assert!(resolver.missing_local_file("./generated/parcel.yml", &source));
        assert!(resolver.missing_local_file("./generated/parcel.yml", &source));
        let warnings = resolver.missing_file_warnings();
        assert_eq!(warnings.len(), 1, "{warnings:?}");
        let expected_file = directory.path().join("generated").join("parcel.yml");
        assert!(
            warnings[0].contains(&format!(
                "#/paths/~1parcels/post/requestBody/content/application~1json/schema: $ref `./generated/parcel.yml` names {}, which does not exist",
                expected_file.display()
            )),
            "{}",
            warnings[0]
        );
        assert!(warnings[0].contains("typing.Any"), "{}", warnings[0]);
    }

    #[test]
    fn a_present_file_that_cannot_be_read_or_a_remote_one_is_not_missing() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::create_dir(directory.path().join("folder.yml")).expect("a directory, not a file");
        let mut resolver = local_resolver(&root);
        let source = DocumentLocation::Local(root.clone());
        assert!(!resolver.missing_local_file("./folder.yml", &source));
        assert!(!resolver.missing_local_file("https://example.test/absent.yml", &source));
        assert!(!resolver.missing_local_file("#/components/schemas/Local", &source));
        assert!(resolver.missing_file_warnings().is_empty());

        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Unreadable, version: '1'}\npaths:\n  /parcels:\n    post:\n      operationId: sendParcel\n      requestBody:\n        content:\n          application/json:\n            schema:\n              $ref: ./folder.yml\n      responses:\n        '202':\n          description: Accepted\n",
        )
        .expect("root");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        let error = resolve(&mut document, &CurlFetcher, &root).expect_err("unreadable file");
        assert!(error.to_string().contains("could not read"), "{error}");
    }

    #[test]
    fn reference_pointers_finds_every_ref_writing_the_reference() {
        let document = serde_json::json!({
            "paths": { "/a/b": { "get": { "responses": { "200": { "content": {
                "application/json": { "schema": { "$ref": "x.yml" } } } } } } } },
            "Components": { "schemas": { "t~n": { "$ref": "x.yml" }, "other": { "$ref": "y.yml" } } },
            "list": [{ "$ref": "x.yml" }]
        });
        let mut found = Vec::new();
        reference_pointers(&document, "x.yml", String::new(), &mut found);
        assert_eq!(
            found,
            [
                "/paths/~1a~1b/get/responses/200/content/application~1json/schema",
                "/Components/schemas/t~0n",
                "/list/0",
            ]
        );
    }

    #[test]
    fn a_missing_sibling_schema_pointer_in_a_response_field_becomes_unknown() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Missing, version: '1'}\npaths:\n  /feature:\n    get:\n      operationId: getFeature\n      responses:\n        '200':\n          description: OK\n          content:\n            application/json:\n              schema:\n                type: object\n                properties:\n                  geometry:\n                    $ref: ./geometry.yml#/components/schemas/Geometry\n",
        )
        .expect("root");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root)
            .expect("Fern types the missing field as unknown");
        let geometry = &document.paths["/feature"]
            .get
            .as_ref()
            .expect("get")
            .responses["200"]
            .content["application/json"]
            .schema
            .as_ref()
            .expect("response schema")
            .properties["geometry"];
        assert!(geometry.reference.is_none());
        assert!(geometry.ty.is_none());
    }

    #[test]
    fn a_present_sibling_schema_pointer_in_a_response_field_resolves() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let root = directory.path().join("openapi.yml");
        std::fs::write(
            &root,
            "openapi: 3.0.3\ninfo: {title: Present, version: '1'}\npaths:\n  /feature:\n    get:\n      operationId: getFeature\n      responses:\n        '200':\n          description: OK\n          content:\n            application/json:\n              schema:\n                type: object\n                properties:\n                  geometry:\n                    $ref: ./geometry.yml#/components/schemas/Geometry\n",
        )
        .expect("root");
        std::fs::write(
            directory.path().join("geometry.yml"),
            "components:\n  schemas:\n    Geometry:\n      type: string\n",
        )
        .expect("sibling schema");
        let mut document = parse(&std::fs::read_to_string(&root).expect("root bytes"));
        resolve(&mut document, &CurlFetcher, &root).expect("resolve present sibling schema");
        let geometry = &document.paths["/feature"]
            .get
            .as_ref()
            .expect("get")
            .responses["200"]
            .content["application/json"]
            .schema
            .as_ref()
            .expect("response schema")
            .properties["geometry"];
        // Imported as the component it names, as Fern imports HuaTuo's
        // `../components.yaml#/components/schemas/ObservationScope`.
        assert_eq!(
            geometry.reference.as_deref(),
            Some("#/components/schemas/Geometry")
        );
        assert_eq!(
            document.components.schemas["Geometry"]
                .ty
                .as_ref()
                .and_then(|ty| ty.primary()),
            Some("string")
        );
    }

    /// A root document and its sibling files in a temporary tree, resolved from
    /// disk as a load resolves them.
    fn resolved_tree(root: &str, siblings: &[(&str, &str)]) -> (tempfile::TempDir, OpenApi) {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let spec = directory.path().join("api").join("openapi.yml");
        std::fs::create_dir_all(spec.parent().expect("root directory")).expect("root directory");
        std::fs::write(&spec, root).expect("root document");
        for (path, text) in siblings {
            let file = directory.path().join("api").join(path);
            std::fs::create_dir_all(file.parent().expect("sibling directory"))
                .expect("sibling directory");
            std::fs::write(file, text).expect("sibling document");
        }
        let mut document = parse(root);
        resolve(&mut document, &FakeFetcher::new(&[]), &spec).expect("resolvable tree");
        (directory, document)
    }

    const SCHEME_ROOT: &str = "openapi: 3.0.3\ncomponents:\n  securitySchemes:\n    BearerAuth:\n      $ref: '../components.yaml#/components/securitySchemes/BearerAuth'\n";

    #[test]
    fn an_external_security_scheme_reference_resolves_to_its_declaration() {
        let (_tree, doc) = resolved_tree(
            SCHEME_ROOT,
            &[(
                "../components.yaml",
                "components:\n  securitySchemes:\n    BearerAuth: {type: http, scheme: bearer}\n",
            )],
        );
        let scheme = &doc.components.security_schemes["BearerAuth"];
        assert!(scheme.reference.is_none());
        assert_eq!(scheme.ty, crate::openapi::SecuritySchemeType::Http);
        assert_eq!(scheme.scheme, Some(crate::openapi::HttpAuthScheme::Bearer));
    }

    #[test]
    fn an_external_security_scheme_chain_is_followed_inside_the_target_document() {
        let (_tree, doc) = resolved_tree(
            SCHEME_ROOT,
            &[(
                "../components.yaml",
                "components:\n  securitySchemes:\n    BearerAuth: {$ref: '#/components/securitySchemes/Actual'}\n    Actual: {type: apiKey, in: header, name: X-Key}\n",
            )],
        );
        let scheme = &doc.components.security_schemes["BearerAuth"];
        assert_eq!(scheme.ty, crate::openapi::SecuritySchemeType::ApiKey);
        assert_eq!(scheme.name.as_deref(), Some("X-Key"));
    }

    #[test]
    fn an_unresolvable_security_scheme_reference_is_left_as_written() {
        for target in [
            // A cycle never ends in a declaration.
            "components:\n  securitySchemes:\n    BearerAuth: {$ref: '#/components/securitySchemes/BearerAuth'}\n",
            // No node at the pointer.
            "components:\n  securitySchemes: {}\n",
            // A node that is no Security Scheme Object.
            "components:\n  securitySchemes:\n    BearerAuth: [not, a, scheme]\n",
        ] {
            let (_tree, doc) = resolved_tree(SCHEME_ROOT, &[("../components.yaml", target)]);
            assert_eq!(
                doc.components.security_schemes["BearerAuth"].reference.as_deref(),
                Some("../components.yaml#/components/securitySchemes/BearerAuth"),
                "{target}"
            );
        }
    }

    #[test]
    fn in_document_and_absolute_security_scheme_references_are_not_followed_here() {
        let (doc, fetched) = resolved(
            &format!(
                "openapi: 3.0.3\ncomponents:\n  securitySchemes:\n    Local: {{$ref: '#/components/securitySchemes/Actual'}}\n    Actual: {{type: http, scheme: bearer}}\n    Remote: {{$ref: '{REMOTE}#/Bearer'}}\n"
            ),
            &[(REMOTE, "Bearer: {type: http, scheme: bearer}\n")],
        );
        assert!(fetched.is_empty());
        for name in ["Local", "Remote"] {
            assert!(
                doc.components.security_schemes[name].reference.is_some(),
                "{name}"
            );
        }
    }

    #[test]
    fn a_sibling_component_is_imported_with_the_components_it_names() {
        let (_tree, doc) = resolved_tree(
            "openapi: 3.0.3\npaths:\n  /x:\n    get:\n      responses:\n        '400':\n          description: Bad\n          content:\n            application/json:\n              schema:\n                $ref: '../components.yaml#/components/schemas/ErrorResponse'\n",
            &[(
                "../components.yaml",
                "components:\n  schemas:\n    ErrorResponse:\n      type: object\n      properties:\n        error: {$ref: '#/components/schemas/Error'}\n    Error:\n      type: object\n      properties:\n        code: {type: string}\n",
            )],
        );
        let schema = doc.paths["/x"].get.as_ref().expect("get").responses["400"].content
            ["application/json"]
            .schema
            .as_ref()
            .expect("error schema");
        assert_eq!(
            schema.reference.as_deref(),
            Some("#/components/schemas/ErrorResponse")
        );
        assert_eq!(
            doc.components.schemas["ErrorResponse"].properties["error"]
                .reference
                .as_deref(),
            Some("#/components/schemas/Error")
        );
        assert!(doc.components.schemas["Error"]
            .properties
            .contains_key("code"));
    }

    #[test]
    fn a_sibling_component_never_displaces_a_root_component_of_its_name() {
        let (_tree, doc) = resolved_tree(
            "openapi: 3.0.3\ncomponents:\n  schemas:\n    Error: {type: integer}\n    Wrapper:\n      properties:\n        error: {$ref: '../components.yaml#/components/schemas/Error'}\n",
            &[(
                "../components.yaml",
                "components:\n  schemas:\n    Error: {type: string}\n",
            )],
        );
        assert_eq!(
            doc.components.schemas["Error"]
                .ty
                .as_ref()
                .and_then(|ty| ty.primary()),
            Some("integer")
        );
        let error = &doc.components.schemas["Wrapper"].properties["error"];
        assert!(error.reference.is_none());
        assert_eq!(
            error.ty.as_ref().and_then(|ty| ty.primary()),
            Some("string")
        );
    }

    const SCHEMAS_MAP: &str = "openapi: 3.0.3\ncomponents:\n  schemas:\n    First: {type: boolean}\n    $ref: 'shared/one.yml#/components/schemas'\n    Last: {$ref: '#/components/schemas/Step'}\n";

    /// windmill's `components.schemas`, whose own `$ref` names another file's
    /// whole map: each schema there is a component of the root, where the key
    /// stands, and a map there that names a third is followed.
    #[test]
    fn a_schemas_map_reference_joins_the_other_documents_components() {
        let siblings = [
            (
                "shared/one.yml",
                "components:\n  schemas:\n    Step: {type: object, properties: {shade: {$ref: '#/components/schemas/Shade'}}}\n    $ref: './two.yml#/components/schemas'\n",
            ),
            (
                "shared/two.yml",
                "components:\n  schemas:\n    Shade: {type: object, properties: {step: {$ref: 'one.yml#/components/schemas/Step'}}}\n",
            ),
        ];
        let (tree, doc) = resolved_tree(SCHEMAS_MAP, &siblings);
        let names: Vec<&str> = doc.components.schemas.keys().map(String::as_str).collect();
        assert_eq!(names, ["First", "Step", "Shade", "Last"]);
        assert_eq!(
            doc.components.schemas["Step"].properties["shade"]
                .reference
                .as_deref(),
            Some("#/components/schemas/Shade")
        );
        // `shared/one.yml` and `one.yml` beside `shared/two.yml` are one document.
        assert_eq!(
            doc.components.schemas["Shade"].properties["step"]
                .reference
                .as_deref(),
            Some("#/components/schemas/Step")
        );
        // The raw document the refusal checks read declares the same names, each
        // from the root's own directory.
        let mut raw: serde_json::Value = crate::yaml::from_str(SCHEMAS_MAP).unwrap();
        declare_joined_schemas(&mut raw, &tree.path().join("api/openapi.yml"));
        let schemas = &raw["components"]["schemas"];
        assert_eq!(
            schemas["Step"]["$ref"],
            "shared/one.yml#/components/schemas/Step"
        );
        assert_eq!(
            schemas["Shade"]["$ref"],
            "shared/./two.yml#/components/schemas/Shade"
        );
    }

    /// A path is written with `/` whichever characters separate its segments on
    /// the system, and keeps a backslash where that is no separator.
    #[test]
    fn a_path_is_slashed_at_its_systems_separators() {
        let windows = |character| matches!(character, '/' | '\\');
        let unix = |character| character == '/';
        for (path, is_separator, written) in [
            (
                r"shared\./two.yml",
                windows as fn(char) -> bool,
                "shared/./two.yml",
            ),
            (
                r"C:\specs\shared/one.yml",
                windows,
                "C:/specs/shared/one.yml",
            ),
            (r"shared/tide\table.yml", unix, r"shared/tide\table.yml"),
        ] {
            assert_eq!(slashed(Path::new(path), is_separator), written);
        }
    }

    /// A map no file holds is reported by its reference.
    #[test]
    fn a_missing_schemas_map_is_an_actionable_error() {
        let directory = tempfile::tempdir().expect("temporary spec tree");
        let spec = directory.path().join("openapi.yml");
        std::fs::write(&spec, SCHEMAS_MAP).expect("root");
        let mut document = parse(SCHEMAS_MAP);
        let error = resolve(&mut document, &CurlFetcher, &spec).expect_err("missing map");
        let message = error.to_string();
        assert!(
            message.contains("shared/one.yml#/components/schemas")
                && message.contains("unresolved-reference: could not read"),
            "{message}"
        );
    }
}
