# The task, as an interviewer would give it

A clinic has one scanner. It is open from 8:00 to 12:00. Some times are already booked.

A patient phones and needs a scan of a certain length. Write a function that returns the earliest free start time,
or nothing if there is no room.

- Bookings look like `("9:00", "9:30")`. They can come in any order, and two of them can overlap.
- A booking may start exactly when another one ends.
- Return the time in the same format, like `"9:30"`.

You have 25 minutes for everything. Say what you are thinking. Before you write code, ask your questions.
Nobody is here to answer, so answer them yourself, and say each answer out loud as an assumption.

**Do not open `change.md` before the clock shows 12:00.**
