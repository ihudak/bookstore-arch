---
id: STD-API-002
title: Authenticate API callers
status: active
tags: ["bookstore:clients", "bookstore:carts", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:web", "API", "authentication", "security", "personal data"]
---
## Rule

A new endpoint that reads or changes a customer's data authenticates its caller, and never treats a caller-supplied identity, such as an e-mail in a query parameter or a request body, as proof of who is calling.

## Rationale

BookStore has no sign-in today: its existing endpoints identify a customer by the e-mail the caller sends, so anyone who knows or guesses an e-mail can act as that customer. Those endpoints predate this standard and stay as they are until sign-in exists. What this standard stops is the gap growing: every new endpoint that handles customer data would otherwise be one more to secure later.

## How to comply

- Design the endpoint to take the caller's identity from an authenticated session or token, not from a parameter.
- Until BookStore has a sign-in, a new endpoint that cannot meet this standard is a deviation: record it as an open question in its ARD or design, naming this standard, so that it is reviewed rather than shipped by default.
- Endpoints that handle no customer data, such as a catalogue read, are outside this standard.
