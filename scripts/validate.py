#!/usr/bin/env python3
"""Validate registry structure, referential integrity, evidence, and dates."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from common import AS_OF, DATA, PROTOCOLS, ROOT, load_json, load_protocols


ERRORS: list[str] = []


def error(message: str) -> None:
    ERRORS.append(message)


def parse_date(value: str, context: str) -> date | None:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        error(f"{context}: invalid ISO date {value!r}")
        return None


def expect_keys(value: dict, required: set[str], context: str) -> None:
    missing = required - set(value)
    extra = set(value) - required
    if missing:
        error(f"{context}: missing keys {sorted(missing)}")
    if extra:
        error(f"{context}: unexpected keys {sorted(extra)}")


def expect_enum(value: str, allowed: set[str], context: str) -> None:
    if value not in allowed:
        error(f"{context}: {value!r} not in {sorted(allowed)}")


def main() -> int:
    try:
        records = load_protocols()
        providers_doc = load_json(DATA / "providers.json")
        sources_doc = load_json(DATA / "sources.json")
        audits_doc = load_json(DATA / "audits.json")
        research_doc = load_json(DATA / "research-status.json")
    except (OSError, json.JSONDecodeError) as exc:
        print(f"JSON load failure: {exc}", file=sys.stderr)
        return 1

    provider_ids = {item["id"] for item in providers_doc["providers"]}
    source_ids = {item["id"] for item in sources_doc["sources"]}
    audit_ids = {item["id"] for item in audits_doc["audits"]}
    record_ids = {item["id"] for item in records}
    as_of_date = parse_date(AS_OF, "as_of")

    if len(records) != len(record_ids):
        error("protocol IDs are not unique")
    for collection_name, values in (("providers", provider_ids), ("sources", source_ids), ("audits", audit_ids)):
        source_count = len({"providers": providers_doc["providers"], "sources": sources_doc["sources"], "audits": audits_doc["audits"]}[collection_name])
        if len(values) != source_count:
            error(f"{collection_name}: IDs are not unique")

    top_keys = {"$schema", "id", "name", "provider_id", "deployments", "scope", "kind", "introduced", "status", "purposes", "technical", "availability", "transparency", "verification", "maintenance", "summary", "caveats", "evidence"}
    kinds = {"tunnel_protocol", "branded_protocol_variant", "branded_protocol_stack", "obfuscation_transport", "protocol_implementation", "traffic_analysis_defense", "transport_accelerator", "cryptographic_extension"}
    purposes = {"general_performance", "mobile_efficiency", "restricted_networks", "censorship_circumvention", "post_quantum", "traffic_analysis_resistance", "privacy_address_management", "implementation_safety", "long_distance_performance", "transport_reliability"}
    platforms = {"windows", "macos", "linux", "android", "ios", "router", "browser", "server", "other", "unknown"}
    critical_evidence = {"/name", "/introduced", "/technical", "/availability", "/transparency", "/verification", "/maintenance"}

    for record in records:
        rid = record.get("id", "<missing>")
        context = f"protocol {rid}"
        expect_keys(record, top_keys, context)
        path = PROTOCOLS / f"{rid}.json"
        if not path.exists():
            error(f"{context}: filename must be {rid}.json")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", rid):
            error(f"{context}: invalid ID format")
        if record.get("$schema") != "../../schema/protocol.schema.json":
            error(f"{context}: incorrect schema path")
        if record.get("provider_id") not in provider_ids:
            error(f"{context}: unknown provider {record.get('provider_id')!r}")
        expect_enum(record.get("scope"), {"core", "adjacent"}, f"{context}.scope")
        expect_enum(record.get("kind"), kinds, f"{context}.kind")
        expect_enum(record.get("status"), {"active", "beta", "limited", "deprecated", "retired", "unclear"}, f"{context}.status")
        if not record.get("deployments") or len(record["deployments"]) != len(set(record["deployments"])):
            error(f"{context}.deployments: must be non-empty and unique")
        if not record.get("purposes") or not set(record["purposes"]) <= purposes or len(record["purposes"]) != len(set(record["purposes"])):
            error(f"{context}.purposes: invalid, empty, or duplicated")

        introduced = record["introduced"]
        expect_keys(introduced, {"value", "precision", "notes"}, f"{context}.introduced")
        expect_enum(introduced["precision"], {"day", "month", "year", "unknown"}, f"{context}.introduced.precision")
        patterns = {"day": r"\d{4}-\d{2}-\d{2}", "month": r"\d{4}-\d{2}", "year": r"\d{4}"}
        if introduced["precision"] == "unknown" and introduced["value"] is not None:
            error(f"{context}.introduced: unknown precision requires null value")
        if introduced["precision"] in patterns and not re.fullmatch(patterns[introduced["precision"]], str(introduced["value"])):
            error(f"{context}.introduced: value does not match precision")

        technical = record["technical"]
        expect_keys(technical, {"base_protocols", "transports", "obfuscation", "cryptography_summary", "post_quantum", "design_notes"}, f"{context}.technical")
        if not technical["base_protocols"]:
            error(f"{context}.technical.base_protocols: empty")
        expect_enum(technical["obfuscation"], {"built_in", "optional", "primary_purpose", "none_documented", "unknown"}, f"{context}.technical.obfuscation")
        pq = technical["post_quantum"]
        expect_keys(pq, {"status", "mechanism", "claim_status"}, f"{context}.technical.post_quantum")
        expect_enum(pq["status"], {"production", "optional", "claimed", "none_documented", "not_applicable", "unknown"}, f"{context}.technical.post_quantum.status")
        expect_enum(pq["claim_status"], {"documented_fact", "vendor_claim", "independently_verified", "not_applicable", "unknown"}, f"{context}.technical.post_quantum.claim_status")

        availability = record["availability"]
        expect_keys(availability, {"platforms", "rollout", "external_use", "notes"}, f"{context}.availability")
        if not set(availability["platforms"]) <= platforms or len(availability["platforms"]) != len(set(availability["platforms"])):
            error(f"{context}.availability.platforms: invalid or duplicated")
        expect_enum(availability["rollout"], {"general", "limited", "beta", "deprecated", "retired", "unknown"}, f"{context}.availability.rollout")
        expect_enum(availability["external_use"], {"provider_exclusive", "third_party_adoption", "self_hostable", "open_implementation", "not_applicable", "unknown"}, f"{context}.availability.external_use")

        transparency = record["transparency"]
        expect_keys(transparency, {"source_status", "specification_status", "repositories", "notes"}, f"{context}.transparency")
        expect_enum(transparency["source_status"], {"full", "partial", "base_only", "closed", "unknown"}, f"{context}.transparency.source_status")
        expect_enum(transparency["specification_status"], {"public", "technical_overview", "partial_description", "none_found", "unknown"}, f"{context}.transparency.specification_status")
        for repo in transparency["repositories"]:
            expect_keys(repo, {"url", "license", "scope"}, f"{context}.transparency.repository")
            if urlparse(repo["url"]).scheme not in {"http", "https"}:
                error(f"{context}: invalid repository URL {repo['url']!r}")

        verification = record["verification"]
        expect_keys(verification, {"audit_status", "audit_ids", "notes"}, f"{context}.verification")
        expect_enum(verification["audit_status"], {"published_dedicated", "published_related", "private_or_summary_only", "no_public_protocol_audit_found", "not_applicable", "unknown"}, f"{context}.verification.audit_status")
        unknown_audits = set(verification["audit_ids"]) - audit_ids
        if unknown_audits:
            error(f"{context}: unknown audit IDs {sorted(unknown_audits)}")
        if verification["audit_status"] in {"published_dedicated", "published_related"} and not verification["audit_ids"]:
            error(f"{context}: published audit status requires audit IDs")
        if verification["audit_status"] in {"no_public_protocol_audit_found", "not_applicable"} and verification["audit_ids"]:
            error(f"{context}: audit IDs conflict with audit status")

        maintenance = record["maintenance"]
        expect_keys(maintenance, {"status", "latest_material_update", "last_verified", "next_review_due", "basis"}, f"{context}.maintenance")
        expect_enum(maintenance["status"], {"active", "beta", "quietly_maintained", "unclear", "deprecated", "retired"}, f"{context}.maintenance.status")
        last_verified = parse_date(maintenance["last_verified"], f"{context}.maintenance.last_verified")
        next_due = parse_date(maintenance["next_review_due"], f"{context}.maintenance.next_review_due")
        if maintenance["latest_material_update"] is not None:
            material = parse_date(maintenance["latest_material_update"], f"{context}.maintenance.latest_material_update")
            if material and as_of_date and material > as_of_date:
                error(f"{context}: material update is after as_of")
        if last_verified and as_of_date and last_verified > as_of_date:
            error(f"{context}: last_verified is after as_of")
        if last_verified and next_due and next_due < last_verified:
            error(f"{context}: next review precedes last verification")

        evidence = record["evidence"]
        missing_evidence = critical_evidence - set(evidence)
        if missing_evidence:
            error(f"{context}: missing critical evidence paths {sorted(missing_evidence)}")
        for field_path, ids in evidence.items():
            if not field_path.startswith("/") or not ids or len(ids) != len(set(ids)):
                error(f"{context}.evidence[{field_path!r}]: invalid path, empty, or duplicated")
            missing_sources = set(ids) - source_ids
            if missing_sources:
                error(f"{context}: evidence references unknown sources {sorted(missing_sources)}")

    for audit in audits_doc["audits"]:
        if audit["source_id"] not in source_ids:
            error(f"audit {audit['id']}: unknown source {audit['source_id']}")
        for rid in audit["protocol_ids"]:
            if rid not in record_ids:
                error(f"audit {audit['id']}: unknown protocol {rid}")
            elif audit["id"] not in next(item for item in records if item["id"] == rid)["verification"]["audit_ids"]:
                error(f"audit {audit['id']}: missing inverse link from {rid}")

    for source in sources_doc["sources"]:
        if urlparse(source["url"]).scheme not in {"http", "https"}:
            error(f"source {source['id']}: invalid URL")
        accessed = parse_date(source["accessed_on"], f"source {source['id']}.accessed_on")
        if accessed and as_of_date and accessed > as_of_date:
            error(f"source {source['id']}: accessed after as_of")
        if source["publication_date"] is not None:
            published = parse_date(source["publication_date"], f"source {source['id']}.publication_date")
            if published and as_of_date and published > as_of_date:
                error(f"source {source['id']}: publication after as_of")

    for provider in providers_doc["providers"]:
        missing = set(provider["source_ids"]) - source_ids
        if missing:
            error(f"provider {provider['id']}: unknown source IDs {sorted(missing)}")

    dispositions = {"included", "included_adjacent", "consolidated", "excluded", "watchlist"}
    for entry in research_doc["entries"]:
        expect_enum(entry["disposition"], dispositions, f"research {entry['id']}.disposition")
        if entry["record_id"] is not None and entry["record_id"] not in record_ids:
            error(f"research {entry['id']}: unknown record {entry['record_id']}")
        missing = set(entry["source_ids"]) - source_ids
        if missing:
            error(f"research {entry['id']}: unknown source IDs {sorted(missing)}")

    forbidden = "do" + "vpn"
    downstream_use_ledger = ROOT / "docs" / "downstream-uses.md"
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in {".md", ".json", ".py", ".yml", ".yaml", ".cff", ".txt", ""}:
            continue
        if path == downstream_use_ledger:
            continue
        try:
            content = path.read_text(encoding="utf-8").lower()
            if re.search(rf"(?<![a-z]){re.escape(forbidden)}(?![a-z])", content):
                error(f"neutrality check: prohibited project reference in {path.relative_to(ROOT)}")
        except UnicodeDecodeError:
            pass

    if ERRORS:
        print(f"Validation failed with {len(ERRORS)} error(s):", file=sys.stderr)
        for item in ERRORS:
            print(f"- {item}", file=sys.stderr)
        return 1
    print(f"Validated {len(records)} protocol records, {len(provider_ids)} providers, {len(source_ids)} sources, and {len(audit_ids)} audits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
