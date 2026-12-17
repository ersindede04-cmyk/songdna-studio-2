# Stage346 CI Review

The first Stage346 validation run exposed one outdated assertion: the existing deyiş regression expected the legacy expression "ikrar vermek" exactly. The new tradition-scoped Alevi-Bektaşi profile correctly provides the shorter canonical term "ikrar" as well. The regression now accepts either form while continuing to require an explicit deyiş context.

The next validation pass must complete:
- selector profile-routing tests for Karacaoğlan, general Alevi-Bektaşi, Hatayi, Pir Sultan Abdal, Mahzuni, modern türkü and regional vocabulary;
- all 492 source-record integrity checks;
- browser runtime generation and synchronization across the five web/Android runtime mirrors;
- existing Stage293/298/299/300 regression suites.

The Stage346 validation workflow is also installed on the Stage345 review base so this open pull request can execute the same checks.\n\nThis note does not claim that the rerun has passed. APK generation remains deferred until the full validation is green.
