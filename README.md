# JFG AI Skills

Reusable, Spanish-first AI instructions for academic research, statistics, education and institutional productivity.

JFG AI Skills is an early-stage collection of nine modular workflows. It aims to make rigorous research and professional work more accessible, especially in Spanish-speaking educational and research settings. The skills are Markdown instructions, not standalone applications or automated agents.

**Status:** initial release candidate (0.1.0). Cross-platform behavior and real-world adoption have not yet been established.

[Documentación en español](docs/README.es.md) · [Usage examples](examples/README.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Available skills

| Skill | Purpose |
| --- | --- |
| [jfg-redaccion](skills/jfg-redaccion/SKILL.md) | Academic and professional writing |
| [jfg-organizacion-documental](skills/jfg-organizacion-documental/SKILL.md) | Safe document classification and versioned naming |
| [jfg-investigacion-cientifica](skills/jfg-investigacion-cientifica/SKILL.md) | Research design and traceable evidence synthesis |
| [jfg-analisis-estadistico](skills/jfg-analisis-estadistico/SKILL.md) | Reproducible analysis and responsible interpretation |
| [jfg-informes-institucionales](skills/jfg-informes-institucionales/SKILL.md) | Decision-oriented institutional reporting |
| [jfg-docencia-y-libros](skills/jfg-docencia-y-libros/SKILL.md) | Instructional design, assessment and educational writing |
| [jfg-identidad-visual](skills/jfg-identidad-visual/SKILL.md) | Accessible visual communication and optional JFG style |
| [jfg-excel](skills/jfg-excel/SKILL.md) | Auditable spreadsheets and dynamic calculations |
| [jfg-actualizar](skills/jfg-actualizar/SKILL.md) | Safe comparison, updating and versioning of skills |

## Getting started

1. Choose a skill and read its `SKILL.md`.
2. Provide its instructions to your AI assistant using a supported method (for example, as conversation context).
3. Describe the task, inputs, constraints and what you want to verify.
4. Review the result before relying on it or authorizing any external action.

For environments with native skill import, consult that environment's current documentation. Import procedures and execution capabilities vary. No native integration, endorsement or compatibility with a specific provider is guaranteed. The files are deliberately free of provider-specific configuration.

## Responsible use

Use only authorized data; avoid unnecessary personal or institutional information. Preserve source records and verify outputs. AI-generated analyses, references, formulas and reports require human review. Example scenarios are fictional and do not represent actual participants or institutions.

## Development

See [version management](docs/VERSIONING.md). Run structural checks with Python 3:

```sh
python3 tests/validate_skills.py
```

The check validates repository structure, metadata and selected privacy safeguards; it cannot prove that a model follows instructions or that every privacy issue is absent.

## License

MIT. The license covers the original content distributed in this repository, not third-party applications, fonts, templates or private inputs. See [LICENSE](LICENSE).
