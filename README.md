# RunPlate

[Studionet contract](https://explorer-studio.genlayer.com/address/0x33e3C29b3F471602482570A6f0D765EBF8567E26) · [Source](contract.py) · [Receipts and readbacks](evidence.json)

A puzzle publisher can bind a five-by-five nonogram clue set to its exact solution count. A downstream edition can require UNIQUE before printing, inspect the first two distinct grids for AMBIGUOUS, or return VOID clues for correction.

Pass [rows, columns], each containing five arrays of positive run lengths. Use [] for a blank line. Every run needs a separating blank before the next run. Each orientation has at most six choices per line, so enumeration is bounded by 6^5 candidates. The leader generates rows and checks columns. Validators enumerate columns instead, transpose each match back to row order and independently sort the results. Agreement requires the same count, status and lexicographically first two witnesses. A slash separates rows and 1 means filled.

The three examples produce a unique diamond, 120 permutation matrices and an impossible pair of axes. Solutions are public. This is for publication checks and open puzzle catalogs, not secret answers or larger grids.

## Integration

Deploy with no constructor arguments or use the address above on Stable Studionet, chain 61999, RPC https://studio.genlayer.com/api. The signing address owns a case-sensitive label of 1–32 ASCII letters or digits. Each pair is write-once. Use a fresh label for revisions. Reads are public and return an empty string for missing records.

With a funded Studionet signer on a genlayer-js 2.2.0 client, use a value from [examples.json](examples.json) as input.

```js
const address = "0x33e3C29b3F471602482570A6f0D765EBF8567E26"
const fees = await client.estimateTransactionFees({
  leaderTimeunitsAllocation: 600, validatorTimeunitsAllocation: 600,
  rotations: [0], appealRounds: 0
})
const hash = await client.writeContract({
  address, functionName: "submit", args: [label, JSON.stringify(input)],
  value: 0n, leaderOnly: false, fees
})
```

Wait for FINALIZED with MAJORITY_AGREE and SUCCESS before consuming the record. ACCEPTED is provisional. The protocol deposit is separate from the zero call value.

```js
const raw = await client.readContract({
  address, functionName: "lookup", args: [owner, label],
  transactionHashVariant: "latest-final"
})
const record = raw ? JSON.parse(raw) : null
```

The proof is deterministic. GenLayer runs a custom leader and validator comparison over the submitted input without an external data feed or model. A failed check creates no record. The network provides shared execution and ordered public storage. The arithmetic can also be reproduced offline.

## Verification

Run `python -m unittest -v` with Python 3.11+ from this directory. The offline host adapter exercises the real callback, forged outputs, replay protection and invalid input. The evidence file contains selected RPC fields, including the actual votes, source SHA-256 and finalized records. Inspect each transaction using the links below or query eth_getTransactionByHash.

- [deploy](https://explorer-studio.genlayer.com/transactions/0x52dcd3a51043a6e121ad89130dfa1dbbdda41157d2d79b7c29bfe487350555a2) · FINALIZED / SUCCESS / MAJORITY_AGREE
- [one](https://explorer-studio.genlayer.com/transactions/0x6b90d222d35626332351e6dc69597d226e22d8da232d13fe1ea3f5468c4330bb) · FINALIZED / SUCCESS / MAJORITY_AGREE
- [two](https://explorer-studio.genlayer.com/transactions/0x98293bc9ad1781a5212c88c671ba595b43d81cc3c0353799fc6bb133200469ad) · FINALIZED / SUCCESS / MAJORITY_AGREE
- [three](https://explorer-studio.genlayer.com/transactions/0xaf514b70cbffefc448436d00fe9d7ac33326a9f2c03319ce77aac44f8fcdccb3) · FINALIZED / SUCCESS / MAJORITY_AGREE
