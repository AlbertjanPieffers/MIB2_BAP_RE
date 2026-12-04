# MIB2 BAP RE

Independent research catalogue for Volkswagen Group BAP on PQ MIB2, with separately identified MQB references.

## Contents

- [Logical device catalogue](docs/lsg/README.md): 52 configuration entries, not 52 verified wire IDs.
- `data/device_catalogue.json` and CSV: machine-readable configuration and external matches.
- `data/message_candidates.csv`: null-terminated BAP-prefixed string candidates from two firmware binaries, with file offsets.
- `data/version_labels_firmware_A.csv`: static version labels from earlier extraction.
- `data/firmware_sources.json`: hashes and sizes; no firmware redistributed.
- [Evidence and sources](docs/evidence.md).

## Limitations

No new CAN captures, wire IDs, payload sizes, function IDs or DF values have been validated by this repository. A configuration index is not a wire ID. Firmware presence does not establish support on a particular vehicle.

Run `python tools/validate.py` to check catalogue consistency.
