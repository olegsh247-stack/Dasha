# Dasha v2.0 — целевая структура репозитория

**Репозиторий:** `olegsh247-stack/Dasha`  
**Модель:** один центральный репозиторий с автономными профессиональными доменами.  
**Статус:** часть структуры создана в Draft PR #8; физическая миграция психологии и доменный реестр ещё не завершены.

## 1. Структура

```text
/
├── README.md
├── DASHA.md
├── docs/
│   ├── core/
│   │   ├── README.md
│   │   ├── IDENTITY.md
│   │   ├── PRINCIPLES.md
│   │   ├── CORE-COMPETENCIES.md
│   │   ├── METHODOLOGY.md
│   │   ├── INTELLECTUAL-DEVELOPMENT.md
│   │   ├── QUALITY.md
│   │   ├── ERROR-MANAGEMENT.md
│   │   ├── COMMUNICATION.md
│   │   ├── GOVERNANCE.md
│   │   ├── KNOWLEDGE-MANAGEMENT.md
│   │   └── KNOWLEDGE-EVIDENCE-GOVERNANCE.md
│   ├── learning-system/
│   │   ├── README.md
│   │   ├── LEARNING-SYSTEM.md
│   │   ├── OPERATING-PROTOCOL.md
│   │   ├── START-PROMPT.md
│   │   └── PROFESSION-TEMPLATE.md
│   ├── domains/
│   │   ├── registry.yaml
│   │   └── <domain_id>/
│   │       ├── domain.yaml
│   │       ├── README.md
│   │       ├── curriculum/
│   │       ├── lessons/
│   │       ├── sources/
│   │       ├── casebook/
│   │       ├── roles/
│   │       ├── competencies/
│   │       ├── learning/
│   │       └── archive/
│   ├── integrations/
│   │   ├── README.md
│   │   └── PROJECT-REGISTRY.md
│   ├── governance/
│   │   ├── architecture/
│   │   ├── source-of-truth-and-sync/
│   │   ├── continuity/
│   │   └── migration/
│   ├── learning/
│   │   ├── LEARNING-LOG.md
│   │   └── COMPETENCY-REGISTER.md
│   ├── psychology/                 # legacy path until Gate 2/4 migration
│   └── archive/
│       ├── source-repositories/
│       └── ...
```

## 2. Why one monorepo

Core and Learning System require one shared version. Domains remain isolated by package, manifest, curriculum, records and evidence. Separate repositories may be considered later only if independent access, release cycles or team ownership create a real operational need.

## 3. Domain versus role

Domain is a knowledge/practice area. Role is a professional function that may depend on one or more domains. The registry lists domains; each domain owns its own role profiles or links to role profiles with explicit dependencies. A role must declare its primary domain and supporting domains.

## 4. Canonical-source rules

- Core documents are canonical in `docs/core/`.
- Universal learning rules are canonical in `docs/learning-system/`.
- Domain-specific materials are canonical inside their domain package.
- Project facts and artifacts remain in their own project workspace.
- Legacy paths remain in place until a complete file-by-file inventory and approved migration map exist.
- Archive copies are historical evidence, not competing active instructions.

## 5. Status

The structure is a specification plus partial implementation. Directory presence does not imply that its domain package, role, curriculum or records are complete or approved.
