---
id: STD-OPS-002
title: Service configuration
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "configuration", "Kubernetes", "operations"]
---
## Rule

A service reads the URL of every service it calls from a `DT_<SERVICE>_SERVER` environment variable with a `localhost:<port>` default, and its credentials from environment variables, which its deployment fills from `bookstore-configmap` and `bookstore-secret` respectively.

## Rationale

The same image then runs unchanged on a laptop, where the defaults point at locally started services, and in any Kubernetes namespace, where the configmap points at the cluster's services. Keeping credentials in the secret, not in the configmap, limits who can read them in the cluster to who can read the secret.

## How to comply

- Declare each dependency in the service's properties as `http.service.<service>=http://${DT_<SERVICE>_SERVER:localhost:<port>}/api/v1/<resource>`, with the port the service uses locally (books 8082, clients 8081, and so on).
- Add each new `DT_<SERVICE>_SERVER` entry to `k8s/configmap.yaml`.
- Read database credentials as `${DT_MYSQL_USER}`/`${DT_MYSQL_PASS}` or `${DT_PG_USER}`/`${DT_PG_PASS}`; the deployment loads them with `envFrom` and a `secretRef` to `bookstore-secret`.
- Put no credential in `bookstore-configmap`.
