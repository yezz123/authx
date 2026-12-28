## Latest Changes

* :fire: Remove the Mendwire workflows. PR [#929](https://github.com/yezz123/authx/pull/929) by [@yezz123](https://github.com/yezz123).
* :arrow_up: Update Mendwire to 0.4.0. PR [#927](https://github.com/yezz123/authx/pull/927) by [@yezz123](https://github.com/yezz123).
* :arrow_up: Update urllib3 to 2.8.1. PR [#926](https://github.com/yezz123/authx/pull/926) by [@yezz123](https://github.com/yezz123).
* 🔒 Keep a revoked token revoked when its signature is rewritten. PR [#924](https://github.com/yezz123/authx/pull/924) by [@yezz123](https://github.com/yezz123).

### Internal

* :construction_worker: Check AuthX with Mendwire, and test Mendwire with AuthX. PR [#925](https://github.com/yezz123/authx/pull/925) by [@yezz123](https://github.com/yezz123).

## 1.8.1

This release fixes a security problem in the token blocklist. Please update if you use `set_token_blocklist`. The tokens you stored can stay as they are.

### Breaking Changes

* 🔒 Ignore a `login_type` in the `data` of a token. If you set it that way, use `AuthX(login_type=...)` instead. With `ignore_errors=False`, `create_token` raises a `ValueError` for it. PR [#923](https://github.com/yezz123/authx/pull/923) by [@yezz123](https://github.com/yezz123).

### Security Fixes

* 🔒 Refuse a token whose signature is written in another way ([GHSA-4x45-h5hf-7m95](https://github.com/yezz123/authx/security/advisories/GHSA-4x45-h5hf-7m95)). Before, a revoked token was accepted again with `=` at its end. PR [#924](https://github.com/yezz123/authx/pull/924) by [@yezz123](https://github.com/yezz123).
* 🔒 Ask the blocklist about both valid signatures of an `ES256`, `ES256K`, `ES384` or `ES512` token ([GHSA-4x45-h5hf-7m95](https://github.com/yezz123/authx/security/advisories/GHSA-4x45-h5hf-7m95)). Before, a revoked token was accepted again with the second one. PR [#924](https://github.com/yezz123/authx/pull/924) by [@yezz123](https://github.com/yezz123).
* 🔒 Do not let token data set the login type. Before, an instance without a login type could issue tokens for another instance with the same key. PR [#923](https://github.com/yezz123/authx/pull/923) by [@yezz123](https://github.com/yezz123).

### Internal

* 🔖 Release 1.8.0. PR [#922](https://github.com/yezz123/authx/pull/922) by [@yezz123](https://github.com/yezz123).

## 1.8.0

This release fixes several security problems. Please update, and use Starlette 1.0.1 or newer.

### Breaking Changes

* 🔒 With `JWT_SESSION_TRACKING=True`, every access and refresh token needs a `session_id` claim, and a session store must be set. Before, this setting did nothing. PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 An `AuthX` instance with a `login_type` rejects tokens of another login type, and tokens without one. If you set a `login_type` after you issued tokens, those users have to log in again. PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 `TokenPayload.extra_dict` contains the custom claims. Before, it was always empty. PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* ⬆️ Require Python 3.10 or newer, and update Starlette to 1.0.1 or newer in the lockfiles. No fixed Starlette supports Python 3.9. PR [#914](https://github.com/yezz123/authx/pull/914) by [@yezz123](https://github.com/yezz123).
* ➖ Remove `pytz` from the dependencies, and use `datetime.timezone` instead. If your app uses `pytz` itself, add it to your own dependencies. PR [#917](https://github.com/yezz123/authx/pull/917) by [@yezz123](https://github.com/yezz123).

### Features

* ✨ Support Python 3.15. PR [#919](https://github.com/yezz123/authx/pull/919) by [@yezz123](https://github.com/yezz123).

### Security Fixes

* 🔒 Do not refresh a revoked token, and do not undo a login or logout with an implicit refresh ([GHSA-rwhm-f8gh-m6wm](https://github.com/yezz123/authx/security/advisories/GHSA-rwhm-f8gh-m6wm)). A refresh now also keeps custom claims and scopes. Thanks to [@SuzumiyaHaruhi719](https://github.com/SuzumiyaHaruhi719) and [@HotWater-015](https://github.com/HotWater-015). PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 Reject the tokens of a revoked session, if `JWT_SESSION_TRACKING` is enabled ([GHSA-f82p-jv78-77c2](https://github.com/yezz123/authx/security/advisories/GHSA-f82p-jv78-77c2)). Thanks to [@o3oC4T](https://github.com/o3oC4T). PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 Show custom claims to policy rules, so that deny rules match ([GHSA-g57r-jrjv-xc5j](https://github.com/yezz123/authx/security/advisories/GHSA-g57r-jrjv-xc5j)). Thanks to [@o3oC4T](https://github.com/o3oC4T). PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 Reject tokens of another login type, also without `AuthManager` ([GHSA-mhcj-v44x-9gfg](https://github.com/yezz123/authx/security/advisories/GHSA-mhcj-v44x-9gfg)). Thanks to [@qw3rtyou](https://github.com/qw3rtyou). PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 Ignore reserved claims, such as `sub` and `exp`, in the `data` of `create_token`. PR [#921](https://github.com/yezz123/authx/pull/921) by [@yezz123](https://github.com/yezz123).
* 🔒 Read the request path from the scope, not from the `Host` header. With Starlette before 1.0.1 ([CVE-2026-48710](https://nvd.nist.gov/vuln/detail/CVE-2026-48710)), a client could change the path that policy rules and the implicit refresh see. PR [#913](https://github.com/yezz123/authx/pull/913) by [@yezz123](https://github.com/yezz123).

### Upgrades

* ⬆️ Update all packages, and allow `python-dateutil` 4. PR [#918](https://github.com/yezz123/authx/pull/918) by [@yezz123](https://github.com/yezz123).
* ⬆ Bump urllib3 from 2.6.3 to 2.8.0. PR [#915](https://github.com/yezz123/authx/pull/915) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.17.7 to v0.17.8. PR [#912](https://github.com/yezz123/authx/pull/912) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* Bump certifi from 2025.1.31 to 2026.10.18 in /examples. PR [#910](https://github.com/yezz123/authx/pull/910) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump certifi from 2026.6.17 to 2026.10.18. PR [#909](https://github.com/yezz123/authx/pull/909) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group across 1 directory with 3 updates. PR [#908](https://github.com/yezz123/authx/pull/908) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.17.2 to v0.17.7. PR [#907](https://github.com/yezz123/authx/pull/907) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump the python-packages group across 1 directory with 4 updates. PR [#905](https://github.com/yezz123/authx/pull/905) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump virtualenv from 21.5.1 to 21.14.13. PR [#904](https://github.com/yezz123/authx/pull/904) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pyjwt from 2.13.0 to 2.15.0. PR [#903](https://github.com/yezz123/authx/pull/903) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.59 to 3.1.62. PR [#902](https://github.com/yezz123/authx/pull/902) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump soupsieve from 2.8.4 to 2.9. PR [#898](https://github.com/yezz123/authx/pull/898) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.58 to 3.1.59. PR [#896](https://github.com/yezz123/authx/pull/896) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group with 2 updates. PR [#895](https://github.com/yezz123/authx/pull/895) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.16.4 to v0.17.2. PR [#894](https://github.com/yezz123/authx/pull/894) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump ruff from 0.16.4 to 0.16.5 in the python-packages group. PR [#893](https://github.com/yezz123/authx/pull/893) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.16.3 to v0.16.4. PR [#891](https://github.com/yezz123/authx/pull/891) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump ruff from 0.16.3 to 0.16.4 in the python-packages group. PR [#890](https://github.com/yezz123/authx/pull/890) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group with 2 updates. PR [#889](https://github.com/yezz123/authx/pull/889) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.57 to 3.1.58. PR [#888](https://github.com/yezz123/authx/pull/888) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.54 to 3.1.57. PR [#887](https://github.com/yezz123/authx/pull/887) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.16.0 to v0.16.3. PR [#886](https://github.com/yezz123/authx/pull/886) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump ruff from 0.16.0 to 0.16.1 in the python-packages group. PR [#885](https://github.com/yezz123/authx/pull/885) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.15.22 to v0.16.0. PR [#884](https://github.com/yezz123/authx/pull/884) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump the python-packages group with 2 updates. PR [#883](https://github.com/yezz123/authx/pull/883) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.52 to 3.1.54. PR [#881](https://github.com/yezz123/authx/pull/881) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.50 to 3.1.52. PR [#880](https://github.com/yezz123/authx/pull/880) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group across 1 directory with 3 updates. PR [#879](https://github.com/yezz123/authx/pull/879) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump actions/setup-python from 6 to 7. PR [#878](https://github.com/yezz123/authx/pull/878) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.15.20 to v0.15.22. PR [#877](https://github.com/yezz123/authx/pull/877) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump `ruff-pre-commit` from v0.15.18 to v0.15.20. PR [#875](https://github.com/yezz123/authx/pull/875) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump ruff from 0.15.18 to 0.15.20 in the python-packages group. PR [#874](https://github.com/yezz123/authx/pull/874) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Internal

* ✅ Stop using deprecated calls in the tests. PR [#920](https://github.com/yezz123/authx/pull/920) by [@yezz123](https://github.com/yezz123).
* 👷 Start the release notes from a push to `main`. PR [#916](https://github.com/yezz123/authx/pull/916) by [@yezz123](https://github.com/yezz123).

## 1.7.1

### Fixes

* 🐛 Add custom exception handlers and enhance OpenAPI security in AuthX. PR [#873](https://github.com/yezz123/authx/pull/873) by [@yezz123](https://github.com/yezz123).

### Upgrades

* ⬆️ Bump `ruff-pre-commit` from v0.15.17 to v0.15.18. PR [#871](https://github.com/yezz123/authx/pull/871) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump the python-packages group with 2 updates. PR [#870](https://github.com/yezz123/authx/pull/870) by [@dependabot[bot]](https://github.com/apps/dependabot).
* Bump pyjwt from 2.12.0 to 2.13.0 in /examples. PR [#867](https://github.com/yezz123/authx/pull/867) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pyjwt from 2.12.0 to 2.13.0. PR [#868](https://github.com/yezz123/authx/pull/868) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 1.7.0

### Features

* ✨ Implemented AuthManager + Policy Engine. PR [#856](https://github.com/yezz123/authx/pull/856) by [@YuexiaW](https://github.com/YuexiaW).

### Fixes

* fix: propagate specific JWT exceptions instead of raising generic JWT…. PR [#850](https://github.com/yezz123/authx/pull/850) by [@YuexiaW](https://github.com/YuexiaW).

### Upgrades

* ⬆️ Bump `ruff-pre-commit` from v0.15.13 to v0.15.16. PR [#861](https://github.com/yezz123/authx/pull/861) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump ruff from 0.15.14 to 0.15.15 in the python-packages group. PR [#862](https://github.com/yezz123/authx/pull/862) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump codecov/codecov-action from 6 to 7. PR [#863](https://github.com/yezz123/authx/pull/863) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump the python-packages group with 2 updates. PR [#860](https://github.com/yezz123/authx/pull/860) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump idna from 3.10 to 3.15. PR [#857](https://github.com/yezz123/authx/pull/857) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump `ruff-pre-commit` from v0.15.12 to v0.15.13. PR [#854](https://github.com/yezz123/authx/pull/854) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆ Bump the python-packages group with 2 updates. PR [#853](https://github.com/yezz123/authx/pull/853) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pydantic from 2.13.3 to 2.13.4 in the python-packages group. PR [#849](https://github.com/yezz123/authx/pull/849) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump gitpython from 3.1.47 to 3.1.50. PR [#847](https://github.com/yezz123/authx/pull/847) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆ Bump pytz from 2026.1.post1 to 2026.2 in the python-packages group. PR [#844](https://github.com/yezz123/authx/pull/844) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Docs

* docs: add YuexiaW as a contributor for bug. PR [#851](https://github.com/yezz123/authx/pull/851) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Internal

* ✨ Add focused edge case tests for AuthX internals . PR [#859](https://github.com/yezz123/authx/pull/859) by [@yezz123](https://github.com/yezz123).

## 1.6.0

### Breaking Changes

* ✨ Implement rate limiting and session management. PR [#826](https://github.com/yezz123/authx/pull/826) by [@yezz123](https://github.com/yezz123).

### Fixes

* feat: Granular JWT exception types in `decode_token()`. PR [#843](https://github.com/yezz123/authx/pull/843) by [@Copilot](https://github.com/apps/copilot-swe-agent).

### Upgrades

* ⬆️️ Bump `ruff-pre-commit` from v0.15.11 to v0.15.12. PR [#842](https://github.com/yezz123/authx/pull/842) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump the python-packages group with 2 updates. PR [#841](https://github.com/yezz123/authx/pull/841) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump gitpython from 3.1.46 to 3.1.47. PR [#840](https://github.com/yezz123/authx/pull/840) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.15.8 to v0.15.11. PR [#834](https://github.com/yezz123/authx/pull/834) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* Bump cryptography from 46.0.6 to 46.0.7 in /examples. PR [#835](https://github.com/yezz123/authx/pull/835) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 46.0.6 to 46.0.7. PR [#836](https://github.com/yezz123/authx/pull/836) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump the python-packages group with 2 updates. PR [#833](https://github.com/yezz123/authx/pull/833) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.15.7 to v0.15.8. PR [#832](https://github.com/yezz123/authx/pull/832) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump pygments from 2.19.2 to 2.20.0. PR [#831](https://github.com/yezz123/authx/pull/831) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump codecov/codecov-action from 5 to 6. PR [#829](https://github.com/yezz123/authx/pull/829) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump the python-packages group with 2 updates. PR [#830](https://github.com/yezz123/authx/pull/830) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 46.0.5 to 46.0.6. PR [#828](https://github.com/yezz123/authx/pull/828) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 46.0.5 to 46.0.6 in `/examples`. PR [#827](https://github.com/yezz123/authx/pull/827) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.15.6 to v0.15.7. PR [#825](https://github.com/yezz123/authx/pull/825) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump the python-packages group with 4 updates. PR [#824](https://github.com/yezz123/authx/pull/824) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 1.5.2

### Features

* ✨ Add TokenResponse model and `create_token_pair` method. PR [#821](https://github.com/yezz123/authx/pull/821) by [@yezz123](https://github.com/yezz123).

### Fixes

* ✨ Fix cookie management methods and enhance SignatureSerializer tests. PR [#820](https://github.com/yezz123/authx/pull/820) by [@yezz123](https://github.com/yezz123).

### Refactors

* ♻️ Refactor JWT key management and enhance authentication tests. PR [#822](https://github.com/yezz123/authx/pull/822) by [@yezz123](https://github.com/yezz123).

### Upgrades

* ⬆️ Bump pyjwt from 2.10.1 to 2.12.0. PR [#814](https://github.com/yezz123/authx/pull/814) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.15.5 to v0.15.6. PR [#816](https://github.com/yezz123/authx/pull/816) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* Bump pyjwt from 2.10.1 to 2.12.0 in /examples. PR [#813](https://github.com/yezz123/authx/pull/813) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump the python-packages group with 2 updates. PR [#815](https://github.com/yezz123/authx/pull/815) by [@dependabot[bot]](https://github.com/apps/dependabot).
* Bump pyasn1 from 0.4.8 to 0.6.3 in /examples. PR [#817](https://github.com/yezz123/authx/pull/817) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump pyasn1 from 0.6.2 to 0.6.3. PR [#818](https://github.com/yezz123/authx/pull/818) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.15.0 to v0.15.5. PR [#811](https://github.com/yezz123/authx/pull/811) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump the python-packages group with 5 updates. PR [#812](https://github.com/yezz123/authx/pull/812) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump the python-packages group with 3 updates. PR [#810](https://github.com/yezz123/authx/pull/810) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump the python-packages group with 3 updates. PR [#809](https://github.com/yezz123/authx/pull/809) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Docs

* 📝 Add documentation for key rotation and WebSocket authentication. PR [#823](https://github.com/yezz123/authx/pull/823) by [@yezz123](https://github.com/yezz123).

## 1.5.1

* :sparkles: feat: support Async/sync Callbacks. PR [#793](https://github.com/yezz123/authx/pull/793) by [@Antareske](https://github.com/Antareske).

### Upgrades

* ⬆️ Bump the python-packages group with 9 updates. PR [#807](https://github.com/yezz123/authx/pull/807) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 44.0.2 to 46.0.5 in /examples. PR [#806](https://github.com/yezz123/authx/pull/806) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 44.0.1 to 46.0.5. PR [#805](https://github.com/yezz123/authx/pull/805) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump python-jose from 3.3.0 to 3.4.0. PR [#801](https://github.com/yezz123/authx/pull/801) by [@dependabot[bot]](https://github.com/apps/dependabot).
* Bump starlette from 0.46.0 to 0.49.1 in /examples. PR [#803](https://github.com/yezz123/authx/pull/803) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump cryptography from 44.0.0 to 44.0.1. PR [#804](https://github.com/yezz123/authx/pull/804) by [@dependabot[bot]](https://github.com/apps/dependabot).
* Bump h11 from 0.14.0 to 0.16.0 in /examples. PR [#802](https://github.com/yezz123/authx/pull/802) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump urllib3 from 1.26.15 to 2.6.3. PR [#800](https://github.com/yezz123/authx/pull/800) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump starlette from 0.41.3 to 0.49.1. PR [#799](https://github.com/yezz123/authx/pull/799) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump pyasn1 from 0.6.1 to 0.6.2. PR [#798](https://github.com/yezz123/authx/pull/798) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump virtualenv from 20.33.1 to 20.36.1. PR [#797](https://github.com/yezz123/authx/pull/797) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.14.14 to v0.15.0. PR [#795](https://github.com/yezz123/authx/pull/795) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.14.13 to v0.14.14. PR [#791](https://github.com/yezz123/authx/pull/791) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.14.11 to v0.14.12. PR [#790](https://github.com/yezz123/authx/pull/790) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.14.10 to v0.14.11. PR [#789](https://github.com/yezz123/authx/pull/789) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* :memo: docs: add @Antareske as a contributor for code. PR [#794](https://github.com/yezz123/authx/pull/794) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Internal

* :bug: improve type annotations to fix mypy issues. PR [#796](https://github.com/yezz123/authx/pull/796) by [@yezz123](https://github.com/yezz123).

## 1.5.0

### Breaking Changes

* ✨ Implement scope management features. PR [#788](https://github.com/yezz123/authx/pull/788) by [@yezz123](https://github.com/yezz123).

### Features

* :recycle: Update CI workflow and add support for Python 3.14. PR [#782](https://github.com/yezz123/authx/pull/782) by [@yezz123](https://github.com/yezz123).
* :sparkles: Drop pydantic v1 & support only pydantic v2. PR [#781](https://github.com/yezz123/authx/pull/781) by [@yezz123](https://github.com/yezz123).

### Fixes

* :bug: Improve CSRF error handling and messaging. PR [#783](https://github.com/yezz123/authx/pull/783) by [@yezz123](https://github.com/yezz123).
* 🔧 Refactor token retrieval methods in AuthX class. PR [#780](https://github.com/yezz123/authx/pull/780) by [@yezz123](https://github.com/yezz123).
* 🐛 Enhance CSRF token error handling and simplify token location. PR [#779](https://github.com/yezz123/authx/pull/779) by [@yezz123](https://github.com/yezz123).
* 🐛  use refresh parameter in `_get_token_from_headers()`. PR [#776](https://github.com/yezz123/authx/pull/776) by [@NeViNez](https://github.com/NeViNez).

### Upgrades

* ⬆️️ Bump ruff-pre-commit from v0.14.6 to v0.14.10. PR [#777](https://github.com/yezz123/authx/pull/777) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.14.1 to v0.14.6. PR [#773](https://github.com/yezz123/authx/pull/773) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump actions/checkout from 5 to 6. PR [#774](https://github.com/yezz123/authx/pull/774) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.11 to v0.14.1. PR [#770](https://github.com/yezz123/authx/pull/770) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump astral-sh/setup-uv from 6 to 7. PR [#772](https://github.com/yezz123/authx/pull/772) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump actions/setup-python from 5 to 6. PR [#769](https://github.com/yezz123/authx/pull/769) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.10 to v0.12.11. PR [#768](https://github.com/yezz123/authx/pull/768) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.9 to v0.12.10. PR [#767](https://github.com/yezz123/authx/pull/767) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.3 to v0.12.9. PR [#764](https://github.com/yezz123/authx/pull/764) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump actions/checkout from 4 to 5. PR [#766](https://github.com/yezz123/authx/pull/766) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️ Bump samuelcolvin/check-python-version from 4.1 to 5. PR [#765](https://github.com/yezz123/authx/pull/765) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.2 to v0.12.3. PR [#762](https://github.com/yezz123/authx/pull/762) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.12.1 to v0.12.2. PR [#761](https://github.com/yezz123/authx/pull/761) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.13 to v0.12.1. PR [#760](https://github.com/yezz123/authx/pull/760) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.12 to v0.11.13. PR [#759](https://github.com/yezz123/authx/pull/759) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.11 to v0.11.12. PR [#757](https://github.com/yezz123/authx/pull/757) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* 📝 Update README for AuthX. PR [#785](https://github.com/yezz123/authx/pull/785) by [@yezz123](https://github.com/yezz123).
* 📝 Update documentation for AuthX features and usage. PR [#784](https://github.com/yezz123/authx/pull/784) by [@yezz123](https://github.com/yezz123).
* 📝  add @NeViNez as a contributor for bug. PR [#778](https://github.com/yezz123/authx/pull/778) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Internal

* ✨ Add Jinja2 template engine support documentation and examples. PR [#787](https://github.com/yezz123/authx/pull/787) by [@yezz123](https://github.com/yezz123).
* :sparkles: Add dual token location pattern documentation and example. PR [#786](https://github.com/yezz123/authx/pull/786) by [@yezz123](https://github.com/yezz123).

## 1.4.3

### Features

* ✨ added support for `JWT_COOKIE_HTTP_ONLY`. PR [#755](https://github.com/yezz123/authx/pull/755) by [@Evergreenies](https://github.com/Evergreenies).

### Fixes

* 🐛  Fix Examples bugs. PR [#753](https://github.com/yezz123/authx/pull/753) by [@Evergreenies](https://github.com/Evergreenies).

### Upgrades

* ⬆️️ Bump `ruff-pre-commit` from v0.11.9 to v0.11.11. PR [#751](https://github.com/yezz123/authx/pull/751) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.6 to v0.11.9. PR [#750](https://github.com/yezz123/authx/pull/750) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️ Bump astral-sh/setup-uv from 5 to 6. PR [#749](https://github.com/yezz123/authx/pull/749) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.5 to v0.11.6. PR [#748](https://github.com/yezz123/authx/pull/748) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.11.2 to v0.11.5. PR [#747](https://github.com/yezz123/authx/pull/747) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* 📝 add @Evergreenies as a contributor for code. PR [#754](https://github.com/yezz123/authx/pull/754) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Internal

* :recycle: change the Package ecosystem to `uv`. PR [#744](https://github.com/yezz123/authx/pull/744) by [@yezz123](https://github.com/yezz123).

## 1.4.2

### Features

* ♻️ Deprecate data keyword argument in `decode_token`. PR [#741](https://github.com/yezz123/authx/pull/741) by [@lmasikl](https://github.com/lmasikl).

### Upgrades

* ⬆️️ Bump `ruff-pre-commit` from v0.9.10 to v0.11.2. PR [#743](https://github.com/yezz123/authx/pull/743) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.9.9 to v0.9.10. PR [#740](https://github.com/yezz123/authx/pull/740) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.9.7 to v0.9.9. PR [#739](https://github.com/yezz123/authx/pull/739) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.9.6 to v0.9.7. PR [#735](https://github.com/yezz123/authx/pull/735) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.9.4 to v0.9.6. PR [#733](https://github.com/yezz123/authx/pull/733) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ [pre-commit.ci] pre-commit autoupdate. PR [#732](https://github.com/yezz123/authx/pull/732) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Update pytz requirement in the python-packages group. PR [#731](https://github.com/yezz123/authx/pull/731) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ [pre-commit.ci] pre-commit autoupdate. PR [#730](https://github.com/yezz123/authx/pull/730) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.9.1 to v0.9.2. PR [#729](https://github.com/yezz123/authx/pull/729) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.8.6 to v0.9.1. PR [#728](https://github.com/yezz123/authx/pull/728) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump `ruff-pre-commit` from v0.8.4 to v0.8.6 . PR [#727](https://github.com/yezz123/authx/pull/727) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump astral-sh/setup-uv from 4 to 5. PR [#724](https://github.com/yezz123/authx/pull/724) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Docs

* 📝 add @lmasikl as a contributor for code. PR [#742](https://github.com/yezz123/authx/pull/742) by [@allcontributors[bot]](https://github.com/apps/allcontributors).
* 📝 Update documentation for AuthX. PR [#737](https://github.com/yezz123/authx/pull/737) by [@yezz123](https://github.com/yezz123).

### Internal

* ✨ Add examples for AuthX authentication. PR [#738](https://github.com/yezz123/authx/pull/738) by [@yezz123](https://github.com/yezz123).
* 🏗️ Update CI workflow to use only Ubuntu. PR [#736](https://github.com/yezz123/authx/pull/736) by [@yezz123](https://github.com/yezz123).
* 🔧  Remove requirements from the build target. PR [#726](https://github.com/yezz123/authx/pull/726) by [@yezz123](https://github.com/yezz123).
* 🔧 Update release workflow to use `astral-sh/setup-uv`. PR [#723](https://github.com/yezz123/authx/pull/723) by [@yezz123](https://github.com/yezz123).

## 1.4.1

### Features

* ✨ Support async sessions. PR [#709](https://github.com/yezz123/authx/pull/709) by [@callamd](https://github.com/callamd).

### Internal

* 🗑️ Deprecate MemoryIO class and associated tests. PR [#721](https://github.com/yezz123/authx/pull/721) by [@yezz123](https://github.com/yezz123).
* 🔧  Enhance the Project Dependencies to be fully migrated to UV. PR [#711](https://github.com/yezz123/authx/pull/711) by [@yezz123](https://github.com/yezz123).

### Docs

* 📝 Update installation instructions to simplify pip install command. PR [#722](https://github.com/yezz123/authx/pull/722) by [@yezz123](https://github.com/yezz123).
* 📝 Update documentation for installation and command usage. PR [#718](https://github.com/yezz123/authx/pull/718) by [@yezz123](https://github.com/yezz123).
* 📝 add @callamd as a contributor for code. PR [#710](https://github.com/yezz123/authx/pull/710) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Upgrades

* ⬆️️️ Bump `ruff-pre-commit` from v0.8.1 to v0.8.4. PR [#719](https://github.com/yezz123/authx/pull/719) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️ Bump ruff-pre-commit from v0.8.0 to v0.8.1. PR [#707](https://github.com/yezz123/authx/pull/707) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump the python-packages group with 17 updates. PR [#706](https://github.com/yezz123/authx/pull/706) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump `ruff-pre-commit` from v0.7.4 to v0.8.0. PR [#705](https://github.com/yezz123/authx/pull/705) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️ Bump `ruff-pre-commit` from v0.7.3 to v0.7.4. PR [#703](https://github.com/yezz123/authx/pull/703) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump codecov/codecov-action from 4 to 5. PR [#701](https://github.com/yezz123/authx/pull/701) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump `ruff-pre-commit` from v0.7.2 to v0.7.3. PR [#699](https://github.com/yezz123/authx/pull/699) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump pypa/gh-action-pypi-publish from 1.11.0 to 1.12.2. PR [#697](https://github.com/yezz123/authx/pull/697) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Upgrade the uv setup package to 4.1. PR [#700](https://github.com/yezz123/authx/pull/700) by [@yezz123](https://github.com/yezz123).
* ⬆️️️ Bump `ruff-pre-commit` from v0.7.1 to v0.7.2. PR [#696](https://github.com/yezz123/authx/pull/696) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump the python-packages group with 8 updates. PR [#694](https://github.com/yezz123/authx/pull/694) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️ Bump pypa/gh-action-pypi-publish from 1.10.3 to 1.11.0. PR [#695](https://github.com/yezz123/authx/pull/695) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump `ruff-pre-commit` from v0.7.0 to v0.7.1. PR [#693](https://github.com/yezz123/authx/pull/693) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump the python-packages group with 7 updates. PR [#692](https://github.com/yezz123/authx/pull/692) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump `ruff-pre-commit` from v0.6.9 to v0.7.0. PR [#690](https://github.com/yezz123/authx/pull/690) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️ Bump the python-packages group with 12 updates. PR [#689](https://github.com/yezz123/authx/pull/689) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 1.4.0

__Note:__ This release contains breaking changes, Dropping support for Python 3.8, and adding support for Python 3.13.

### Breaking Changes

* 🔧 Add support for Python 3.13. PR [#687](https://github.com/yezz123/authx/pull/687) by [@yezz123](https://github.com/yezz123).

### Fixes

* 🐛 fix Missing `Audience` & `Issuer` in the verify token. PR [#686](https://github.com/yezz123/authx/pull/686) by [@yezz123](https://github.com/yezz123).

### Upgrades

* ⬆️️️ Bump starlette from 0.39.2 to 0.40.0. PR [#688](https://github.com/yezz123/authx/pull/688) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump the python-packages group with 16 updates. PR [#685](https://github.com/yezz123/authx/pull/685) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️ Bump the Pre-commit Dependencies Version. PR [#684](https://github.com/yezz123/authx/pull/684) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️ Bump pypa/gh-action-pypi-publish from 1.10.2 to 1.10.3. PR [#681](https://github.com/yezz123/authx/pull/681) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️ Update dependencies in `uv.lock`. PR [#680](https://github.com/yezz123/authx/pull/680) by [@yezz123](https://github.com/yezz123).
* ⬆️️️ Bump `ruff-pre-commit` from v0.6.7 to v0.6.8. PR [#678](https://github.com/yezz123/authx/pull/678) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* 📝 Fix Pydantic Version in the documentation. PR [#679](https://github.com/yezz123/authx/pull/679) by [@yezz123](https://github.com/yezz123).

### Internal

* ♻️ Refactor pyproject to add dev dependencies in uv tool. PR [#676](https://github.com/yezz123/authx/pull/676) by [@yezz123](https://github.com/yezz123).

## 1.3.1

### Upgrades

* ⬆️️️️ Bump `ruff-pre-commit` from v0.6.5 to v0.6.7. PR [#673](https://github.com/yezz123/authx/pull/673) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump pypa/gh-action-pypi-publish from 1.10.1 to 1.10.2. PR [#672](https://github.com/yezz123/authx/pull/672) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️ Bump ruff-pre-commit from v0.6.4 to v0.6.5. PR [#671](https://github.com/yezz123/authx/pull/671) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump ruff-pre-commit from v0.6.3 to v0.6.4. PR [#670](https://github.com/yezz123/authx/pull/670) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump pypa/gh-action-pypi-publish from 1.10.0 to 1.10.1. PR [#669](https://github.com/yezz123/authx/pull/669) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Bump cryptography from 43.0.0 to 43.0.1. PR [#668](https://github.com/yezz123/authx/pull/668) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️ Bump ruff-pre-commit from v0.6.2 to v0.6.3. PR [#667](https://github.com/yezz123/authx/pull/667) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump ruff-pre-commit from v0.6.1 to v0.6.2. PR [#662](https://github.com/yezz123/authx/pull/662) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump pypa/gh-action-pypi-publish from 1.9.0 to 1.10.0. PR [#665](https://github.com/yezz123/authx/pull/665) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️ Bump ruff-pre-commit from v0.5.7 to v0.6.1. PR [#659](https://github.com/yezz123/authx/pull/659) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump ruff-pre-commit from v0.5.6 to v0.5.7. PR [#656](https://github.com/yezz123/authx/pull/656) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump ruff-pre-commit from v0.5.5 to v0.5.6. PR [#654](https://github.com/yezz123/authx/pull/654) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️ Bump the python-packages group with 5 updates. PR [#652](https://github.com/yezz123/authx/pull/652) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️ Bump ruff-pre-commit from v0.5.4 to v0.5.5. PR [#653](https://github.com/yezz123/authx/pull/653) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Update uv version to `0.2.30`. PR [#650](https://github.com/yezz123/authx/pull/650) by [@pinchXOXO](https://github.com/pinchXOXO).
* ⬆️️️️ Bump ruff-pre-commit from v0.5.2 to v0.5.4. PR [#648](https://github.com/yezz123/authx/pull/648) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* ♻️ Refactor documentation requirements. PR [#674](https://github.com/yezz123/authx/pull/674) by [@yezz123](https://github.com/yezz123).
* 📝 add @jor-rit as a contributor for platform. PR [#666](https://github.com/yezz123/authx/pull/666) by [@allcontributors[bot]](https://github.com/apps/allcontributors).
* 🍱 Optimize images sizes. PR [#651](https://github.com/yezz123/authx/pull/651) by [@imgbot[bot]](https://github.com/apps/imgbot).
* 📝 Update image URL in different pages & Fix naming typo. PR [#649](https://github.com/yezz123/authx/pull/649) by [@yezz123](https://github.com/yezz123).
* 🔧 Re-organize `mkdocs` configuration & add new plugins. PR [#646](https://github.com/yezz123/authx/pull/646) by [@yezz123](https://github.com/yezz123).

### Internal

* :wrench: Drop Python 3.8 version matrix in CI workflow. PR [#675](https://github.com/yezz123/authx/pull/675) by [@yezz123](https://github.com/yezz123).
* 🐛  add `itsdangerous` to project dependencies level. PR [#664](https://github.com/yezz123/authx/pull/664) by [@jor-rit](https://github.com/jor-rit).

## 1.3.0

### Features

* 🔧 Support both pydantic versions. PR [#638](https://github.com/yezz123/authx/pull/638) by [@yezz123](https://github.com/yezz123).

### Fixes

* 🐛 fix unsupported comparison between two type instances. PR [#643](https://github.com/yezz123/authx/pull/643) by [@yezz123](https://github.com/yezz123).
* 🐛 add support for additional data in JWT token creation and decoding. PR [#641](https://github.com/yezz123/authx/pull/641) by [@yezz123](https://github.com/yezz123).

### Refactors

* ♻️ Refactor `_CallbackHandler` to handle optional model instances. PR [#640](https://github.com/yezz123/authx/pull/640) by [@yezz123](https://github.com/yezz123).

### Upgrades

* ⬆️️️️ Bump ruff-pre-commit from v0.5.1 to v0.5.2. PR [#644](https://github.com/yezz123/authx/pull/644) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Update uv version to `0.2.24`. PR [#642](https://github.com/yezz123/authx/pull/642) by [@pinchXOXO](https://github.com/pinchXOXO).
* ⬆️️️️ Bump `ruff-pre-commit` from v0.5.0 to v0.5.1. PR [#639](https://github.com/yezz123/authx/pull/639) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

## 1.2.1

### Upgrades

* ⬆️️️️️ Bump certifi from `2024.6.2` to `2024.7.4`. PR [#637](https://github.com/yezz123/authx/pull/637) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Update pydantic and pydantic-core versions to 2.8.0 and 2.20.0. PR [#635](https://github.com/yezz123/authx/pull/635) by [@yezz123](https://github.com/yezz123).
* ⬆️️️️️ Bump `ruff-pre-commit` from v0.4.10 to v0.5.0. PR [#634](https://github.com/yezz123/authx/pull/634) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Bump `uv` version to `0.2.18`. PR [#632](https://github.com/yezz123/authx/pull/632) by [@pg365](https://github.com/pg365).
* ⬆️️️️️ Bump `ruff-pre-commit` from v0.4.9 to v0.4.10. PR [#627](https://github.com/yezz123/authx/pull/627) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

### Docs

* 📝 add @pg365 as a contributor for Dependencies. PR [#633](https://github.com/yezz123/authx/pull/633) by [@allcontributors[bot]](https://github.com/apps/allcontributors).

### Internal

* ♻️ Refactor CSRF token retrieval. PR [#636](https://github.com/yezz123/authx/pull/636) by [@yezz123](https://github.com/yezz123).
* 🐛 Add edge cases Tests for error module. PR [#631](https://github.com/yezz123/authx/pull/631) by [@yezz123](https://github.com/yezz123).
* ♻️ Test Edge cases &  Refactor `SignatureSerializer` & `_CallbackHandler` tests. PR [#625](https://github.com/yezz123/authx/pull/625) by [@yezz123](https://github.com/yezz123).
* 🔧 automate Labeling PRs by Dependabot. PR [#628](https://github.com/yezz123/authx/pull/628) by [@yezz123](https://github.com/yezz123).

## 1.2.0

### Features

* 🔧 Update Python versions for `mypy` workflow. PR [#603](https://github.com/yezz123/authx/pull/603) by [@yezz123](https://github.com/yezz123).

### Refactors

* 🔧 Remove `no-untyped-def` from disabled error codes. PR [#621](https://github.com/yezz123/authx/pull/621) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove `arg-type` from disabled error codes. PR [#619](https://github.com/yezz123/authx/pull/619) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove `dict-item` from disabled error codes. PR [#617](https://github.com/yezz123/authx/pull/617) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove `call-arg` from disabled error codes. PR [#616](https://github.com/yezz123/authx/pull/616) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove return-value from disabled error codes. PR [#615](https://github.com/yezz123/authx/pull/615) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove `call-overload` from disabled error codes. PR [#613](https://github.com/yezz123/authx/pull/613) by [@yezz123](https://github.com/yezz123).
* 🔧 Remove `type-arg` from disabled error codes. PR [#612](https://github.com/yezz123/authx/pull/612) by [@yezz123](https://github.com/yezz123).
* 🐛  remove `print()` in the release file. PR [#594](https://github.com/yezz123/authx/pull/594) by [@pinchXOXO](https://github.com/pinchXOXO).

### Upgrades

* ⬆️️️️️ Bump urllib3 from 2.2.1 to 2.2.2 in /requirements. PR [#622](https://github.com/yezz123/authx/pull/622) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Bump `ruff-pre-commit` from v0.4.8 to v0.4.9. PR [#623](https://github.com/yezz123/authx/pull/623) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.14 to 1.9.0. PR [#620](https://github.com/yezz123/authx/pull/620) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Bump `ruff-pre-commit` from v0.4.7 to v0.4.8. PR [#601](https://github.com/yezz123/authx/pull/601) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Bump the python-packages group with 2 updates. PR [#600](https://github.com/yezz123/authx/pull/600) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Bump `ruff-pre-commit` from v0.4.5 to v0.4.7. PR [#598](https://github.com/yezz123/authx/pull/598) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ [pre-commit.ci] pre-commit autoupdate. PR [#597](https://github.com/yezz123/authx/pull/597) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Bump the python-packages group with 4 updates. PR [#596](https://github.com/yezz123/authx/pull/596) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ⬆️️️️️ Update uv version to `0.2.3`. PR [#595](https://github.com/yezz123/authx/pull/595) by [@pinchXOXO](https://github.com/pinchXOXO).

### Docs

* 📝 Update meta information. PR [#614](https://github.com/yezz123/authx/pull/614) by [@yezz123](https://github.com/yezz123).

### Internal

* 🔨 Integrate `mypy` and enhance `typing` in code. PR [#532](https://github.com/yezz123/authx/pull/532) by [@yezz123](https://github.com/yezz123).
* 🔧 Separate CI of testing from Release one . PR [#593](https://github.com/yezz123/authx/pull/593) by [@yezz123](https://github.com/yezz123).

## 1.1.3

### Features

* ♻️ Replaces use of default mutable arguments. PR [#589](https://github.com/yezz123/authx/pull/589) by [@yezz123](https://github.com/yezz123).

### Upgrades

* Bump requests from 2.31.0 to 2.32.2 in /requirements. PR [#592](https://github.com/yezz123/authx/pull/592) by [@dependabot[bot]](https://github.com/apps/dependabot).
* ☔ [pre-commit.ci] pre-commit autoupdate. PR [#590](https://github.com/yezz123/authx/pull/590) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ☔ [pre-commit.ci] pre-commit autoupdate. PR [#585](https://github.com/yezz123/authx/pull/585) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).
* ⬆️️️️️ Bump jinja2 from 3.1.3 to 3.1.4 in /requirements. PR [#584](https://github.com/yezz123/authx/pull/584) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Internal

* 🔧 Update CI workflow, by adding release process. PR [#586](https://github.com/yezz123/authx/pull/586) by [@yezz123](https://github.com/yezz123).
* 🔧 Update build targets & add `hatch-fancy-pypi-readme`. PR [#588](https://github.com/yezz123/authx/pull/588) by [@yezz123](https://github.com/yezz123).
* 🔧 Add codespell hook for spell checking. PR [#587](https://github.com/yezz123/authx/pull/587) by [@yezz123](https://github.com/yezz123).

## 1.1.2

### Docs

* 📝 Update badges and links in README. PR [#583](https://github.com/yezz123/authx/pull/583) by [@yezz123](https://github.com/yezz123).
* 📝  Refactor route decorators to use `@app.get` instead of `@app.route`. PR [#576](https://github.com/yezz123/authx/pull/576) by [@yezz123](https://github.com/yezz123).

### Internal

* 🔧 remove linting step from CI. PR [#578](https://github.com/yezz123/authx/pull/578) by [@yezz123](https://github.com/yezz123).
* :recycle: refactor `datetime` function. PR [#580](https://github.com/yezz123/authx/pull/580) by [@yezz123](https://github.com/yezz123).
* 👷 Add extra job to run additional tests with Redis service. PR [#581](https://github.com/yezz123/authx/pull/581) by [@yezz123](https://github.com/yezz123).

### Dependencies

* ⬆️️️️️ Update `uv` version in CI. PR [#582](https://github.com/yezz123/authx/pull/582) by [@pinchXOXO](https://github.com/pinchXOXO).
* [pre-commit.ci] pre-commit autoupdate. PR [#579](https://github.com/yezz123/authx/pull/579) by [@pre-commit-ci[bot]](https://github.com/apps/pre-commit-ci).

## 1.1.1

### Internal

* ✅ Fix skipped tests & Add coverage pragmas. PR [#571](https://github.com/yezz123/authx/pull/571) by [@yezz123](https://github.com/yezz123).
* 🔧 drop The action `hynek/build-and-inspect-python-package`. PR [#570](https://github.com/yezz123/authx/pull/570) by [@yezz123](https://github.com/yezz123).

### Dependencies

* ⬆️️️️️ Upgrade Pydantic version. PR [#574](https://github.com/yezz123/authx/pull/574) by [@yezz123](https://github.com/yezz123).
* ⬆️️️️️  Bump `idna` from 3.6 to 3.7. PR [#573](https://github.com/yezz123/authx/pull/573) by [@dependabot[bot]](https://github.com/apps/dependabot).

### Documentation

* ♻️ Refactor Installation of `authx_extra` package. PR [#575](https://github.com/yezz123/authx/pull/575) by [@yezz123](https://github.com/yezz123).
* 📝 Add extra API documentation files. PR [#569](https://github.com/yezz123/authx/pull/569) by [@yezz123](https://github.com/yezz123).

## 1.1.0

### Core

* ✨ Add FastAPI dependencies for token operations in route logic. PR [#566](https://github.com/yezz123/authx/pull/566) by [@yezz123](https://github.com/yezz123).
* ♻️ Refactor error message constants. PR [#565](https://github.com/yezz123/authx/pull/565) by [@yezz123](https://github.com/yezz123).

### Internal

* ✅ Add new test cases for access location and blocklist token. PR [#568](https://github.com/yezz123/authx/pull/568) by [@yezz123](https://github.com/yezz123).

### Dependencies

* ⬆️️️️️ Bump dependencies in requirements files. PR [#567](https://github.com/yezz123/authx/pull/567) by [@yezz123](https://github.com/yezz123).
* ⬆️️️️️ Bump pillow from 10.2.0 to 10.3.0 in /requirements. PR [#564](https://github.com/yezz123/authx/pull/564) by [@dependabot[bot]](https://github.com/apps/dependabot).

## 1.0.0

### Core

* ✨ authx Revamp - V1.0.0. PR [#446](https://github.com/yezz123/authx/pull/446) by [@yezz123](https://github.com/yezz123)
* ♻️ Refactor & Rebuild Functionalities in authx. PR [#454](https://github.com/yezz123/authx/pull/454) by [@yezz123](https://github.com/yezz123)
* ✨ Migrate Authx to use pydantic v2. PR [#531](https://github.com/yezz123/authx/pull/531) by [@yezz123](https://github.com/yezz123)
* ✨ Handle catch-all signature errors. PR [#538](https://github.com/yezz123/authx/pull/538) by [@yezz123](https://github.com/yezz123)
* ♻️ Drop External Libraries in favour of `authx-extra`. PR [#506](https://github.com/yezz123/authx/pull/506) by [@yezz123](https://github.com/yezz123)

### Internal

* 🐛 fix Continuous Integration Badge. PR [#455](https://github.com/yezz123/authx/pull/455) by [@yezz123](https://github.com/yezz123)
* ♻️ use pip-tool to autogenerate dependencies. PR [#478](https://github.com/yezz123/authx/pull/478) by [@yezz123](https://github.com/yezz123)
* 🔧 Run tests against `py38`. PR [#480](https://github.com/yezz123/authx/pull/480) by [@yezz123](https://github.com/yezz123)
* ✨ add support for ruff linter. PR [#497](https://github.com/yezz123/authx/pull/497) by [@yezz123](https://github.com/yezz123)
* 🔧 Group dependencies on dependabot updates. PR [#523](https://github.com/yezz123/authx/pull/523) by [@yezz123](https://github.com/yezz123)
* 👷 Add setup for uv and use uv for dependency installation. PR [#537](https://github.com/yezz123/authx/pull/537) by [@yezz123](https://github.com/yezz123)
* 💸 Add Support for Polar. PR [#536](https://github.com/yezz123/authx/pull/536) by [@yezz123](https://github.com/yezz123)
* ✅ Add test case for garbage collection of old sessions. PR [#539](https://github.com/yezz123/authx/pull/539) by [@yezz123](https://github.com/yezz123)
* 🍻 Add tests for several functions & Bump coverage. PR [#540](https://github.com/yezz123/authx/pull/540) by [@yezz123](https://github.com/yezz123)
* 🔨 Update `setup-uv` and specify virtual environment path. PR [#542](https://github.com/yezz123/authx/pull/542) by [@yezz123](https://github.com/yezz123)
* 🍱 update `pydantic` classifiers from v1 to v2. PR [#545](https://github.com/yezz123/authx/pull/545) by [@yezz123](https://github.com/yezz123)
* 🔨 Update script to use uv instead of pip-compile. PR [#549](https://github.com/yezz123/authx/pull/549) by [@yezz123](https://github.com/yezz123)
* 👷 Add uv-version for uv action. PR [#551](https://github.com/yezz123/authx/pull/551) by [@yezz123](https://github.com/yezz123)
* 🔨 Add Latest Changes workflow. PR [#562](https://github.com/yezz123/authx/pull/562) by [@yezz123](https://github.com/yezz123)

### Documentation

* 📝 overrides template & Include google analytics. PR [#482](https://github.com/yezz123/authx/pull/482) by [@yezz123](https://github.com/yezz123)
* 📝 Add Extra documentation to authx. PR [#483](https://github.com/yezz123/authx/pull/483) by [@yezz123](https://github.com/yezz123)
* 📝 Update `OAuth2` external middleware. PR [#514](https://github.com/yezz123/authx/pull/514) by [@yezz123](https://github.com/yezz123)
* 📝 Add Basic Documentation for authx core. PR [#513](https://github.com/yezz123/authx/pull/513) by [@yezz123](https://github.com/yezz123)
* 📝 Add `mkdocstrings` to mkdocs configuration. PR [#552](https://github.com/yezz123/authx/pull/552) by [@yezz123](https://github.com/yezz123)
* ♻️ refactor documentation. PR [#557](https://github.com/yezz123/authx/pull/557) by [@yezz123](https://github.com/yezz123)
* 📝 Add guide on accessing payload data in routes. PR [#558](https://github.com/yezz123/authx/pull/558) by [@yezz123](https://github.com/yezz123)
* ✨ Add Documentation & Fix Linting Rules. PR [#559](https://github.com/yezz123/authx/pull/559) by [@yezz123](https://github.com/yezz123)
* ✨ Update social plugin configuration. PR [#561](https://github.com/yezz123/authx/pull/561) by [@yezz123](https://github.com/yezz123)

### Dependencies

* ⬆️️️️️ Update typing-extensions requirement from <4.6.0,>=3.7.4 to >=3.7.4,<4.7.0. PR [#458](https://github.com/yezz123/authx/pull/458) by @dependabot
* ⬆️️️️️ Bump itsdangerous from 2.0.1 to 2.1.2. PR [#457](https://github.com/yezz123/authx/pull/457) by @dependabot
* ⬆️️️️️ Bump sqlalchemy from 1.4.37 to 2.0.15. PR [#456](https://github.com/yezz123/authx/pull/456) by @dependabot
* ⬆️️️️️ Update fastapi requirement from <0.96.0,>=0.65.2 to >=0.65.2,<0.97.0. PR [#463](https://github.com/yezz123/authx/pull/463) by @dependabot
* ⬆️️️️️ Update starlette requirement from <0.27.1,>=0.14.02 to >=0.14.02,<0.28.1. PR [#468](https://github.com/yezz123/authx/pull/468) by @dependabot
* ⬆️️️️️ Update pyinstrument requirement from <4.5.0,>=4.1.1 to >=4.1.1,<4.6.0. PR [#466](https://github.com/yezz123/authx/pull/466) by @dependabot
* ⬆️️️️️ Bump pytest from 7.3.1 to 7.3.2. PR [#464](https://github.com/yezz123/authx/pull/464) by @dependabot
* ⬆️️️️️ Bump sqlalchemy from 2.0.15 to 2.0.16. PR [#465](https://github.com/yezz123/authx/pull/465) by @dependabot
* ⬆️️️️️ Update fastapi requirement from <0.97.0,>=0.65.2 to >=0.65.2,<0.98.0. PR [#467](https://github.com/yezz123/authx/pull/467) by @dependabot
* ⬆️️️️️ Bump pre-commit from 3.3.2 to 3.3.3. PR [#469](https://github.com/yezz123/authx/pull/469) by @dependabot
* ⬆️️️️️ Bump sqlalchemy from 2.0.16 to 2.0.17. PR [#471](https://github.com/yezz123/authx/pull/471) by @dependabot
* ⬆️️️️️ Bump mypy from 1.3.0 to 1.4.0. PR [#472](https://github.com/yezz123/authx/pull/472) by @dependabot
* ⬆️️️️️ Bump pytest from 7.3.2 to 7.4.0. PR [#473](https://github.com/yezz123/authx/pull/473) by @dependabot
* ⬆️️️️️ Update fastapi requirement from <0.98.0,>=0.65.2 to >=0.65.2,<0.99.0. PR [#474](https://github.com/yezz123/authx/pull/474) by @dependabot
* ⬆️️️️️ Update redis requirement from <4.5.6,>=4.3.3 to >=4.3.3,<4.6.1. PR [#477](https://github.com/yezz123/authx/pull/477) by @dependabot
* ⬆️️️️️ Bump mypy from 1.4.0 to 1.4.1. PR [#476](https://github.com/yezz123/authx/pull/476) by @dependabot
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.6 to 1.8.7. PR [#479](https://github.com/yezz123/authx/pull/479) by @dependabot
* ⬆️️️️️️ Bump cryptography from 41.0.1 to 41.0.2. PR [#485](https://github.com/yezz123/authx/pull/485) by @dependabot
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.7 to 1.8.8. PR [#486](https://github.com/yezz123/authx/pull/486) by @dependabot
* ⬆️️️️️️ Bump certifi from 2023.5.7 to 2023.7.22. PR [#487](https://github.com/yezz123/authx/pull/487) by @dependabot
* ⬆️️️️️️ Bump cryptography from 41.0.2 to 41.0.3. PR [#488](https://github.com/yezz123/authx/pull/488) by @dependabot
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.8 to 1.8.10. PR [#489](https://github.com/yezz123/authx/pull/489) by @dependabot
* ⬆️️️️️ Bump actions/checkout from 3 to 4. PR [#491](https://github.com/yezz123/authx/pull/491) by @dependabot
* ⬆️️️️️️ Upgrade Dependencies. PR [#492](https://github.com/yezz123/authx/pull/492) by [@yezz123](https://github.com/yezz123)
* ⬆️️️️️️ Bump urllib3 from 2.0.5 to 2.0.6. PR [#493](https://github.com/yezz123/authx/pull/493) by @dependabot
* ⬆️️️️️️ Include Python 3.12. PR [#494](https://github.com/yezz123/authx/pull/494) by [@yezz123](https://github.com/yezz123)
* ⬆️️️️️️ Bump urllib3 from 2.0.6 to 2.0.7. PR [#495](https://github.com/yezz123/authx/pull/495) by @dependabot
* ⬆️️️️️️ Bump cryptography from 41.0.4 to 41.0.6. PR [#498](https://github.com/yezz123/authx/pull/498) by @dependabot
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.10 to 1.8.11. PR [#499](https://github.com/yezz123/authx/pull/499) by @dependabot
* ⬆️️️️️ Upgrade Dependencies. PR [#500](https://github.com/yezz123/authx/pull/500) by [@yezz123](https://github.com/yezz123)
* ⬆️️️️️ Bump actions/setup-python from 4 to 5. PR [#503](https://github.com/yezz123/authx/pull/503) by @dependabot
* ⬆️️️️️️ Bump jinja2 from 3.1.2 to 3.1.3. PR [#505](https://github.com/yezz123/authx/pull/505) by @dependabot
* ⬆️️️️️ Bump ruff from 0.1.8 to 0.1.13. PR [#510](https://github.com/yezz123/authx/pull/510) by @dependabot
* ⬆️️️️️ Bump fastapi from 0.98.0 to 0.109.0. PR [#509](https://github.com/yezz123/authx/pull/509) by @dependabot
* ⬆️️️️️ Bump black from 23.12.0 to 23.12.1. PR [#508](https://github.com/yezz123/authx/pull/508) by @dependabot
* ⬆️️️️️ Bump ruff from 0.1.13 to 0.1.14. PR [#515](https://github.com/yezz123/authx/pull/515) by @dependabot
* ⬆️️️️️ Bump mkdocs-material from 9.5.3 to 9.5.4. PR [#517](https://github.com/yezz123/authx/pull/517) by @dependabot
* ⬆️️️️️ Bump mypy from 1.7.1 to 1.8.0. PR [#516](https://github.com/yezz123/authx/pull/516) by @dependabot
* ⬆️️️️️ Bump black from 23.12.1 to 24.1.1. PR [#519](https://github.com/yezz123/authx/pull/519) by @dependabot
* ⬆️️️️️ Bump mkdocs-material from 9.5.4 to 9.5.6. PR [#521](https://github.com/yezz123/authx/pull/521) by @dependabot
* ⬆️️️️️ Bump pytest-asyncio from 0.23.3 to 0.23.4. PR [#520](https://github.com/yezz123/authx/pull/520) by @dependabot
* ⬆️️️️️ Bump codecov/codecov-action from 3 to 4. PR [#524](https://github.com/yezz123/authx/pull/524) by @dependabot
* ⬆️️️️️ Bump the python-packages group with 3 updates. PR [#525](https://github.com/yezz123/authx/pull/525) by @dependabot
* ⬆️️️️️️ Upgrade configuration for Ruff v0.2.0. PR [#526](https://github.com/yezz123/authx/pull/526) by [@yezz123](https://github.com/yezz123)
* ⬆️️️️️ Bump the python-packages group with 3 updates. PR [#527](https://github.com/yezz123/authx/pull/527) by @dependabot
* ⬆️️️️️️ Bump fastapi from 0.98.0 to 0.109.2. PR [#529](https://github.com/yezz123/authx/pull/529) by @dependabot
* ⬆️️️️️️ Bump cryptography from 41.0.7 to 42.0.0. PR [#530](https://github.com/yezz123/authx/pull/530) by @dependabot
* ⬆️️️️️ Bump the python-packages group with 3 updates. PR [#535](https://github.com/yezz123/authx/pull/535) by @dependabot
* ⬆️️️️️ Bump pre-commit/action from 3.0.0 to 3.0.1. PR [#534](https://github.com/yezz123/authx/pull/534) by @dependabot
* ⬆️️️️️ Bump the python-packages group with 6 updates. PR [#541](https://github.com/yezz123/authx/pull/541) by @dependabot
* ⬆️️️️️️ Update version for uv. PR [#546](https://github.com/yezz123/authx/pull/546) by [@yezz123](https://github.com/yezz123)
* ⬆️️️️️ Bump the python-packages group with 5 updates. PR [#548](https://github.com/yezz123/authx/pull/548) by @dependabot
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.11 to 1.8.12. PR [#550](https://github.com/yezz123/authx/pull/550) by @dependabot
* ⬆️️️️️ Bump uv version to 0.1.17. PR [#554](https://github.com/yezz123/authx/pull/554) by [@pinchXOXO](https://github.com/pinchXOXO)
* ⬆️️️️️ Bump pypa/gh-action-pypi-publish from 1.8.12 to 1.8.14. PR [#556](https://github.com/yezz123/authx/pull/556) by @dependabot

## 1.0.1b1

!!! warning
    This is a beta release. Please do not use in production.

### Documentations

* 📝 Add Basic Documentation for authx core. PR [#513](https://github.com/yezz123/authx/pull/513) by [@yezz123](https://github.com/yezz123).
* 📝 Add Documentation for authx core. PR [#562](https://github.com/yezz123/authx/pull/562) by [@yezz123](https://github.com/yezz123).

### Core

* ✨ Migrate Authx to use pydantic v2. PR [#531](https://github.com/yezz123/authx/pull/531) by [@yezz123](https://github.com/yezz123).
* ✨ Handle catch-all signature errors. PR [#538](https://github.com/yezz123/authx/pull/538) by [@yezz123](https://github.com/yezz123).
* ✅ Add test case for garbage collection of old sessions. PR [#539](https://github.com/yezz123/authx/pull/539) by [@yezz123](https://github.com/yezz123).
* 🍻 Add tests for several functions & Bump coverage. PR [#540](https://github.com/yezz123/authx/pull/540) by [@yezz123](https://github.com/yezz123).

### CI/CD

* 💸 Add Support for Polar. PR [#536](https://github.com/yezz123/authx/pull/536) by [@yezz123](https://github.com/yezz123).
* 👷 Add setup for uv and use uv for dependency installation. PR [#537](https://github.com/yezz123/authx/pull/537) by [@yezz123](https://github.com/yezz123).
* 🔨 Update `setup-uv` and specify virtual environment path. PR [#542](https://github.com/yezz123/authx/pull/542) by [@yezz123](https://github.com/yezz123).

### Dependencies

* ⬆️️️️ Bump the python-packages group with 3 updates. PR [#535](https://github.com/yezz123/authx/pull/535) by @dependabot.
* ⬆️️️️ Bump pre-commit/action from 3.0.0 to 3.0.1. PR [#534](https://github.com/yezz123/authx/pull/534) by @dependabot.
* ⬆️️️️ Bump the python-packages group with 6 updates. PR [#541](https://github.com/yezz123/authx/pull/541) by @dependabot.

## 1.0.0b0

!!! warning
    This is a beta release. Please do not use in production.

<!-- package description limit -->

### Major Changes 🚑️

* ➖ Remove Documentation Workflow. PR [#414](https://github.com/yezz123/authx/pull/414) by [@yezz123](https://github.com/yezz123).
* ♻️ chore(revamp): authx Revamp - V1.0.0. PR [#446](https://github.com/yezz123/authx/pull/446) by [@yezz123](https://github.com/yezz123).
* 🔧 Feat: Refactor & Rebuild Functionalities in authx. PR [#454](https://github.com/yezz123/authx/pull/454) by [@yezz123](https://github.com/yezz123).
* 🐛 fix Continuous Integration Badge. [PR #455](https://github.com/yezz123/authx/pull/455) by [@yezz123](https://github.com/yezz123).
* ♻️ use pip-tool to autogenerate dependencies[PR #478](https://github.com/yezz123/authx/pull/478) by [@yezz123](https://github.com/yezz123)
* 🔧 Run tests against `py38`. [PR #480](https://github.com/yezz123/authx/pull/480) by [@yezz123](https://github.com/yezz123)
* 📝 overrides template & Include google analytics. [PR #482](https://github.com/yezz123/authx/pull/482) by [@yezz123](https://github.com/yezz123)
* 📝 Add Extra documentation to authx. [PR #483](https://github.com/yezz123/authx/pull/483) by [@yezz123](https://github.com/yezz123)
* 🔧 Include Python 3.12. [PR #494](https://github.com/yezz123/authx/pull/494) by [@yezz123](https://github.com/yezz123)
* ✨ add support for ruff linter. [PR #497](https://github.com/yezz123/authx/pull/497) by [@yezz123](https://github.com/yezz123)
* ♻️ Drop External Libraries in favour of `authx-extra`. [PR #506](https://github.com/yezz123/authx/pull/506) by [@yezz123](https://github.com/yezz123)

## 0.9.1

### Fixes 🐛

* Remove Documentation Workflow by @yezz123. PR [#414](https://github.com/yezz123/authx/pull/414) by @yezz123.

### Dependencies 📦

* Update sqlalchemy requirement from <2.0.4,>=1.4.37 to >=1.4.37,<2.0.5 by @dependabot. PR [#370](https://github.com/yezz123/authx/pull/370) by @dependabot.
* Bump pre-commit from 3.0.4 to 3.1.0 by @dependabot. PR [#371](https://github.com/yezz123/authx/pull/371) by @dependabot.
* Bump pre-commit from 3.1.0 to 3.1.1 by @dependabot. PR [#372](https://github.com/yezz123/authx/pull/372) by @dependabot.
* Bump cryptography from 39.0.1 to 39.0.2 by @dependabot. PR [#373](https://github.com/yezz123/authx/pull/373) by @dependabot.
* Update sqlalchemy requirement from <2.0.5,>=1.4.37 to >=1.4.37,<2.0.6 by @dependabot. PR [#374](https://github.com/yezz123/authx/pull/374) by @dependabot.
* Bump pymdown-extensions from 9.9.2 to 9.10 by @dependabot. PR [#375](https://github.com/yezz123/authx/pull/375) by @dependabot.
* Bump pytest from 7.2.1 to 7.2.2 by @dependabot. PR [#376](https://github.com/yezz123/authx/pull/376) by @dependabot.
* Update fastapi requirement from <0.93.0,>=0.65.2 to >=0.65.2,<0.94.0 by @dependabot. PR [#380](https://github.com/yezz123/authx/pull/380) by @dependabot.
* Bump pydantic from 1.10.5 to 1.10.6 by @dependabot. PR [#381](https://github.com/yezz123/authx/pull/381) by @dependabot.
* Bump uvicorn from 0.20.0 to 0.21.0 by @dependabot. PR [#382](https://github.com/yezz123/authx/pull/382) by @dependabot.
* Update starlette requirement from <0.25.1,>=0.14.02 to >=0.14.02,<0.26.1 by @dependabot. PR [#383](https://github.com/yezz123/authx/pull/383) by @dependabot.
* Update fastapi requirement from <0.94.0,>=0.65.2 to >=0.65.2,<0.95.0 by @dependabot. PR [#385](https://github.com/yezz123/authx/pull/385) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.6.4 to 1.7.1 by @dependabot. PR [#386](https://github.com/yezz123/authx/pull/386) by @dependabot.
* Update sqlalchemy requirement from <2.0.6,>=1.4.37 to >=1.4.37,<2.0.7 by @dependabot. PR [#387](https://github.com/yezz123/authx/pull/387) by @dependabot.
* Update starlette requirement from <0.26.1,>=0.14.02 to >=0.14.02,<0.26.2 by @dependabot. PR [#388](https://github.com/yezz123/authx/pull/388) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.7.1 to 1.8.0 by @dependabot. PR [#389](https://github.com/yezz123/authx/pull/389) by @dependabot.
* Bump uvicorn from 0.21.0 to 0.21.1 by @dependabot. PR [#390](https://github.com/yezz123/authx/pull/390) by @dependabot.
* Update python-socketio requirement from <5.7.3,>=4.6.0 to >=4.6.0,<5.8.1 by @dependabot. PR [#391](https://github.com/yezz123/authx/pull/391) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.8.0 to 1.8.1 by @dependabot. PR [#392](https://github.com/yezz123/authx/pull/392) by @dependabot.
* Bump pre-commit from 3.1.1 to 3.2.0 by @dependabot. PR [#394](https://github.com/yezz123/authx/pull/394) by @dependabot.
* Bump pytest-asyncio from 0.20.3 to 0.21.0 by @dependabot. PR [#395](https://github.com/yezz123/authx/pull/395) by @dependabot.
* Update fastapi requirement from <0.95.0,>=0.65.2 to >=0.65.2,<0.96.0 by @dependabot. PR [#396](https://github.com/yezz123/authx/pull/396) by @dependabot.
* Update sqlalchemy requirement from <2.0.7,>=1.4.37 to >=1.4.37,<2.0.8 by @dependabot. PR [#397](https://github.com/yezz123/authx/pull/397) by @dependabot.
* Update redis requirement from <4.5.2,>=4.3.3 to >=4.3.3,<4.5.3 by @dependabot. PR [#398](https://github.com/yezz123/authx/pull/398) by @dependabot.
* Bump pydantic from 1.10.6 to 1.10.7 by @dependabot. PR [#399](https://github.com/yezz123/authx/pull/399) by @dependabot.
* Update redis requirement from <4.5.3,>=4.3.3 to >=4.3.3,<4.5.4 by @dependabot. PR [#400](https://github.com/yezz123/authx/pull/400) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.8.1 to 1.8.3 by @dependabot. PR [#401](https://github.com/yezz123/authx/pull/401) by @dependabot.
* Bump cryptography from 39.0.2 to 40.0.0 by @dependabot. PR [#402](https://github.com/yezz123/authx/pull/402) by @dependabot.
* Bump cryptography from 40.0.0 to 40.0.1 by @dependabot. PR [#404](https://github.com/yezz123/authx/pull/404) by @dependabot.
* Bump pre-commit from 3.2.0 to 3.2.1 by @dependabot. PR [#405](https://github.com/yezz123/authx/pull/405) by @dependabot.
* Bump pytz from 2022.7.1 to 2023.2 by @dependabot. PR [#403](https://github.com/yezz123/authx/pull/403) by @dependabot.
* Bump pytz from 2023.2 to 2023.3 by @dependabot. PR [#406](https://github.com/yezz123/authx/pull/406) by @dependabot.
* Update redis requirement from <4.5.4,>=4.3.3 to >=4.3.3,<4.5.5 by @dependabot. PR [#407](https://github.com/yezz123/authx/pull/407) by @dependabot.
* Update sqlalchemy requirement from <2.0.8,>=1.4.37 to >=1.4.37,<2.0.9 by @dependabot. PR [#408](https://github.com/yezz123/authx/pull/408) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.8.3 to 1.8.4 by @dependabot. PR [#410](https://github.com/yezz123/authx/pull/410) by @dependabot.
* Bump websockets from 10.4 to 11.0 by @dependabot. PR [#409](https://github.com/yezz123/authx/pull/409) by @dependabot.
* Bump pre-commit from 3.2.1 to 3.2.2 by @dependabot. PR [#411](https://github.com/yezz123/authx/pull/411) by @dependabot.
* Bump motor from 3.1.1 to 3.1.2 by @dependabot. PR [#412](https://github.com/yezz123/authx/pull/412) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.8.4 to 1.8.5 by @dependabot. PR [#413](https://github.com/yezz123/authx/pull/413) by @dependabot.
* Update sqlalchemy requirement from <2.0.9,>=1.4.37 to >=1.4.37,<2.0.10 by @dependabot. PR [#415](https://github.com/yezz123/authx/pull/415) by @dependabot.
* Bump websockets from 11.0 to 11.0.1 by @dependabot. PR [#416](https://github.com/yezz123/authx/pull/416) by @dependabot.
* Bump pytest from 7.2.2 to 7.3.0 by @dependabot. PR [#417](https://github.com/yezz123/authx/pull/417) by @dependabot.
* Bump pymdown-extensions from 9.10 to 9.11 by @dependabot. PR [#418](https://github.com/yezz123/authx/pull/418) by @dependabot.
* Bump httpx from 0.23.3 to 0.24.0 by @dependabot. PR [#419](https://github.com/yezz123/authx/pull/419) by @dependabot.
* Update email-validator requirement from <1.3.2,>=1.1.0 to >=1.1.0,<2.0.1 by @dependabot. PR [#420](https://github.com/yezz123/authx/pull/420) by @dependabot.
* Bump pytest from 7.3.0 to 7.3.1 by @dependabot. PR [#421](https://github.com/yezz123/authx/pull/421) by @dependabot.
* Bump websockets from 11.0.1 to 11.0.2 by @dependabot. PR [#424](https://github.com/yezz123/authx/pull/424) by @dependabot.
* Bump cryptography from 40.0.1 to 40.0.2 by @dependabot. PR [#422](https://github.com/yezz123/authx/pull/422) by @dependabot.
* Update sqlalchemy requirement from <2.0.10,>=1.4.37 to >=1.4.37,<2.0.11 by @dependabot. PR [#425](https://github.com/yezz123/authx/pull/425) by @dependabot.
* Update sqlalchemy requirement from <2.0.11,>=1.4.37 to >=1.4.37,<2.0.12 by @dependabot. PR [#426](https://github.com/yezz123/authx/pull/426) by @dependabot.
* Bump requests from 2.28.2 to 2.29.0 by @dependabot. PR [#427](https://github.com/yezz123/authx/pull/427) by @dependabot.
* Bump uvicorn from 0.21.1 to 0.22.0 by @dependabot. PR [#428](https://github.com/yezz123/authx/pull/428) by @dependabot.
* Update sqlalchemy requirement from <2.0.12,>=1.4.37 to >=1.4.37,<2.0.13 by @dependabot. PR [#429](https://github.com/yezz123/authx/pull/429) by @dependabot.
* Bump pre-commit from 3.2.2 to 3.3.0 by @dependabot. PR [#430](https://github.com/yezz123/authx/pull/430) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.8.5 to 1.8.6 by @dependabot. PR [#432](https://github.com/yezz123/authx/pull/432) by @dependabot.
* Bump pre-commit from 3.3.0 to 3.3.1 by @dependabot. PR [#431](https://github.com/yezz123/authx/pull/431) by @dependabot.
* Bump requests from 2.29.0 to 2.30.0 by @dependabot. PR [#433](https://github.com/yezz123/authx/pull/433) by @dependabot.
* Update redis requirement from <4.5.5,>=4.3.3 to >=4.3.3,<4.5.6 by @dependabot. PR [#435](https://github.com/yezz123/authx/pull/435) by @dependabot.
* Bump websockets from 11.0.2 to 11.0.3 by @dependabot. PR [#434](https://github.com/yezz123/authx/pull/434) by @dependabot.
* Bump pyjwt from 2.6.0 to 2.7.0 by @dependabot. PR [#436](https://github.com/yezz123/authx/pull/436) by @dependabot.
* Update sqlalchemy requirement from <2.0.13,>=1.4.37 to >=1.4.37,<2.0.14 by @dependabot. PR [#437](https://github.com/yezz123/authx/pull/437) by @dependabot.
* Bump pymdown-extensions from 9.11 to 10.0 by @dependabot. PR [#438](https://github.com/yezz123/authx/pull/438) by @dependabot.
* Bump starlette from 0.25.0 to 0.27.0 in /tests/middleware/example by @dependabot. PR [#439](https://github.com/yezz123/authx/pull/439) by @dependabot.
* Bump pymdown-extensions from 10.0 to 10.0.1 by @dependabot. PR [#440](https://github.com/yezz123/authx/pull/440) by @dependabot.
* Update starlette requirement from <0.26.2,>=0.14.02 to >=0.14.02,<0.27.1 by @dependabot. PR [#441](https://github.com/yezz123/authx/pull/441) by @dependabot.
* Bump pre-commit from 3.3.1 to 3.3.2 by @dependabot. PR [#442](https://github.com/yezz123/authx/pull/442) by @dependabot.
* Update sqlalchemy requirement from <2.0.14,>=1.4.37 to >=1.4.37,<2.0.15 by @dependabot. PR [#444](https://github.com/yezz123/authx/pull/444) by @dependabot.
* Bump httpx from 0.24.0 to 0.24.1 by @dependabot. PR [#443](https://github.com/yezz123/authx/pull/443) by @dependabot.
* Update sqlalchemy requirement from <2.0.15,>=1.4.37 to >=1.4.37,<2.0.16 by @dependabot. PR [#445](https://github.com/yezz123/authx/pull/445) by @dependabot.
* Bump requests from 2.30.0 to 2.31.0 by @dependabot. PR [#450](https://github.com/yezz123/authx/pull/450) by @dependabot.
* Bump pytest-cov from 4.0.0 to 4.1.0 by @dependabot. PR [#452](https://github.com/yezz123/authx/pull/452) by @dependabot.
* Bump cryptography from 40.0.2 to 41.0.0 by @dependabot. PR [#453](https://github.com/yezz123/authx/pull/453) by @dependabot.

## 0.9.0

### Internal

* Support Python 3.11 by @yezz123. PR [#355](https://github.com/yezz123/authx/pull/355) by @yezz123.
* Support `aioredis` from redis package by @yezz123. PR [#369](https://github.com/yezz123/authx/pull/369) by @yezz123.

### Dependencies

* Update email-validator requirement from <1.3.1,>=1.1.0 to >=1.1.0,<1.3.2 by @dependabot. PR [#347](https://github.com/yezz123/authx/pull/347) by @dependabot.
* Bump pymdown-extensions from 9.9.1 to 9.9.2 by @dependabot. PR [#346](https://github.com/yezz123/authx/pull/346) by @dependabot.
* Bump pre-commit from 2.21.0 to 3.0.0 by @dependabot. PR [#348](https://github.com/yezz123/authx/pull/348) by @dependabot.
* Update sqlalchemy requirement from <1.4.47,>=1.4.37 to >=1.4.37,<2.0.1 by @dependabot. PR [#350](https://github.com/yezz123/authx/pull/350) by @dependabot.
* Bump pre-commit from 3.0.0 to 3.0.1 by @dependabot. PR [#349](https://github.com/yezz123/authx/pull/349) by @dependabot.
* Bump pre-commit from 3.0.1 to 3.0.4 by @dependabot. PR [#354](https://github.com/yezz123/authx/pull/354) by @dependabot.
* Update sqlalchemy requirement from <2.0.1,>=1.4.37 to >=1.4.37,<2.0.2 by @dependabot. PR [#353](https://github.com/yezz123/authx/pull/353) by @dependabot.
* Update starlette requirement from <0.23.2,>=0.14.02 to >=0.14.02,<0.24.1 by @dependabot. PR [#356](https://github.com/yezz123/authx/pull/356) by @dependabot.
* Update sqlalchemy requirement from <2.0.2,>=1.4.37 to >=1.4.37,<2.0.3 by @dependabot. PR [#357](https://github.com/yezz123/authx/pull/357) by @dependabot.
* Bump cryptography from 39.0.0 to 39.0.1 by @dependabot. PR [#358](https://github.com/yezz123/authx/pull/358) by @dependabot.
* Update redis requirement from <4.4.3,>=4.3.3 to >=4.3.3,<4.5.1 by @dependabot. PR [#359](https://github.com/yezz123/authx/pull/359) by @dependabot.
* Bump markdown-include from 0.8.0 to 0.8.1 by @dependabot. PR [#360](https://github.com/yezz123/authx/pull/360) by @dependabot.
* Update fastapi requirement from <0.90.0,>=0.65.2 to >=0.65.2,<0.91.0 by @dependabot. PR [#361](https://github.com/yezz123/authx/pull/361) by @dependabot.
* Update redis requirement from <4.5.1,>=4.3.3 to >=4.3.3,<4.5.2 by @dependabot. PR [#362](https://github.com/yezz123/authx/pull/362) by @dependabot.
* Update sqlalchemy requirement from <2.0.3,>=1.4.37 to >=1.4.37,<2.0.4 by @dependabot. PR [#363](https://github.com/yezz123/authx/pull/363) by @dependabot.
* Update fastapi requirement from <0.91.0,>=0.65.2 to >=0.65.2,<0.92.0 by @dependabot. PR [#364](https://github.com/yezz123/authx/pull/364) by @dependabot.
* Update starlette requirement from <0.24.1,>=0.14.02 to >=0.14.02,<0.25.1 by @dependabot. PR [#366](https://github.com/yezz123/authx/pull/366) by @dependabot.
* Update fastapi requirement from <0.92.0,>=0.65.2 to >=0.65.2,<0.93.0 by @dependabot. PR [#367](https://github.com/yezz123/authx/pull/367) by @dependabot.
* Bump pydantic from 1.10.4 to 1.10.5 by @dependabot. PR [#368](https://github.com/yezz123/authx/pull/368) by @dependabot.
* Bump starlette from 0.17.1 to 0.25.0 in /tests/middleware/example by @dependabot. PR [#365](https://github.com/yezz123/authx/pull/365) by @dependabot.

## 0.8.3

### Fixes

* Fixes a few imports in the documentation by @alobbs. PR [#343](https://github.com/yezz123/authx/pull/343) by @alobbs.
* Use Ruff for linting by @yezz123. PR [#344](https://github.com/yezz123/authx/pull/344) by @yezz123.

### Docs

* Add @alobbs as a contributor for doc by @allcontributors. PR [#345](https://github.com/yezz123/authx/pull/345) by @allcontributors.

### Dependencies

* Bump pymdown-extensions from 9.9 to 9.9.1 by @dependabot. PR [#338](https://github.com/yezz123/authx/pull/338) by @dependabot.
* Update redis requirement from <4.4.2,>=4.3.3 to >=4.3.3,<4.4.3 by @dependabot. PR [#337](https://github.com/yezz123/authx/pull/337) by @dependabot.
* Bump requests from 2.28.1 to 2.28.2 by @dependabot. PR [#339](https://github.com/yezz123/authx/pull/339) by @dependabot.
* Bump pytz from 2022.7 to 2022.7.1 by @dependabot. PR [#340](https://github.com/yezz123/authx/pull/340) by @dependabot.
* Bump pytest from 7.2.0 to 7.2.1 by @dependabot. PR [#341](https://github.com/yezz123/authx/pull/341) by @dependabot.

## 0.8.2

### Dependencies

* Bump jinja2 from 3.0.3 to 3.1.2 by @dependabot. PR [#268](https://github.com/yezz123/authx/pull/268) by @dependabot.
* Bump databases from 0.6.0 to 0.6.1 by @dependabot. PR [#270](https://github.com/yezz123/authx/pull/270) by @dependabot.
* Update email-validator requirement from <1.2.1,>=1.1.0 to >=1.1.0,<1.3.1 by @dependabot. PR [#271](https://github.com/yezz123/authx/pull/271) by @dependabot.
* Bump pytz from 2022.1 to 2022.6 by @dependabot. PR [#273](https://github.com/yezz123/authx/pull/273) by @dependabot.
* Update pyinstrument requirement from <4.2.0,>=4.1.1 to >=4.1.1,<4.4.0 by @dependabot. PR [#274](https://github.com/yezz123/authx/pull/274) by @dependabot.
* Bump pymdown-extensions from 9.5 to 9.7 by @dependabot. PR [#275](https://github.com/yezz123/authx/pull/275) by @dependabot.
* Bump pytest-cov from 3.0.0 to 4.0.0 by @dependabot. PR [#276](https://github.com/yezz123/authx/pull/276) by @dependabot.
* Update redis requirement from <4.3.4,>=4.3.3 to >=4.3.3,<4.3.5 by @dependabot. PR [#277](https://github.com/yezz123/authx/pull/277) by @dependabot.
* Bump pytest from 7.1.3 to 7.2.0 by @dependabot. PR [#278](https://github.com/yezz123/authx/pull/278) by @dependabot.
* Update fastapi requirement from <=0.81.0,>=0.65.2 to >=0.65.2,<0.87.0 by @dependabot. PR [#279](https://github.com/yezz123/authx/pull/279) by @dependabot.
* Bump bcrypt from 3.2.2 to 4.0.1 by @dependabot. PR [#281](https://github.com/yezz123/authx/pull/281) by @dependabot.
* Bump pytest-asyncio from 0.19.0 to 0.20.1 by @dependabot. PR [#280](https://github.com/yezz123/authx/pull/280) by @dependabot.
* Bump pydantic from 1.9.1 to 1.10.2 by @dependabot. PR [#282](https://github.com/yezz123/authx/pull/282) by @dependabot.
* Update sqlalchemy requirement from <=1.4.40,>=1.4.37 to >=1.4.37,<1.4.43 by @dependabot. PR [#283](https://github.com/yezz123/authx/pull/283) by @dependabot.
* Bump aiosmtplib from 1.1.6 to 2.0.0 by @dependabot. PR [#285](https://github.com/yezz123/authx/pull/285) by @dependabot.
* Update pyinstrument requirement from <4.4.0,>=4.1.1 to >=4.1.1,<4.5.0 by @dependabot. PR [#286](https://github.com/yezz123/authx/pull/286) by @dependabot.
* Bump pymdown-extensions from 9.7 to 9.8 by @dependabot. PR [#287](https://github.com/yezz123/authx/pull/287) by @dependabot.
* Update python-socketio requirement from <5.7.1,>=4.6.0 to >=4.6.0,<5.7.3 by @dependabot. PR [#288](https://github.com/yezz123/authx/pull/288) by @dependabot.
* Bump databases from 0.6.1 to 0.6.2 by @dependabot. PR [#289](https://github.com/yezz123/authx/pull/289) by @dependabot.
* Update starlette requirement from <0.20.4,>=0.14.02 to >=0.14.02,<0.21.1 by @dependabot. PR [#290](https://github.com/yezz123/authx/pull/290) by @dependabot.
* Update sqlalchemy requirement from <1.4.43,>=1.4.37 to >=1.4.37,<1.4.44 by @dependabot. PR [#291](https://github.com/yezz123/authx/pull/291) by @dependabot.
* Bump cryptography from 37.0.4 to 38.0.3 by @dependabot. PR [#292](https://github.com/yezz123/authx/pull/292) by @dependabot.
* Bump uvloop from 0.16.0 to 0.17.0 by @dependabot. PR [#293](https://github.com/yezz123/authx/pull/293) by @dependabot.
* Bump websockets from 10.3 to 10.4 by @dependabot. PR [#294](https://github.com/yezz123/authx/pull/294) by @dependabot.
* Bump pyjwt from 2.4.0 to 2.6.0 by @dependabot. PR [#296](https://github.com/yezz123/authx/pull/296) by @dependabot.
* Bump motor from 3.0.0 to 3.1.1 by @dependabot. PR [#297](https://github.com/yezz123/authx/pull/297) by @dependabot.
* Bump pytest-asyncio from 0.20.1 to 0.20.2 by @dependabot. PR [#300](https://github.com/yezz123/authx/pull/300) by @dependabot.
* Update sqlalchemy requirement from <1.4.44,>=1.4.37 to >=1.4.37,<1.4.45 by @dependabot. PR [#298](https://github.com/yezz123/authx/pull/298) by @dependabot.
* Update starlette requirement from <0.21.1,>=0.14.02 to >=0.14.02,<0.22.1 by @dependabot. PR [#301](https://github.com/yezz123/authx/pull/301) by @dependabot.
* Bump httpx from 0.23.0 to 0.23.1 by @dependabot. PR [#303](https://github.com/yezz123/authx/pull/303) by @dependabot.
* Bump uvicorn from 0.18.3 to 0.20.0 by @dependabot. PR [#302](https://github.com/yezz123/authx/pull/302) by @dependabot.
* Update redis requirement from <4.3.5,>=4.3.3 to >=4.3.3,<4.3.6 by @dependabot. PR [#304](https://github.com/yezz123/authx/pull/304) by @dependabot.
* Bump pymdown-extensions from 9.8 to 9.9 by @dependabot. PR [#305](https://github.com/yezz123/authx/pull/305) by @dependabot.
* Bump markdown-include from 0.7.0 to 0.8.0 by @dependabot. PR [#306](https://github.com/yezz123/authx/pull/306) by @dependabot.
* Bump cryptography from 38.0.3 to 38.0.4 by @dependabot. PR [#307](https://github.com/yezz123/authx/pull/307) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.5.1 to 1.6.1 by @dependabot. PR [#312](https://github.com/yezz123/authx/pull/312) by @dependabot.
* Bump jsmrcaga/action-netlify-deploy from 1.1.0 to 1.8.1 by @dependabot. PR [#309](https://github.com/yezz123/authx/pull/309) by @dependabot.
* Revert "Bump jsmrcaga/action-netlify-deploy from 1.1.0 to 1.8.1" by @yezz123. PR [#314](https://github.com/yezz123/authx/pull/314) by @yezz123.
* Update redis requirement from <4.3.6,>=4.3.3 to >=4.3.3,<4.4.1 by @dependabot. PR [#311](https://github.com/yezz123/authx/pull/311) by @dependabot.
* Update starlette requirement from <0.22.1,>=0.14.02 to >=0.14.02,<0.23.1 by @dependabot. PR [#315](https://github.com/yezz123/authx/pull/315) by @dependabot.
* Bump pypa/gh-action-pypi-publish from 1.6.1 to 1.6.4 by @dependabot. PR [#318](https://github.com/yezz123/authx/pull/318) by @dependabot.
* Bump pytest-asyncio from 0.20.2 to 0.20.3 by @dependabot. PR [#319](https://github.com/yezz123/authx/pull/319) by @dependabot.
* Update sqlalchemy requirement from <1.4.45,>=1.4.37 to >=1.4.37,<1.4.46 by @dependabot. PR [#320](https://github.com/yezz123/authx/pull/320) by @dependabot.
* Update starlette requirement from <0.23.1,>=0.14.02 to >=0.14.02,<0.23.2 by @dependabot. PR [#321](https://github.com/yezz123/authx/pull/321) by @dependabot.
* Bump databases from 0.6.2 to 0.7.0 by @dependabot. PR [#324](https://github.com/yezz123/authx/pull/324) by @dependabot.
* Bump pytz from 2022.6 to 2022.7 by @dependabot. PR [#323](https://github.com/yezz123/authx/pull/323) by @dependabot.
* Bump pre-commit from 2.20.0 to 2.21.0 by @dependabot. PR [#325](https://github.com/yezz123/authx/pull/325) by @dependabot.
* Bump pydantic from 1.10.2 to 1.10.3 by @dependabot. PR [#326](https://github.com/yezz123/authx/pull/326) by @dependabot.
* Bump cryptography from 38.0.4 to 39.0.0 by @dependabot. PR [#328](https://github.com/yezz123/authx/pull/328) by @dependabot.
* Bump pydantic from 1.10.3 to 1.10.4 by @dependabot. PR [#327](https://github.com/yezz123/authx/pull/327) by @dependabot.
* Update mkdocs-material requirement from <9.0.0,>=8.1.4 to >=8.1.4,<10.0.0 by @dependabot. PR [#330](https://github.com/yezz123/authx/pull/330) by @dependabot.
* Bump httpx from 0.23.1 to 0.23.2 by @dependabot. PR [#329](https://github.com/yezz123/authx/pull/329) by @dependabot.
* Bump aiosmtplib from 2.0.0 to 2.0.1 by @dependabot. PR [#334](https://github.com/yezz123/authx/pull/334) by @dependabot.
* Update redis requirement from <4.4.1,>=4.3.3 to >=4.3.3,<4.4.2 by @dependabot. PR [#335](https://github.com/yezz123/authx/pull/335) by @dependabot.
* Update fastapi requirement from <0.87.0,>=0.65.2 to >=0.65.2,<0.90.0 by @dependabot. PR [#336](https://github.com/yezz123/authx/pull/336) by @dependabot.

## 0.8.1

* Increment postfix to find the possible username to use by @iftenet. PR [#266](https://github.com/yezz123/authx/pull/266) by @iftenet.
* Docs: Add @iftenet as a contributor for bug. PR [#267](https://github.com/yezz123/authx/pull/267) by @allcontributors.

## 0.8.0

* Chore(dev): Support middleware for Prometheus metrics by @yezz123. PR [#262](https://github.com/yezz123/authx/pull/262) by @yezz123.

## 0.7.0

* Migrate to Hatchling by @yezz123. PR [#261](https://github.com/yezz123/authx/pull/261) by @yezz123.

## 0.6.1

* Chore(refactor): Improve Errors by @yezz123. PR [#257](https://github.com/yezz123/authx/pull/257) by @yezz123.
* Update Dependencies by @yezz123. PR [#259](https://github.com/yezz123/authx/pull/259) by @yezz123.
* [WIP] fix client issue by @yezz123. PR [#260](https://github.com/yezz123/authx/pull/260) by @yezz123.

## 0.6.0

* Support Profiling for checking service performance by @yezz123. PR [#240](https://github.com/yezz123/authx/pull/240) by @yezz123.
* Chore(fix): Fix Failed tests for OAuth2 by @yezz123. PR [#241](https://github.com/yezz123/authx/pull/241) by @yezz123.
* Clean codebase from unread Docstrings by @yezz123. PR [#242](https://github.com/yezz123/authx/pull/242) by @yezz123.
* Docs: Upgrade pre-commit and add new markdown's linter by @yezz123. PR [#243](https://github.com/yezz123/authx/pull/243) by @yezz123.
* Upgrade all Github Actions by @yezz123. PR [#249](https://github.com/yezz123/authx/pull/249) by @yezz123.
* Bump jsmrcaga/action-netlify-deploy from 1.1.0 to 1.8.0 by @dependabot. PR [#250](https://github.com/yezz123/authx/pull/250) by @dependabot.
* Add license scan report and status by @fossabot. PR [#253](https://github.com/yezz123/authx/pull/253) by @fossabot.
* Release 0.6.0 - Supporting Profiling by @yezz123. PR [#255](https://github.com/yezz123/authx/pull/255) by @yezz123.

## 0.5.1

* Username Validation Fixed by [@YogeshUpdhyay](https://yogeshupadhyay.netlify.app/). PR [#238](https://github.com/yezz123/authx/pull/238) by [@YogeshUpdhyay](https://yogeshupadhyay.netlify.app/).

## 0.5.0

* Chore(ref): Improve API and refactor users management code by @yezz123. PR [#222](https://github.com/yezz123/authx/pull/222) by @yezz123.
* Fix Issue of Missing requirements by @yezz123. PR [#225](https://github.com/yezz123/authx/pull/225) by @yezz123.
* Update dependencies by @yezz123. PR [#233](https://github.com/yezz123/authx/pull/233) by @yezz123.
* Change domain from `.codes` to `.me` by @yezz123. PR [#235](https://github.com/yezz123/authx/pull/235) by @yezz123.
* Support SocketIO in authx ✨ by @yezz123. PR [#234](https://github.com/yezz123/authx/pull/234) by @yezz123.

## 0.4.0

* Chore(docs): Improve Documentation. PR [#209](https://github.com/yezz123/authx/pull/209) by @yezz123.
* Chore(dev): Refactor code & improve some exceptions ✨. PR [#212](https://github.com/yezz123/authx/pull/212) by @yezz123.
* Ref: Use the built-in function `next` instead of a for-loop. PR [#213](https://github.com/yezz123/authx/pull/213) by @yezz123.
* Chore(docs): Add New Sponsors ✨❤️. PR [#214](https://github.com/yezz123/authx/pull/214) by @yezz123.
* Docs(mkdocs.yml): Change name from `middlewares` to `middleware`. PR [#215](https://github.com/yezz123/authx/pull/215) by @theoohoho.
* Chore(f/l): Integrate `Pyupgrade` to authx Environment. PR [#216](https://github.com/yezz123/authx/pull/216) by @yezz123.
* Chore(feat): Integrate HTTP Caching Model for authx ✨. PR [#217](https://github.com/yezz123/authx/pull/217) by @yezz123.
* Docs: Add theoohoho as a contributor for doc. PR [#218](https://github.com/yezz123/authx/pull/218) by @allcontributors.
* Chore(Example): Provide New Cache Example✨. PR [#219](https://github.com/yezz123/authx/pull/219) by @yezz123.

## 0.3.1

* Chore(dev): Add Sessions Requirements. PR [#207](https://github.com/yezz123/authx/pull/207) by @yezz123.
* Chore(docs): Document the Functionality of Session Storing. PR [#208](https://github.com/yezz123/authx/pull/208) by @yezz123.

## 0.3.0

**Note:** This release does not have any changes, but it was released to fix the versioning issue.

## 0.2.0

* Chore(deps-dev): Bump pymdown-extensions from 9.0 to 9.1. PR [#155](https://github.com/yezz123/authx/pull/155) by @dependabot.
* Chore: Add FastAPI to Classifiers. PR [#163](https://github.com/yezz123/authx/pull/163) by @yezz123.
* Chore: Fix CI & Delete Docker Configuration ✨. PR [#165](https://github.com/yezz123/authx/pull/165) by @yezz123.
* CI: Ignore some Directories 🪨. PR [#168](https://github.com/yezz123/authx/pull/168) by @yezz123.

## 0.1.3

* Chore: Add sameSite attribute to the http-only cookie. PR [#134](https://github.com/yezz123/authx/pull/134) by @smakosh.
* Docs: Add smakosh as a contributor for code, security. PR [#138](https://github.com/yezz123/authx/pull/138) by @allcontributors.
* Chore: Update Requirements ✨. PR [#139](https://github.com/yezz123/authx/pull/139) by @yezz123.
* CI: Add Code Security Analyse ✨. PR [#140](https://github.com/yezz123/authx/pull/140) by @yezz123.
* Chore: Add JWT Algorithm Choices ✨. PR [#143](https://github.com/yezz123/authx/pull/143) by @yezz123.
* Docs: Add financial Supporters ✨. PR [#144](https://github.com/yezz123/authx/pull/144) by @yezz123.
* Bump PyJWT version from 1.7.1 to 2.3.0. PR [#151](https://github.com/yezz123/authx/pull/151) by @MojixCoder.
* Docs: Add MojixCoder as a contributor for code, bug. PR [#152](https://github.com/yezz123/authx/pull/152) by @allcontributors.
* Chore: Remove Todos assign 🖇. PR [#153](https://github.com/yezz123/authx/pull/153) by @yezz123.
* Upgrade `pre-commit` requirements ✨. PR [#154](https://github.com/yezz123/authx/pull/154) by @yezz123.

## 0.1.2

* Bump mkdocs-material from 7.2.6 to 7.3.5 by @dependabot in
  [PR #101](https://github.com/yezz123/authx/pull/101)
* Docs: Prepare Project for Being Public ✨ by @yezz123 in
  [PR #102](https://github.com/yezz123/authx/pull/102)
* Bump mkdocs-material from 7.3.5 to 7.3.6 by @dependabot in
  [PR #103](https://github.com/yezz123/authx/pull/103)
* Bump python from 3.9.2 to 3.10.0 by @dependabot in
  [PR #104](https://github.com/yezz123/authx/pull/104)
* Docs: add yezz123 as a contributor for code, doc, maintenance, infra by
  @allcontributors in [PR #105](https://github.com/yezz123/authx/pull/105)
* Docs: add AbderrahimSoubaiElidrissi as a contributor for review, doc by
  @allcontributors in [PR #106](https://github.com/yezz123/authx/pull/106)
* CI: Delete Docs Build ✨ by @yezz123 in
  [PR #108](https://github.com/yezz123/authx/pull/108)
* Docs: Delete a part of FAQ ✨ by @yezz123 in
  [PR #109](https://github.com/yezz123/authx/pull/109)
* chore: Fix workflows ✨ by @yezz123 in
  [PR #112](https://github.com/yezz123/authx/pull/112)
* chore: Rename Website name & Fix Build Issue 🚀 by @yezz123 in
  [PR #113](https://github.com/yezz123/authx/pull/113)
* Chore: Delete `aiohttp` by @yezz123 in
  [PR #114](https://github.com/yezz123/authx/pull/114)
* WIP: Add Code owner 🖇 by @yezz123 in
  [PR #117](https://github.com/yezz123/authx/pull/117)
* Chore: Fix Key Directory 🔑 by @yezz123 in
  [PR #115](https://github.com/yezz123/authx/pull/115)
* Configure `.pyup` ✨ by @yezz123 in
  [PR #120](https://github.com/yezz123/authx/pull/120)
* pep-0008: Fix Package and Module Names✨ by @yezz123 in
  [PR #126](https://github.com/yezz123/authx/pull/126)
* chore: Change project Name by @yezz123 in
  [PR #128](https://github.com/yezz123/authx/pull/128)
* chore: fix dockerfile commands by @yezz123 in
  [PR #130](https://github.com/yezz123/authx/pull/130)
* Chore: change Name from `authx` to `authx` ✨ by @yezz123 in
  [PR #131](https://github.com/yezz123/authx/pull/131)
* Bump version from 0.1.1 to 0.1.2 ✨ by @yezz123 in
  [PR #132](https://github.com/yezz123/authx/pull/132)

## 0.1.1

* Add a partial router to Database ✨ by @yezz123 in
  [PR #97](https://github.com/yezz123/authx/pull/97)
* Docs: Update documentation by @yezz123 in
  [PR #98](https://github.com/yezz123/authx/pull/98)
* Bump from 0.1.0 to 0.1.1 ✨ by @yezz123 in
  [PR #99](https://github.com/yezz123/authx/pull/99)

## 0.1.0

* docs: Add All Contributor by @yezz123 in
  [PR #89](https://github.com/yezz123/authx/pull/89)
* 📃 Docs: Add Codacy Review ✨ by @yezz123 in
  [PR #90](https://github.com/yezz123/authx/pull/90)
* CI: Fix Workflows ✨. [PR #92](https://github.com/yezz123/authx/pull/92)
* chore: Provide all requirements relate to `Setup.py` ✨ by @yezz123 in
  [PR #93](https://github.com/yezz123/authx/pull/93)
* ⬆️️️️️ Bump from 0.0.9 to 0.1.0 by @yezz123 in
  [PR #94](https://github.com/yezz123/authx/pull/94)

## 0.0.9

* Bump mkdocs from 1.2.2 to 1.2.3 by @dependabot in
  [PR #78](https://github.com/yezz123/authx/pull/78)
* Bump pytest-asyncio from 0.14.0 to 0.16.0 by @dependabot in
  [PR #77](https://github.com/yezz123/authx/pull/77)
* 🐳 DockerFile Checker ✨ by @yezz123 in
  [PR #80](https://github.com/yezz123/authx/pull/80)
* chore: Provide DocString for Functions ✨ by @yezz123 in
  [PR #84](https://github.com/yezz123/authx/pull/84)
* Docs: Create a Release Notes ✨ by @yezz123 in
  [PR #85](https://github.com/yezz123/authx/pull/85)
* Chore: Add Local Testing & Code Coverage ✨ by @yezz123 in
  [PR #86](https://github.com/yezz123/authx/pull/86)
* Docs: Add Coverage Badge ✨ by @yezz123 in
  [PR #87](https://github.com/yezz123/authx/pull/87)
* ⬆️️️️️ Bump Version from 0.0.8 to 0.0.9 by @yezz123 in
  [PR #88](https://github.com/yezz123/authx/pull/88)

## 0.0.8

* Fix Highlighting Issue ✨ by @yezz123 in
  [PR #69](https://github.com/yezz123/authx/pull/69)
* Docs: Add some Typo ✨ by @yezz123 in
  [PR #70](https://github.com/yezz123/authx/pull/70)
* Add Code of Conducts & License ✨ by @yezz123 in
  [PR #71](https://github.com/yezz123/authx/pull/71)
* Switch to MIT License ✨ by @yezz123 in
  [PR #73](https://github.com/yezz123/authx/pull/73)
* Test Documentation Build ✨ by @yezz123 in
  [PR #74](https://github.com/yezz123/authx/pull/74)
* ⬆️️️️️ Bump from 0.0.7 to 0.0.8 ✨ by @yezz123 in
  [PR #75](https://github.com/yezz123/authx/pull/75)

## 0.0.7

* Implement DocStrings ✨. PR [#60](https://github.com/yezz123/authx/pull/60) by @yezz123.
* Create a Global Documentation using Mkdocs. PR [#63](https://github.com/yezz123/authx/pull/63) by @yezz123.
* Fix Requirements. PR [#66](https://github.com/yezz123/authx/pull/66) by @yezz123.
* Fix Documentation. PR [#67](https://github.com/yezz123/authx/pull/67) by @yezz123.
* Version 0.0.7 ✨. PR [#68](https://github.com/yezz123/authx/pull/68) by @yezz123.

## 0.0.6

* Fix Environment Files. PR [#54](https://github.com/yezz123/authx/pull/54) by @yezz123.
* Provide More Classifiers ✨. PR [#57](https://github.com/yezz123/authx/pull/57) by @yezz123.
* Setup Tests DocStrings ✨. PR [#58](https://github.com/yezz123/authx/pull/58) by @yezz123.

## 0.0.5

* ✨ Fix Documentation issue. PR [#45](https://github.com/yezz123/authx/pull/45) by @yezz123.

## 0.0.4

* Setup docstring & Create Documentation. PR [#44](https://github.com/yezz123/authx/pull/44) by @yezz123.

## 0.0.3

* Test: All functions in the Services and Fix some issues related to Raise(). PR [#23](https://github.com/yezz123/authx/pull/23) by @yezz123.
* Release the first Version of authx ✨. PR [#28](https://github.com/yezz123/authx/pull/28) by @yezz123.
* Create a Simple Readme. PR [#42](https://github.com/yezz123/authx/pull/42) by @yezz123.
* Create 0.0.3 version. PR [#43](https://github.com/yezz123/authx/pull/43) by @yezz123.

## 0.0.2

* Create a test for Email ✨. PR [#25](https://github.com/yezz123/authx/pull/25) by @yezz123.

## 0.0.1

* Chore: Create Package Core. PR [#1](https://github.com/yezz123/authx/pull/1) by @yezz123.
* Chore: Provide The Full Functionality of Routers and Services. PR [#2](https://github.com/yezz123/authx/pull/2) by @yezz123.
* Chore: Create the Package Main file. PR [#3](https://github.com/yezz123/authx/pull/3) by @yezz123.
* Chore: Add Testing and Building Configuration. PR [#5](https://github.com/yezz123/authx/pull/5) by @yezz123.
* Chore: Add Last Build Addons to Test Branch. PR [#8](https://github.com/yezz123/authx/pull/8) by @yezz123.
* Chore: Create Dev work for testing the Package. PR [#4](https://github.com/yezz123/authx/pull/4) by @yezz123.
* Chore: Fix Build Files. PR [#10](https://github.com/yezz123/authx/pull/10) by @yezz123.
* Isort authx path and Fix Missing packages for test. PR [#18](https://github.com/yezz123/authx/pull/18) by @yezz123.
* Adding test case to workflow. PR [#19](https://github.com/yezz123/authx/pull/19) by @yezz123.
