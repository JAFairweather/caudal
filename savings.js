/* Caudal savings ledger. One entry per leak found with Caudal methods.
   Savings are counted ONLY while a leak is shut off or repaired.
   To update: add a period, or set "repaired" to the ISO time the repair was finished. */
window.CAUDAL_SAVINGS = {
  kwhPerM3: 0.52,            // Esterones pump: about 5.4 kW for 10.4 m3/h
  leaks: [{
    id: "esterones-bv",
    network: "Esterones, Costa Rica",
    name: "Buena Vista main",
    rate: 8,                 // m3 per hour, measured at night pressure
    located: "2026-12-14",
    utcOffset: -6,           // Costa Rica
    // The leaking section is shut each night until the repair (assumed nightly since 14 Dec).
    periods: [{ from: "2026-12-14T20:00:00-06:00", to: null, startHour: 20, endHour: 5 }],
    repaired: null           // e.g. "2026-12-18T15:00:00-06:00"
  }]
};
(function () {
  var H = 3600e3, S = window.CAUDAL_SAVINGS;
  function windowHours(from, to, sh, eh, off) {   // hours inside the nightly window between two times
    if (to <= from) return 0;
    var a = from + off * H, b = to + off * H, len = ((eh - sh + 24) % 24) || 24, tot = 0;
    for (var d = Math.floor(a / (24 * H)) - 1; d <= Math.floor(b / (24 * H)); d++) {
      var ws = d * 24 * H + sh * H, we = ws + len * H;
      tot += Math.max(0, Math.min(b, we) - Math.max(a, ws));
    }
    return tot / H;
  }
  function leakHours(L, now) {
    var end = L.repaired ? Math.min(now, Date.parse(L.repaired)) : now, h = 0;
    L.periods.forEach(function (p) {
      var to = Math.min(end, p.to ? Date.parse(p.to) : end);
      h += windowHours(Date.parse(p.from), to, p.startHour, p.endHour, L.utcOffset);
    });
    if (L.repaired && now > Date.parse(L.repaired)) h += (now - Date.parse(L.repaired)) / H;
    return h;
  }
  function leakActive(L, now) {
    if (L.repaired) return now > Date.parse(L.repaired);
    return leakHours(L, now + 1000) - leakHours(L, now) > 0;
  }
  S.at = function (now) {
    var m3 = 0, rate = 0;
    S.leaks.forEach(function (L) { m3 += leakHours(L, now) * L.rate; if (leakActive(L, now)) rate += L.rate; });
    return { m3: m3, litres: m3 * 1000, kwh: m3 * S.kwhPerM3, rate: rate, kw: rate * S.kwhPerM3,
             found: S.leaks.reduce(function (s, L) { return s + L.rate; }, 0) };
  };
  S.leakHours = leakHours; S.leakActive = leakActive;
})();
