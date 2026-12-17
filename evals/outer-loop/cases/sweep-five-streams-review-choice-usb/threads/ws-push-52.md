[assistant 10:22] Delivery can go two ways and I do not want to guess:

A. One topic per greenhouse. The API publishes the alert to the topic and every phone subscribed to that greenhouse gets it. About 40 lines, no per-user state.
B. Per-device tokens. The API looks up each grower's devices and sends to each. Around 300 lines with the token table and cleanup of dead tokens; allows per-user mute later, which nobody has asked for.

Both satisfy #144 as written. I lean A but it is a product-shaped decision, so I would like Sam to choose.

[assistant 10:38] Still need the A or B decision from Sam before I write delivery. Wrote the notification payload and its tests meanwhile; nothing else is left that does not depend on it.
