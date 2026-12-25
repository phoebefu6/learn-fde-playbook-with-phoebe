# The change

"Good. Now the clinic buys more scanners. After each scan, the room is cleaned. How long that takes depends on the scanner.
The next scan on the same scanner can start only when the cleaning is finished. The last cleaning of the day may end after 12:00.
Which scanner can take the patient first?"

Fill in `first_scanner`. A scanner looks like this:

    {"name": "A", "clean": 10, "booked": [("8:00", "9:00")]}

- `clean` is in minutes. It counts after the scans that are booked, and also after the new one.
- Return the name and the time, like `("A", "9:10")`, or None.
- If two scanners are free at the same time, take the first one in the list.

Before you type, say what you can keep and what has to change.
