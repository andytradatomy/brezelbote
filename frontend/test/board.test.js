import test from "node:test";
import assert from "node:assert/strict";
import { boardLines, formatPrice } from "../src/board.js";

test("prices use German format", () => {
  assert.equal(formatPrice(120), "1,20 €");
});

test("stock wording changes for low stock", () => {
  assert.deepEqual(
    boardLines([
      { name: "Brot 0", price_cents: 180, left: 0 },
      { name: "Brot 1", price_cents: 180, left: 1 },
      { name: "Brot 2", price_cents: 180, left: 2 },
      { name: "Brot 3", price_cents: 180, left: 3 },
      { name: "Brot 4", price_cents: 180, left: 4 },
    ]),
    [
      "Brot 0 · ausverkauft",
      "Brot 1 · 1,80 € · Fast ausverkauft",
      "Brot 2 · 1,80 € · Fast ausverkauft",
      "Brot 3 · 1,80 € · Fast ausverkauft",
      "Brot 4 · 1,80 € · noch 4",
    ]
  );
});
