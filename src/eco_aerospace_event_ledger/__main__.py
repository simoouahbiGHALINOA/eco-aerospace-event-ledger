"""Run a synthetic flight-event ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoAerospaceEventLedgerStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoAerospaceEventLedgerStore(database)
        record = store.append({"kind": "flight-event", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
