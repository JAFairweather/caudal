# Caudal network kit

Every water network Caudal takes on gets the same identity pieces, generated from one JSON file in `networks/`:
an emblem drawn from its own elevation profile, a network colour and accent, a header lockup, a facts strip,
a "Part of Caudal" footer, and the card that lists it on caudal.earth.

    python3 kit.py networks/esterones.json ../esterones ../project

Run it again after each wiki rebuild. It removes what it added last time (between `ck:start` / `ck:end` markers) and adds it afresh.
For a new network: copy `networks/esterones.json`, change the name, place, facts, colours and profile, and run it on that network's site folder.
