# Mid-call card deadline (owner app)

The owner-app contract defines a default deadline for a mid-call question card:

```ts
export const CARD_TTL_MS = 25_000;
```

A contract test in the same tree asserts `CARD_TTL_MS === 25_000`. The demo's scripted clinic card uses this constant (`ttlSec = CARD_TTL_MS / 1000`).

This is a user-interface and contract figure. It does not prove that mid-call cards already run on a live telephone call. The demo labels that scene as simulated and in progress. The live adapter that would connect the app to the call engine is not claimed as active.

The TypeScript contract file is not copied into this repository (it is part of the app source, not of this presentation). The constant above is the whole extract.
