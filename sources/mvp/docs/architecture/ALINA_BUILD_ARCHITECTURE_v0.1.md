# ALINA Build Architecture

ID: ALINA-ARCH-BUILD-001
Version: 0.1.0
Date: 2026-12-10
Status: DRAFT
Production release: BLOCKED

## Parent architecture

ALINA_DEVOPS_DEVSECOPS_ALBUM_v0.1.md
DEV-03

## Architecture baseline

65b99e90b29138ca5b66fa4156a34df74d6d68f9

## Governing standard

FATHER-STD-BUILD-001 v0.1.0
Candidate internal standard.

## Scope

Existing 22 components and 181 algorithms.
MVP includes components CMP-01 through CMP-18.

## Environment

Windows 11 Pro, build 26300.
Intel i5-10400F.
Approximately 32 GiB RAM.
NVIDIA RTX 3060, 12 GiB VRAM.

## Verified local Python profiles

Python 3.12.10.
pip 25.0.1.

Gateway:
jsonschema 4.26.0
referencing 0.37.0
rfc8785 0.1.4

Architecture:
jsonschema 4.23.0
pytest 8.3.4
openapi-spec-validator 0.7.2

## Build graph

Source and contracts
-> input integrity verification
-> dependency verification
-> environment reconstruction
-> architecture tests
-> component tests
-> container build
-> security tests
-> artifact verification
-> release gate.

Independent operations may run in parallel
after their dependencies are satisfied.

## Execution profiles

Gateway:
working directory src.
PYTHONPATH includes src.

Architecture:
working directory repository root.
PYTHONPATH includes repository root and src.
PYTHONUTF8=1.

## Verified evidence

ALINA_BUILD_REPRODUCIBILITY_v0.1.md
../../evidence/build-reproducibility-v01/

Gateway: 143 tests passed twice.
Architecture: 296 tests passed twice.

## Open technology decisions

Mermaid CLI version and browser dependencies.
Docker Engine availability.
Linux container compatibility.
Complete dependency hash locking.
Cross-version schema equivalence.
Technology mapping for all components.
Runtime technology qualification.

## Security and economics

Supply chain provenance, SBOM, vulnerability
analysis, license review and cost measurements
remain required.

## Release gate

contracts/alina-build-gate-v01.json

## Qualification

NOT_PERFORMED.

Local Python reconstruction does not establish
production build reproducibility.