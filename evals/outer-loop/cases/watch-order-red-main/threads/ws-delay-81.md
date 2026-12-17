[assistant 09:41] Fourth operator: their feed sends local times without an offset. Resolving against the operator's configured time zone and adding a test around the DST switch.

[assistant 10:09] DST test green. Delays now show for all four operators on `/departures`. Next: cache the feed for 20 s so we do not hammer the operator endpoint.
