# ALINA Build Reproducibility

ID: ALINA-BUILD-REPRO-001
Version: 0.1.0
Date: 2026-12-10

Status: DEVELOPER_VERIFIED_PARTIAL
Qualification: NOT_PERFORMED

## Scope

Local Windows Python environment reconstruction.

## Architecture baseline

65b99e90b29138ca5b66fa4156a34df74d6d68f9

Tests include uncommitted working-tree changes.

## Technology baseline

Python 3.12.10
pip 25.0.1

Gateway:
jsonschema 4.26.0
referencing 0.37.0
rfc8785 0.1.4

Architecture:
jsonschema 4.23.0
pytest 8.3.4
openapi-spec-validator 0.7.2

## Results

Gateway: 143 tests passed twice.
Architecture: 296 tests passed twice after retest.

Total successful test executions: 878.

Package version comparison: PASS.

## Defect and correction

Architecture test collection initially failed
because the repository root was not available
for tools.architecture imports.

Corrected launch configuration:

Working directory: repository root.
PYTHONPATH: repository root and src.
PYTHONUTF8: 1.

Gateway retains its separate src launch profile.

## Evidence

../../evidence/build-reproducibility-v01/

## Limitations

- Same physical host and Python installation.
- Local wheel hashes do not prove provenance.
- Network isolation was not independently verified.
- Gateway test counts rely on console records.
- Cross-version schema equivalence is not proven.
- Docker Engine unavailable.
- Mermaid rendering not performed.
- Artifact reproducibility not established.
- Independent qualification not performed.

## Integration

Existing DEV-03 build architecture.
FATHER-STD-BUILD-001 candidate standard.

Production build approval: BLOCKED.