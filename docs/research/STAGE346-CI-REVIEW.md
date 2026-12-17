# Stage346 CI Review

The first Stage346 validation run exposed one outdated assertion: the existing deyiş regression expected the legacy expression "ikrar vermek" exactly. The new tradition-scoped Alevi-Bektaşi profile correctly provides the shorter canonical term "ikrar" as well. The regression now accepts either form while continuing to require an explicit deyiş context.

The next validation pass must complete:
- selector profile-routing tests for Karacaoğlan, general Alevi-Bektaşi, Hatayi, Pir Sultan Abdal, Mahzuni, modern türkü and regional vocabulary;
- all 502 source-record integrity checks;
- browser runtime generation and synchronization across the five web/Android runtime mirrors;
- existing Stage293/298/299/300 regression suites.

The first rerun found a second routing issue: the ritual-term guard allowed the general Alevi-Bektaşi profile but did not yet allow the separately selected Hatayi and Pir Sultan profiles. The guard now recognizes all three explicit Alevi-Bektaşi-related profiles. The next pass found that generic folk records could outrank selected regional words; profile-specific records now receive a small routing priority while topic relevance remains the primary score. The Stage346 validation workflow is installed on the Stage345 review base so this pull request can execute the same checks.\n\nThis note does not claim that the rerun has passed. APK generation remains deferred until the full validation is green.
