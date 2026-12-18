/* Caudal savings ledger. One entry per leak found with Caudal methods.
   Before the repair is confirmed: the counter runs at rate x shutHoursPerDay / 24. That was the town's
   water schedule from 14 to 17 Dec 2026 (line shut 14 h a day). Since 17 Dec the leaking stretch is shut
   off around the clock, but the lower rate is kept on purpose until the repair is confirmed.
   After the repair: it runs at the full leak rate.
   TO UPDATE WHEN THE LEAK IS FIXED: set "repaired" to the ISO time the repair was finished. */
window.CAUDAL_SAVINGS = {
  kwhPerM3: 0.52,            // Esterones pump: about 5.4 kW for 10.4 m3/h
  leaks: [{
    id: "esterones-bv",
    network: "Esterones, Costa Rica",
    name: "Buena Vista main",
    rate: 8,                 // m3 per hour, measured at night pressure
    located: "2026-12-14",
    utcOffset: -6,           // Costa Rica
    from: "2026-12-14T20:00:00-06:00",   // counting starts the evening of the dig
    shutHoursPerDay: 14,     // the 14-17 Dec schedule; kept as the counting rate until the repair is confirmed
    shut: [[0, 5], [11, 16], [20, 24]],
    repaired: null           // e.g. "2026-12-18T15:00:00-06:00"
  }]
};
(function () {
  var H = 3600e3, S = window.CAUDAL_SAVINGS;
  function leakM3(L, now) {
    var from = Date.parse(L.from), rep = L.repaired ? Date.parse(L.repaired) : Infinity;
    var part = Math.max(0, Math.min(now, rep) - from) / H * L.rate * L.shutHoursPerDay / 24;
    var full = Math.max(0, now - Math.max(rep, from)) / H * L.rate;
    return part + full;
  }
  function leakRate(L, now) {
    if (now < Date.parse(L.from)) return 0;
    return L.repaired && now >= Date.parse(L.repaired) ? L.rate : L.rate * L.shutHoursPerDay / 24;
  }
  S.at = function (now) {
    var m3 = 0, rate = 0;
    S.leaks.forEach(function (L) { m3 += leakM3(L, now); rate += leakRate(L, now); });
    return { m3: m3, litres: m3 * 1000, kwh: m3 * S.kwhPerM3, rate: rate, kw: rate * S.kwhPerM3 };
  };
})();
