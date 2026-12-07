import test from "node:test";
import assert from "node:assert/strict";
import { boardLines, formatPrice } from "../src/board.js";

test("prices use German format", () => {
  assert.equal(formatPrice(120), "1,20 €");
});

test("sold-out bakes say so", () => {
  assert.deepEqual(boardLines([{ name: "Butterbrezel", price_cents: 180, left: 0 }]), ["Butterbrezel · ausverkauft"]);
});
