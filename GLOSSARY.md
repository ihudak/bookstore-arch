# Glossary

- **ADR** (architecture decision record): a numbered record in `decisions/` of one decision that binds more than one BookStore service, with its context and consequences ([ADR-0001](decisions/ADR-0001-record-architecture-decisions.md)).
- **Agent flavour**: which observability agent a service runs with, `oneAgent`, `otelAgent` or `none`, set per service in `bookstore-agents-configmap` ([STD-OBS-001](standards/STD-OBS-001-observability.md)).
- **Natural key**: an identifier with meaning outside the database that stores it, such as a book's ISBN or a client's e-mail; services use it to refer to each other's entities ([ADR-0002](decisions/ADR-0002-one-database-per-service.md)).
- **Pattern**: a proven way to build a recurring part of a service, in `patterns/`.
- **Principle**: a preference that guides choices no standard settles, in `principles/`.
- **Radar ring**: where a technology stands on the radar (`radar.yaml`): **adopt** (use it), **trial** (use it where its description says), **assess** (explore it, not in production), **hold** (no new use; existing use stays), **retire** (being removed; replace it).
- **Reference architecture**: a description of how the parts of the system fit together, in `reference-architectures/`.
- **Service port**: the Kubernetes service port through which one BookStore service is reached inside the cluster, unique per service ([STD-DEPLOY-001](standards/STD-DEPLOY-001-kubernetes-deployment.md)).
- **Standard**: a binding rule every service follows, in `standards/`.
- **Team decision**: an architecture decision a team recorded in an ARD in `bookstore-specs`; one that proves useful beyond its team can be proposed here as an ADR.
