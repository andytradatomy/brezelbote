export function formatPrice(cents) {
  return (cents / 100).toFixed(2).replace(".", ",") + " €";
}

export function boardLines(bakes) {
  return bakes.map((b) =>
    b.left >= 1 && b.left <= 3
      ? `${b.name} · ${formatPrice(b.price_cents)} · Fast ausverkauft`
      : b.left > 0
        ? `${b.name} · ${formatPrice(b.price_cents)} · noch ${b.left}`
        : `${b.name} · ausverkauft`
  );
}
