# Changelog


## [13.0.1](https://github.com/muhlba91/onyx-client/compare/v13.0.0...v13.0.1) (2027-01-02)


### Miscellaneous Chores

* **deps:** update dependency coverage to v7.18.1 ([6fa1838](https://github.com/muhlba91/onyx-client/commit/6fa1838737c220f02fdb1dfa30602a4ee10ee90c))
* **deps:** update dependency rumdl to v0.4.3 ([93b84db](https://github.com/muhlba91/onyx-client/commit/93b84dbbb9848a8bc7b82fec53c09ec8f115f166))
* **deps:** update dependency rumdl to v0.4.4 ([aec513e](https://github.com/muhlba91/onyx-client/commit/aec513efae7852464b2ab6bed33ec5d011725ae0))
* **deps:** update dependency rumdl to v0.4.5 ([a240b1f](https://github.com/muhlba91/onyx-client/commit/a240b1f5be85ba0fe9be756a84eb010b523ba1c1))
* **deps:** update dependency rumdl to v0.5.0 ([d33c639](https://github.com/muhlba91/onyx-client/commit/d33c639ca6cd4f5e1883294539122c0980750df1))
* **deps:** update jdx/mise-action action to v5.7.0 ([c1c0fbf](https://github.com/muhlba91/onyx-client/commit/c1c0fbf87625a1fd9d61c2192d2e020a6ff3bf51))
* **deps:** update jdx/mise-action action to v5.7.1 ([129d2d3](https://github.com/muhlba91/onyx-client/commit/129d2d30d9bcf21db4f6ac2b876c27d63a4afd2e))
* **deps:** update jdx/mise-action action to v5.8.0 ([81873af](https://github.com/muhlba91/onyx-client/commit/81873afa69db07bb28107803192d5a62c2b9622e))
* **deps:** update jdx/mise-action action to v5.9.0 ([ede09db](https://github.com/muhlba91/onyx-client/commit/ede09db86c5644c01c05b970e9f93044ade8058b))
* **deps:** update jdx/mise-action action to v5.9.1 ([75eae5b](https://github.com/muhlba91/onyx-client/commit/75eae5b368a4e367d8edf7cbe39a9bcd18a6e9a7))

## [13.0.0](https://github.com/muhlba91/onyx-client/compare/v12.0.2...v13.0.0) (2026-12-20)


### ⚠ BREAKING CHANGES

* exchange_code and authorize raise InvalidConfigurationException on invalid local_address; REST calls return None on malformed responses and ignore raise_for_status=True sessions
* invalid configuration parameters and path segments raise errors; model equality requires matching types

### Bug Fixes

* allow underscores in local hostnames ([7264535](https://github.com/muhlba91/onyx-client/commit/7264535fbd781276c4df69ab9ccfff978e717236))
* handle malformed responses and credential stripping ([0d94025](https://github.com/muhlba91/onyx-client/commit/0d94025bdee24b3afd4363b4e57171702ec0f442))
* harden validation and streaming ([6670c2d](https://github.com/muhlba91/onyx-client/commit/6670c2d840b83504513b1cf86cfc6ac63d432665))
* reject non-finite clock values ([0bd94a8](https://github.com/muhlba91/onyx-client/commit/0bd94a82cb0684e5a5a4cc2c93ba00acb7c847f4))


### Miscellaneous Chores

* **ci:** harden workflows and add markdown lint ([1e4e19d](https://github.com/muhlba91/onyx-client/commit/1e4e19d4f19bf2df9ae4b4c8be0482b94a9f7f24))
* **deps:** update dependency multidict to v7.3.0 ([c28b9ff](https://github.com/muhlba91/onyx-client/commit/c28b9ff739aaf95e4f9685150819947c741a2b32))
* **deps:** update dependency ruff to v0.17.8 ([279071c](https://github.com/muhlba91/onyx-client/commit/279071cb227fb4aff512fa4d7d1d26cf8bc9d78d))
* **deps:** update dependency rumdl to v0.4.2 ([b147043](https://github.com/muhlba91/onyx-client/commit/b1470438297b2dfe7116286f3c525f6946f2edd7))
* **deps:** update github/codeql-action action to v4.39.7 ([b84e8da](https://github.com/muhlba91/onyx-client/commit/b84e8dacdebde0e75d493603abf1f9cd7b9ad4cc))
* **deps:** update googleapis/release-please-action digest to 27f1e90 ([22c69d2](https://github.com/muhlba91/onyx-client/commit/22c69d24b14fb229d4b66b89aff5d1f8602f0fd6))
* **deps:** update googleapis/release-please-action digest to 551209b ([499e739](https://github.com/muhlba91/onyx-client/commit/499e7398ecd21b589142347c0213bab179531b30))
* **deps:** update jdx/mise-action action to v5.6.1 ([e469264](https://github.com/muhlba91/onyx-client/commit/e4692644557033f502a5566222691a836a853ec2))
* **deps:** update jdx/mise-action action to v5.6.2 ([64664a3](https://github.com/muhlba91/onyx-client/commit/64664a3bb48522267592d5defabef0ff3d981acb))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.17.8 ([a0a7871](https://github.com/muhlba91/onyx-client/commit/a0a78718c40553dff40858613a28aab759992665))
* **deps:** update step-security/harden-runner action to v2.24.1 ([e6d3c5e](https://github.com/muhlba91/onyx-client/commit/e6d3c5e84b99fb33c1294ff9d9fcbef2af9ff650))
* update project packaging metadata ([495d87e](https://github.com/muhlba91/onyx-client/commit/495d87eab9bede3111955746c44431ec06726005))

## [12.0.2](https://github.com/muhlba91/onyx-client/compare/v12.0.1...v12.0.2) (2026-12-11)


### Bug Fixes

* **deps:** raise aiohttp floor ([c97b243](https://github.com/muhlba91/onyx-client/commit/c97b2435ca69054cecdb3a4335d50acc3b845347))
* fix mutmut config ([b709560](https://github.com/muhlba91/onyx-client/commit/b7095603454274b452580d0cff399bb2146df76d))


### Miscellaneous Chores

* **ci:** add actionlint job ([b956b3c](https://github.com/muhlba91/onyx-client/commit/b956b3c462b308001e42e068256a806d2a3375f7))
* **deps:** remove asyncio dependency ([132557f](https://github.com/muhlba91/onyx-client/commit/132557f95b7091a29a7c231d236fb95cf306aefd))
* **deps:** update actions/dependency-review-action action to v5.0.1 ([5bce7e1](https://github.com/muhlba91/onyx-client/commit/5bce7e1854736c8a8062aad99daab5db2eecf884))
* **deps:** update dependency all-contributors-cli to v7.0.4 ([891b9d0](https://github.com/muhlba91/onyx-client/commit/891b9d082b40ebfc1a47e7fb12bb3afb58480bdf))
* **deps:** update dependency coverage to v7.17.4 ([8654e00](https://github.com/muhlba91/onyx-client/commit/8654e00c9495be6ac636effcf74b06654526a77d))
* **deps:** update dependency coverage to v7.17.5 ([5c57a31](https://github.com/muhlba91/onyx-client/commit/5c57a31cf5678cefe51228097b94fbfd569ddccf))
* **deps:** update dependency coverage to v7.18.0 ([0916f6c](https://github.com/muhlba91/onyx-client/commit/0916f6c91ad9da93d7c4df0bade80112e51ee096))
* **deps:** update dependency mutmut to v3.10.0 ([d51b4b2](https://github.com/muhlba91/onyx-client/commit/d51b4b29a5d9030de179b7a2e1eb10cefcc7e485))
* **deps:** update dependency mutmut to v3.9.0 ([c8e35a1](https://github.com/muhlba91/onyx-client/commit/c8e35a1de99a16f02bb2381c4ffee48e86155af7))
* **deps:** update dependency python to v3.14.11 ([b388d0f](https://github.com/muhlba91/onyx-client/commit/b388d0f83eb61f9aa67c29860eaa14992d0364b2))
* **deps:** update dependency ruff to v0.17.6 ([c80141e](https://github.com/muhlba91/onyx-client/commit/c80141e53c1013e65addf37ff9e7cf66fecd1153))
* **deps:** update dependency ruff to v0.17.7 ([51ce6bb](https://github.com/muhlba91/onyx-client/commit/51ce6bbc8160984613bbb06f61aad0d76d475cac))
* **deps:** update dependency rumdl to v0.3.11 ([39a25b8](https://github.com/muhlba91/onyx-client/commit/39a25b8588698747bfe7f5e0b26976384a817093))
* **deps:** update dependency rumdl to v0.4.0 ([f474b4b](https://github.com/muhlba91/onyx-client/commit/f474b4b8818d1e69f72d4c675bbd9dd171ed15e3))
* **deps:** update dependency rumdl to v0.4.1 ([e416b8a](https://github.com/muhlba91/onyx-client/commit/e416b8afdeadc9e5b9cf6ecec231c9d6d8d887da))
* **deps:** update github/codeql-action action to v4.39.4 ([cdbea3f](https://github.com/muhlba91/onyx-client/commit/cdbea3f1974359215203ca13c6a2400f964681b9))
* **deps:** update github/codeql-action action to v4.39.5 ([e72f728](https://github.com/muhlba91/onyx-client/commit/e72f7285defca55e3e108458e04d182ac884568d))
* **deps:** update github/codeql-action action to v4.39.6 ([ea6677a](https://github.com/muhlba91/onyx-client/commit/ea6677adb195a410de67d374d8d9b53c2127f638))
* **deps:** update googleapis/release-please-action digest to 21a2b05 ([770164e](https://github.com/muhlba91/onyx-client/commit/770164e46cf76cfc0d39e0d85442efb2c1eb6b14))
* **deps:** update googleapis/release-please-action digest to 668c1de ([27730ab](https://github.com/muhlba91/onyx-client/commit/27730ab31474019c9efba21849a78ca0516b9180))
* **deps:** update jdx/mise-action action to v5.2.10 ([bcd98f7](https://github.com/muhlba91/onyx-client/commit/bcd98f7b4c10e6e1efe4e61beb7567e7ebbd95ec))
* **deps:** update jdx/mise-action action to v5.3.0 ([b709e83](https://github.com/muhlba91/onyx-client/commit/b709e833eeb0c214d77fb16e329e51e7db595cb7))
* **deps:** update jdx/mise-action action to v5.4.0 ([98d356f](https://github.com/muhlba91/onyx-client/commit/98d356fbcc1fb0a2c8a61d34da596f12f310cf19))
* **deps:** update jdx/mise-action action to v5.5.0 ([9604968](https://github.com/muhlba91/onyx-client/commit/96049680c29a4162e0cae48f62bdeb59c8eaac3b))
* **deps:** update jdx/mise-action action to v5.6.0 ([683dba1](https://github.com/muhlba91/onyx-client/commit/683dba103ddc12c939441324aa97acf9e4e29b42))
* **deps:** update node.js to v26.14.0 ([3747866](https://github.com/muhlba91/onyx-client/commit/3747866f2b194b36114b4aa0f256cff53700594b))
* **deps:** update ossf/scorecard-action action to v2.6.0 ([88a6a15](https://github.com/muhlba91/onyx-client/commit/88a6a1599b085f6fd44857a14acacdceb32797fc))
* **deps:** update poetry lockfile ([ed7b17f](https://github.com/muhlba91/onyx-client/commit/ed7b17ff98ceed8df42cb54b5907bf9730cbf246))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.17.6 ([1e35efc](https://github.com/muhlba91/onyx-client/commit/1e35efc09a48aece050349d9a7ded7b7e4e38bf2))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.17.7 ([f494f01](https://github.com/muhlba91/onyx-client/commit/f494f0139691dfe09046437de3a249e0c8ff8b09))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.30.1 ([b74d8a8](https://github.com/muhlba91/onyx-client/commit/b74d8a83111e49bf4cce123e06b1be62acddc60b))
* **deps:** update step-security/harden-runner action to v2.23.0 ([10595a2](https://github.com/muhlba91/onyx-client/commit/10595a2768cde85a84b004d88ff34db16cc7d81c))
* **deps:** update step-security/harden-runner action to v2.24.0 ([54e1a80](https://github.com/muhlba91/onyx-client/commit/54e1a8002b9cf8612599d5ad62c88a3b71054bc8))
* remove all-contributors npm setup ([74069ef](https://github.com/muhlba91/onyx-client/commit/74069ef0b52c6f9f3330294f3ba66a40ec58ce88))
* remove node from mise ([14a7cbf](https://github.com/muhlba91/onyx-client/commit/14a7cbf3b51819ed005e200b9454029780407701))
* replace markdownlint with rumdl ([cd5e458](https://github.com/muhlba91/onyx-client/commit/cd5e4589792b10be6450774ac34f8be553e29e74))
* update pre-commit config ([28873fc](https://github.com/muhlba91/onyx-client/commit/28873fc404fb2f9c7ed9a7985e21d53d4fe259d5))

## [12.0.1](https://github.com/muhlba91/onyx-client/compare/v12.0.0...v12.0.1) (2026-11-17)


### Bug Fixes

* fix logging and exception content and minor issues ([0e67e67](https://github.com/muhlba91/onyx-client/commit/0e67e679f3694706cd8ba3cea33a8c3693daaef8))

## [12.0.0](https://github.com/muhlba91/onyx-client/compare/v11.2.1...v12.0.0) (2026-11-16)


### ⚠ BREAKING CHANGES

* dropping support for onyx api < v6

### Features

* upgrade to onyx api v6 ([36900b6](https://github.com/muhlba91/onyx-client/commit/36900b6f3a5c2134ab66fc8289f3824abd552049))


### Miscellaneous Chores

* **deps:** update dependency all-contributors-cli to v7.0.2 ([a3a21c5](https://github.com/muhlba91/onyx-client/commit/a3a21c519d1698036b2becb89cd97a94cbfd7955))
* **deps:** update dependency all-contributors-cli to v7.0.3 ([7e31183](https://github.com/muhlba91/onyx-client/commit/7e31183b01e87cf123ddf31d70b5a43d1349d789))
* **deps:** update dependency coverage to v7.17.3 ([7fbddee](https://github.com/muhlba91/onyx-client/commit/7fbddee189b33ac78a4800e67212ca549f0d2c12))
* **deps:** update dependency pytest-asyncio to v1.5.0 ([0a2ba2b](https://github.com/muhlba91/onyx-client/commit/0a2ba2b7b4f774a686e796f1bbdc62e17848e161))
* **deps:** update dependency ruff to v0.17.5 ([b980b09](https://github.com/muhlba91/onyx-client/commit/b980b09fec5b372256b097994c1ae9c45dbb2161))
* **deps:** update jdx/mise-action action to v5.2.8 ([d2563f5](https://github.com/muhlba91/onyx-client/commit/d2563f598a589021bad4104514c12285c6c9a516))
* **deps:** update jdx/mise-action action to v5.2.9 ([8a2b156](https://github.com/muhlba91/onyx-client/commit/8a2b156501a25f357a8882c53cc263bf07a77f86))
* update author email ([6e5f1ad](https://github.com/muhlba91/onyx-client/commit/6e5f1ad24162b513bb0a7b56d684b15e97585184))

## [11.2.1](https://github.com/muhlba91/onyx-client/compare/v11.2.0...v11.2.1) (2026-11-10)


### Bug Fixes

* **ci:** fix conform configuration ([0505f9d](https://github.com/muhlba91/onyx-client/commit/0505f9d4a8c7a5dbc503b53c7dea3c0a54b6754e))
* match renovate mise rules by dependency name ([21c5eaa](https://github.com/muhlba91/onyx-client/commit/21c5eaa0922db4b841748178a2fa5d504e303d9e))
* **renovate:** hold the pyproject Python constraint below 3.15 too ([659f2ef](https://github.com/muhlba91/onyx-client/commit/659f2ef840d0509452fdeadbbf4f0629ee386dbc))
* restore poetry lock for mise ([6b84899](https://github.com/muhlba91/onyx-client/commit/6b848994d7dc4668f8cb9ede9f5c548210887093))


### Miscellaneous Chores

* **ci:** fix github workflow concurrency ([c4c94fd](https://github.com/muhlba91/onyx-client/commit/c4c94fde99a4a0a7ae863a317c592fd8534ecc26))
* **deps:** update actions/setup-python action to v7.1.0 ([b764305](https://github.com/muhlba91/onyx-client/commit/b764305a5be2b35519fee23e6336252c02063583))
* **deps:** update actions/upload-artifact action to v7.0.2 ([73ab0fd](https://github.com/muhlba91/onyx-client/commit/73ab0fd4d8cf8f19200c5042ac4555ee1a9a2133))
* **deps:** update dependency aiohttp to v3.14.4 ([2ff5ee8](https://github.com/muhlba91/onyx-client/commit/2ff5ee8aa0c723e61843294776d5463f3698078c))
* **deps:** update dependency aiohttp to v3.14.5 ([3cb0d8a](https://github.com/muhlba91/onyx-client/commit/3cb0d8af45da45bde5fd4138a54330f18b0d6a0e))
* **deps:** update dependency all-contributors-cli to v7 ([9de4dfc](https://github.com/muhlba91/onyx-client/commit/9de4dfcffa76cb8862a5e74579b065f5aa5c8828))
* **deps:** update dependency all-contributors-cli to v7.0.1 ([bd56774](https://github.com/muhlba91/onyx-client/commit/bd56774cafc64bae771e23b64e2a9538d8a5bd7a))
* **deps:** update dependency coverage to v7.17.0 ([6ebf84f](https://github.com/muhlba91/onyx-client/commit/6ebf84fa0df07962987f8394c431cb4570172400))
* **deps:** update dependency coverage to v7.17.1 ([e601b88](https://github.com/muhlba91/onyx-client/commit/e601b88f62207b2e5b06ed0024d363dc8b133971))
* **deps:** update dependency coverage to v7.17.2 ([c202067](https://github.com/muhlba91/onyx-client/commit/c202067c66e76368c61a58a0466aef8b58a0f36c))
* **deps:** update dependency mutmut to v3.8.1 ([6bf7b7b](https://github.com/muhlba91/onyx-client/commit/6bf7b7b12a034de3000eabd74b9fea77e0bd7855))
* **deps:** update dependency poetry to v2.5.1 ([33796a0](https://github.com/muhlba91/onyx-client/commit/33796a0b7fcf3c07f2a344989cde0ab56d31735b))
* **deps:** update dependency pre-commit to v4.7.0 ([b1befb4](https://github.com/muhlba91/onyx-client/commit/b1befb440b81ae666839dd8bd95c133ff175c70f))
* **deps:** update dependency pytest to v9.2.0 ([605717d](https://github.com/muhlba91/onyx-client/commit/605717d6cef52ea4b62d9c94e1b4f238d1fc28c6))
* **deps:** update dependency pytest-asyncio to v1.4.1 ([01118c0](https://github.com/muhlba91/onyx-client/commit/01118c06e29e78fb44692c1cb2cb907d5a873877))
* **deps:** update dependency python to v3.14.10 ([f05061f](https://github.com/muhlba91/onyx-client/commit/f05061f2a90f8e4dbaf002e85f9d2939ca3b84fd))
* **deps:** update dependency python to v3.14.9 ([ebd562e](https://github.com/muhlba91/onyx-client/commit/ebd562e45fc51fd8f7b70e55daa0ad078a43d0c1))
* **deps:** update dependency ruff to ^0.17.0 ([f4d7592](https://github.com/muhlba91/onyx-client/commit/f4d7592f26cc5db1b4d5f1e9544be9df73f7bfdf))
* **deps:** update dependency ruff to v0.17.1 ([4b1a03e](https://github.com/muhlba91/onyx-client/commit/4b1a03e84cb1033030c5a0a0ed78488ed06d742a))
* **deps:** update dependency ruff to v0.17.2 ([2c50fa4](https://github.com/muhlba91/onyx-client/commit/2c50fa4486aaf82e3b483337fd09c12aa9c17fc8))
* **deps:** update dependency ruff to v0.17.3 ([f24208b](https://github.com/muhlba91/onyx-client/commit/f24208bf844f226adc23e424bd09c5d682047d58))
* **deps:** update dependency ruff to v0.17.4 ([fdda7c2](https://github.com/muhlba91/onyx-client/commit/fdda7c2d37fa3b7f3acfd9ecc6a5132d50b22c3a))
* **deps:** update github/codeql-action action to v4.38.3 ([8bdafe5](https://github.com/muhlba91/onyx-client/commit/8bdafe56c7de0521dd3475f007f7e67f27d0eb7e))
* **deps:** update github/codeql-action action to v4.39.0 ([7175196](https://github.com/muhlba91/onyx-client/commit/7175196b17f69e1aa1dc8296d433720f17bcdfc7))
* **deps:** update github/codeql-action action to v4.39.1 ([d708a57](https://github.com/muhlba91/onyx-client/commit/d708a573dfb10a0392b977f46c3204b8819af708))
* **deps:** update github/codeql-action action to v4.39.2 ([8b7ca0b](https://github.com/muhlba91/onyx-client/commit/8b7ca0bda356b5a023b43bb8f02be92c5a1a7e82))
* **deps:** update github/codeql-action action to v4.39.3 ([9b2740f](https://github.com/muhlba91/onyx-client/commit/9b2740ff35aab88a3e42cffd9f9e92279256e438))
* **deps:** update jdx/mise-action action to v5.2.4 ([8915c14](https://github.com/muhlba91/onyx-client/commit/8915c143d60e3284105aa55c6496dc4fc38a16d5))
* **deps:** update jdx/mise-action action to v5.2.5 ([9f87407](https://github.com/muhlba91/onyx-client/commit/9f874072aa241c31fbabd4351b0af3134093fb9a))
* **deps:** update jdx/mise-action action to v5.2.6 ([77fedb5](https://github.com/muhlba91/onyx-client/commit/77fedb57ac647e4765c8874d8069d24bd433994c))
* **deps:** update jdx/mise-action action to v5.2.7 ([2ec672c](https://github.com/muhlba91/onyx-client/commit/2ec672cf2fcbd9a76dd2c42d35ef704888336588))
* **deps:** update ossf/scorecard-action action to v2.5.0 ([8b986d3](https://github.com/muhlba91/onyx-client/commit/8b986d3bf4c58cfeb41ca78154db8dae85f09d22))
* **deps:** update pypa/gh-action-pypi-publish digest to 7245906 ([7d35e1e](https://github.com/muhlba91/onyx-client/commit/7d35e1e39aaa6aa972fec9e0d1c57c0d7bd92a1d))
* **deps:** update siderolabs/conform action to v0.1.0-alpha.32 ([d13533e](https://github.com/muhlba91/onyx-client/commit/d13533e06856e929c17aae3962d4c48c09d1a7ac))
* **deps:** update siderolabs/conform action to v0.1.0-alpha.33 ([8e2d2ac](https://github.com/muhlba91/onyx-client/commit/8e2d2ac9819316fb9a37265f0a07d011426b2518))
* **deps:** update step-security/harden-runner action to v2.22.0 ([3e35e92](https://github.com/muhlba91/onyx-client/commit/3e35e925ee40ba7c10c2b35862473a63ff914353))
* **deps:** update step-security/harden-runner action to v2.22.1 ([3205ebf](https://github.com/muhlba91/onyx-client/commit/3205ebff901707ede925e9baf809aa4f44c79ca7))
* **deps:** update step-security/harden-runner action to v2.22.2 ([2e99759](https://github.com/muhlba91/onyx-client/commit/2e99759e208837e209f4fe377acab2a788c62571))
* **deps:** update step-security/harden-runner action to v2.22.3 ([fe82dc0](https://github.com/muhlba91/onyx-client/commit/fe82dc0a04579e8444c76faf4919835a125af851))
* **deps:** update step-security/harden-runner action to v2.22.4 ([c299f93](https://github.com/muhlba91/onyx-client/commit/c299f9371e4a1f82be0bfc915dc38e710e11ada5))
* migrate to mise ([570b70e](https://github.com/muhlba91/onyx-client/commit/570b70e04b13cfd3a7a56fd06722412aef2ac3b3))
* move conform hook to siderolabs ([aa44762](https://github.com/muhlba91/onyx-client/commit/aa44762e88ac3c717db9a56a4681b2165a2c0328))
* remove .python-version (mise.toml pins python) ([dd7d514](https://github.com/muhlba91/onyx-client/commit/dd7d5141b97f4dfe0e861bcb5ff2850d4be30552))

## [11.2.0](https://github.com/muhlba91/onyx-client/compare/v11.1.0...v11.2.0) (2026-10-01)


### Features

* support tag_sun and tag_temperature devices ([c0f874f](https://github.com/muhlba91/onyx-client/commit/c0f874fa6701ce44e78a207bd808575ab3652881))


### Miscellaneous Chores

* **deps:** update dependency coverage to v7.16.0 ([b21d12d](https://github.com/muhlba91/onyx-client/commit/b21d12d757ebd1910666187f29e3151a0c194e37))
* **deps:** update dependency coverage to v7.16.1 ([a2b90a6](https://github.com/muhlba91/onyx-client/commit/a2b90a663b7d7e0253db54a557a7a56a1cfcfdec))
* **deps:** update dependency coverage to v7.16.2 ([e11ad23](https://github.com/muhlba91/onyx-client/commit/e11ad2367a36ede371d24de803e3ffd85deb23e0))
* **deps:** update dependency mutmut to v3.8.0 ([049622f](https://github.com/muhlba91/onyx-client/commit/049622f4a7d5e207f12cb02193a8307e28396ba9))
* **deps:** update dependency ruff to v0.16.10 ([5ad8ce9](https://github.com/muhlba91/onyx-client/commit/5ad8ce96ca6b82509bd3a790ff267bf3fe714460))
* **deps:** update dependency ruff to v0.16.5 ([5c6ba7c](https://github.com/muhlba91/onyx-client/commit/5c6ba7c208b51197284097fc4745213ae28a2d16))
* **deps:** update dependency ruff to v0.16.6 ([58be4f9](https://github.com/muhlba91/onyx-client/commit/58be4f95a39614d28d031a8285d2d403ceb32a53))
* **deps:** update dependency ruff to v0.16.7 ([2e7b697](https://github.com/muhlba91/onyx-client/commit/2e7b69728c36f43bde13e1d18b358d4df380f499))
* **deps:** update dependency ruff to v0.16.8 ([4eff628](https://github.com/muhlba91/onyx-client/commit/4eff628082299dfd2b8bbedb58d0578a1dcb1be1))
* **deps:** update dependency ruff to v0.16.9 ([acbff0a](https://github.com/muhlba91/onyx-client/commit/acbff0ab0c2f2818ef4963844ce4a052b3ceb327))
* **deps:** update github/codeql-action action to v4.37.9 ([0dc99f5](https://github.com/muhlba91/onyx-client/commit/0dc99f5717955dde26b5e3556467ae0c950ae976))
* **deps:** update github/codeql-action action to v4.38.0 ([d2e9a84](https://github.com/muhlba91/onyx-client/commit/d2e9a84211f5469e7c7d53899fbc1111bf6ebaf4))
* **deps:** update github/codeql-action action to v4.38.1 ([be1f700](https://github.com/muhlba91/onyx-client/commit/be1f7003fbea5bf185d497bfc0a58e0bf710a43e))
* **deps:** update github/codeql-action action to v4.38.2 ([2a41062](https://github.com/muhlba91/onyx-client/commit/2a41062d9a61c718ae7b030cdbf77e58c429ab04))
* **deps:** update step-security/harden-runner action to v2.21.1 ([323993f](https://github.com/muhlba91/onyx-client/commit/323993fc84508c261003d51731f28d5e378e211f))

## [11.1.0](https://github.com/muhlba91/onyx-client/compare/v11.0.1...v11.1.0) (2026-08-22)


### Features

* add mutmut testing ([63843cd](https://github.com/muhlba91/onyx-client/commit/63843cd6b1c8aea9482ab65df6420f1f5b27c2ef))


### Bug Fixes

* when updating devices check for attributes before accessing them ([3146295](https://github.com/muhlba91/onyx-client/commit/3146295110307f6cf5d53b0b8382922d9d9a8158))


### Miscellaneous Chores

* **deps:** update dependency ruff to v0.16.4 ([e53f0d1](https://github.com/muhlba91/onyx-client/commit/e53f0d1ef9b6bede44e1226adf60cc599499bc1a))
* **deps:** update github/codeql-action action to v4.37.8 ([8137379](https://github.com/muhlba91/onyx-client/commit/813737964e03d47802d00b9fe835eae4f4bb36be))

## [11.0.1](https://github.com/muhlba91/onyx-client/compare/v11.0.0...v11.0.1) (2026-08-19)


### Bug Fixes

* fix minor issues after refactoring ([fb4b405](https://github.com/muhlba91/onyx-client/commit/fb4b405a6ce7423d93aeecd13bbf30c0aca2edaf))

## [11.0.0](https://github.com/muhlba91/onyx-client/compare/v10.1.3...v11.0.0) (2026-08-15)


### ⚠ BREAKING CHANGES

* update to only use python 3.14 in adherence with home-assistant min version

### Features

* update to python 3.14 ([4a875b2](https://github.com/muhlba91/onyx-client/commit/4a875b29e1db71297a06ec016848079eda5da792))


### Bug Fixes

* add test cases ([690d4ee](https://github.com/muhlba91/onyx-client/commit/690d4ee829eb0c443268073985642ff6fb207b44))
* **ci:** ignore coveralls errors in pipeline ([d3a1cef](https://github.com/muhlba91/onyx-client/commit/d3a1cefc53632ae51a51b6d004b9aa9ed9b2afa5))
* fix minor style errors ([ed8dfb3](https://github.com/muhlba91/onyx-client/commit/ed8dfb396496171283705f07fbd92465483d4d87))
* fix ruff and pytest errors ([dfd8c9c](https://github.com/muhlba91/onyx-client/commit/dfd8c9c39fb6642b33d952d57cda17b12654cebc))
* increase code coverage ([cd2bb7c](https://github.com/muhlba91/onyx-client/commit/cd2bb7c43d29840c3c00db8339d5764169866da2))


### Miscellaneous Chores

* **deps:** update actions/checkout action to v6.0.2 ([11671e2](https://github.com/muhlba91/onyx-client/commit/11671e222708bf5c0e5be8744045bdc4464bf608))
* **deps:** update actions/checkout action to v6.0.3 ([2fe9162](https://github.com/muhlba91/onyx-client/commit/2fe91625fb295fe0af99259ca6b3f6e721c2b5cc))
* **deps:** update actions/checkout action to v7 ([65cb565](https://github.com/muhlba91/onyx-client/commit/65cb565e9151147bd6ca84e1e3fa62e2ab743fc5))
* **deps:** update actions/checkout action to v7.0.1 ([e997f19](https://github.com/muhlba91/onyx-client/commit/e997f1955ea78d2146e4d04fa59bb8112517dd10))
* **deps:** update actions/checkout digest to 3d3c42e ([efc2008](https://github.com/muhlba91/onyx-client/commit/efc2008ccb34c2acf53805a0edb46e730c62ccca))
* **deps:** update actions/checkout digest to de0fac2 ([001a814](https://github.com/muhlba91/onyx-client/commit/001a8147f8cb619c536fe9ccea24177260332ccc))
* **deps:** update actions/checkout digest to df4cb1c ([1783c16](https://github.com/muhlba91/onyx-client/commit/1783c165eb98e938286ae485ad452ccee2bf759a))
* **deps:** update actions/dependency-review-action action to v4.8.3 ([89c09ba](https://github.com/muhlba91/onyx-client/commit/89c09ba09b8da43d0986ec0d5fdeaa8a407afd59))
* **deps:** update actions/dependency-review-action action to v4.9.0 ([6f1e26d](https://github.com/muhlba91/onyx-client/commit/6f1e26db5c48a8488b53d6cf7c0eb7920ea0cf56))
* **deps:** update actions/dependency-review-action action to v5 ([2d3b356](https://github.com/muhlba91/onyx-client/commit/2d3b35675e2dce1cbd0dfd73c617bd642827ceec))
* **deps:** update actions/setup-python action to v6.2.0 ([37a5275](https://github.com/muhlba91/onyx-client/commit/37a5275262759115edc4ec18ba8606e7ccf19225))
* **deps:** update actions/setup-python action to v6.3.0 ([15ecec3](https://github.com/muhlba91/onyx-client/commit/15ecec3dc00446cd5383b58ed8340febb42edee3))
* **deps:** update actions/setup-python action to v7 ([4ecc19d](https://github.com/muhlba91/onyx-client/commit/4ecc19df64b272adc571584071632f0531c2402a))
* **deps:** update actions/upload-artifact action to v7 ([1cb46e1](https://github.com/muhlba91/onyx-client/commit/1cb46e12a9e1bfedfd46f806aecddf01a32d0043))
* **deps:** update actions/upload-artifact action to v7.0.1 ([e0c2c2f](https://github.com/muhlba91/onyx-client/commit/e0c2c2ff598b590ba6242728570c320b3689646f))
* **deps:** update coverallsapp/github-action action to v2.3.8 ([6d915c4](https://github.com/muhlba91/onyx-client/commit/6d915c4d61dc53a17623093619e7394715ce3618))
* **deps:** update dependency aiohttp to v3.13.4 ([08336e6](https://github.com/muhlba91/onyx-client/commit/08336e6e80b6c114b0440fb78cc53b645cfd4f00))
* **deps:** update dependency aiohttp to v3.13.5 ([6ffb9ac](https://github.com/muhlba91/onyx-client/commit/6ffb9ace01b21f08cc2894055f34d0d366c8858a))
* **deps:** update dependency aiohttp to v3.14.0 ([9f941ef](https://github.com/muhlba91/onyx-client/commit/9f941efb71a108cfd100d84adc1f1b7b9d1546dd))
* **deps:** update dependency aiohttp to v3.14.1 ([51977cb](https://github.com/muhlba91/onyx-client/commit/51977cbabd86c1779e8f597a776759bcb6f8c6a3))
* **deps:** update dependency aiohttp to v3.14.2 ([c120f27](https://github.com/muhlba91/onyx-client/commit/c120f277b3e982ad5ece213802ab32224aa96b24))
* **deps:** update dependency aiohttp to v3.14.3 ([43202ac](https://github.com/muhlba91/onyx-client/commit/43202acc99c432b187864540f68b2cb6a6d26bd6))
* **deps:** update dependency aioresponses to v0.7.9 ([ced1a22](https://github.com/muhlba91/onyx-client/commit/ced1a222b0ac9d23b97a1fd907372a692b177e45))
* **deps:** update dependency coverage to v7.13.2 ([8ce41e9](https://github.com/muhlba91/onyx-client/commit/8ce41e91eef6a0e2108aff6d216bd9cacdc22a70))
* **deps:** update dependency coverage to v7.13.3 ([ea2129f](https://github.com/muhlba91/onyx-client/commit/ea2129fe9a200ac4cadf61363016c8636946fca3))
* **deps:** update dependency coverage to v7.13.4 ([9b7695e](https://github.com/muhlba91/onyx-client/commit/9b7695ef708ff54c7535b7af8bf91db09ecd2403))
* **deps:** update dependency coverage to v7.13.5 ([f888a9f](https://github.com/muhlba91/onyx-client/commit/f888a9f990e8b4bf1194f04958b1aacf1d6f6d37))
* **deps:** update dependency coverage to v7.14.0 ([1f97079](https://github.com/muhlba91/onyx-client/commit/1f970790524cccad24b070057c31b6b88c6e83ec))
* **deps:** update dependency coverage to v7.14.1 ([2f3ec7a](https://github.com/muhlba91/onyx-client/commit/2f3ec7ad8d9290ebe5ed1499ba1477321945beae))
* **deps:** update dependency coverage to v7.14.2 ([3c2201d](https://github.com/muhlba91/onyx-client/commit/3c2201d331f23688bb6940befbef880c5d164ea7))
* **deps:** update dependency coverage to v7.14.3 ([c582eaa](https://github.com/muhlba91/onyx-client/commit/c582eaa952d61c6c0c6706e6822b90c22176b5f0))
* **deps:** update dependency coverage to v7.15.0 ([d545f83](https://github.com/muhlba91/onyx-client/commit/d545f83c6ad1bc0dd3958f9b6b8050b2bb64fae3))
* **deps:** update dependency coverage to v7.15.1 ([5952af0](https://github.com/muhlba91/onyx-client/commit/5952af0291ce29ccf0a903fa4677ecf50018fd5b))
* **deps:** update dependency coverage to v7.15.2 ([d46b9ec](https://github.com/muhlba91/onyx-client/commit/d46b9ec2e240e3ff8d3c5bd7d1afd0ffd4896f44))
* **deps:** update dependency coverage to v7.15.3 ([0bafd22](https://github.com/muhlba91/onyx-client/commit/0bafd22f57adae4a9e31ff4b0bb85eaba4ded9d9))
* **deps:** update dependency coverage to v7.15.4 ([202a41c](https://github.com/muhlba91/onyx-client/commit/202a41ced64b5769734d9e798fdb521603d4b8b8))
* **deps:** update dependency pre-commit to v4.6.0 ([653d42d](https://github.com/muhlba91/onyx-client/commit/653d42d343337905c2d144d039f349c42c1ca8a8))
* **deps:** update dependency pre-commit to v4.6.1 ([b0d406a](https://github.com/muhlba91/onyx-client/commit/b0d406ad0dcccfe87fa62a36b653fa7b370120ed))
* **deps:** update dependency pre-commit to v4.6.2 ([081c205](https://github.com/muhlba91/onyx-client/commit/081c205151b227ef41d3a08118b686b84ff8ee67))
* **deps:** update dependency pytest to v9.0.3 ([b0fc35c](https://github.com/muhlba91/onyx-client/commit/b0fc35cf0b545a2066b589405855c04d86f5c03b))
* **deps:** update dependency pytest to v9.1.0 ([eae4f23](https://github.com/muhlba91/onyx-client/commit/eae4f23700f4b9c1dff40b794930c395573e42c4))
* **deps:** update dependency pytest to v9.1.1 ([b1b45ff](https://github.com/muhlba91/onyx-client/commit/b1b45ffe333eac5fee35ad49311ac8b91b774ee6))
* **deps:** update dependency pytest-asyncio to v1.4.0 ([1d2ba86](https://github.com/muhlba91/onyx-client/commit/1d2ba8681bc6894f66c3e28682c7bbc8d8dca0ad))
* **deps:** update dependency pytest-cov to v7.1.0 ([4f83228](https://github.com/muhlba91/onyx-client/commit/4f832280deddc8e6998777141d816edbf9a16ec8))
* **deps:** update dependency ruff to ^0.15.0 ([334dc8e](https://github.com/muhlba91/onyx-client/commit/334dc8e2e2fac470ca2f2342d36f980574091ec9))
* **deps:** update dependency ruff to ^0.16.0 ([26ee6df](https://github.com/muhlba91/onyx-client/commit/26ee6dffb56629ec1609fb22bb103dd6a0f1fe44))
* **deps:** update dependency ruff to v0.14.14 ([f179b82](https://github.com/muhlba91/onyx-client/commit/f179b82633264d37589c4cf3c5a26e267e044c47))
* **deps:** update dependency ruff to v0.15.1 ([7587f81](https://github.com/muhlba91/onyx-client/commit/7587f810fc7f05e602d6b07e5468c7e0cc587f08))
* **deps:** update dependency ruff to v0.15.10 ([51ec31e](https://github.com/muhlba91/onyx-client/commit/51ec31ed5009577a57c4b3b0f72298f05fdc5bff))
* **deps:** update dependency ruff to v0.15.11 ([189a98f](https://github.com/muhlba91/onyx-client/commit/189a98f10bc52cafb7239e58bb10548d7e9ebb9a))
* **deps:** update dependency ruff to v0.15.12 ([065f19b](https://github.com/muhlba91/onyx-client/commit/065f19b41c1a972c985d1ef9d077c56974361eb3))
* **deps:** update dependency ruff to v0.15.13 ([a646d54](https://github.com/muhlba91/onyx-client/commit/a646d542106823dc677ecfecb99bbb54599de32b))
* **deps:** update dependency ruff to v0.15.14 ([edbc9ca](https://github.com/muhlba91/onyx-client/commit/edbc9ca1495e1d084864fcb3cbf6f22b7a4591b9))
* **deps:** update dependency ruff to v0.15.15 ([e9466ba](https://github.com/muhlba91/onyx-client/commit/e9466baa3b81b24e14591fd8fc78c75fe6052477))
* **deps:** update dependency ruff to v0.15.16 ([c69fe12](https://github.com/muhlba91/onyx-client/commit/c69fe124488dbeab3edbe088ebf0238304dbf09b))
* **deps:** update dependency ruff to v0.15.17 ([29182b4](https://github.com/muhlba91/onyx-client/commit/29182b488743b856e7910b5ce2fbf4bb50ec910e))
* **deps:** update dependency ruff to v0.15.18 ([1ba7da2](https://github.com/muhlba91/onyx-client/commit/1ba7da2c2488104ff3612f0ab61cbcef2fb3b968))
* **deps:** update dependency ruff to v0.15.2 ([2684065](https://github.com/muhlba91/onyx-client/commit/2684065ced3f4c736dc8d8d3dbd3ff0d1293de2c))
* **deps:** update dependency ruff to v0.15.20 ([3fca822](https://github.com/muhlba91/onyx-client/commit/3fca822d6ad453ca6852d2cbd4ac4f6b3c2704a1))
* **deps:** update dependency ruff to v0.15.21 ([96bb8da](https://github.com/muhlba91/onyx-client/commit/96bb8da403a3f6579e49dfc918b17cec0f328d0f))
* **deps:** update dependency ruff to v0.15.22 ([1352ac0](https://github.com/muhlba91/onyx-client/commit/1352ac0ab99dba087288b84e12fcfe32404af0ca))
* **deps:** update dependency ruff to v0.15.3 ([602b16b](https://github.com/muhlba91/onyx-client/commit/602b16b7244ba37f9b50303162379ed45a6348d9))
* **deps:** update dependency ruff to v0.15.4 ([a89370b](https://github.com/muhlba91/onyx-client/commit/a89370b9abc2fa00326d429aae3c87cb5892a94e))
* **deps:** update dependency ruff to v0.15.5 ([2079ec7](https://github.com/muhlba91/onyx-client/commit/2079ec7627caef18d795c715603ca7565e3faeae))
* **deps:** update dependency ruff to v0.15.6 ([dc46117](https://github.com/muhlba91/onyx-client/commit/dc46117ad7ec55c56a94ae5189ce4fed1dbe9701))
* **deps:** update dependency ruff to v0.15.7 ([81a08b9](https://github.com/muhlba91/onyx-client/commit/81a08b9dadf22758b9ae31a073898ec18c4b040b))
* **deps:** update dependency ruff to v0.15.8 ([7a7fe53](https://github.com/muhlba91/onyx-client/commit/7a7fe53a81d43a191a6313b47910d56058a2634c))
* **deps:** update dependency ruff to v0.15.9 ([b37b120](https://github.com/muhlba91/onyx-client/commit/b37b120948d4782178a0c504af880c6194d91cda))
* **deps:** update dependency ruff to v0.16.1 ([4538e69](https://github.com/muhlba91/onyx-client/commit/4538e69de725bbc11804c8ba556f376ef6436a03))
* **deps:** update dependency ruff to v0.16.2 ([2bf7558](https://github.com/muhlba91/onyx-client/commit/2bf7558dd7275da8275493787e369f95bd94162b))
* **deps:** update dependency ruff to v0.16.3 ([27a2859](https://github.com/muhlba91/onyx-client/commit/27a2859fb8f30cbe7f92de6228b72167693fdfab))
* **deps:** update github/codeql-action action to v4.31.11 ([948b7f9](https://github.com/muhlba91/onyx-client/commit/948b7f97bb8981973325f5efb2063a73b894f9f7))
* **deps:** update github/codeql-action action to v4.32.0 ([2465637](https://github.com/muhlba91/onyx-client/commit/246563723da3f2ef30f36fd0c5873446c5739fe1))
* **deps:** update github/codeql-action action to v4.32.1 ([867b35a](https://github.com/muhlba91/onyx-client/commit/867b35ab768149e319d3761e4a2b6e675861047f))
* **deps:** update github/codeql-action action to v4.32.2 ([b059cc6](https://github.com/muhlba91/onyx-client/commit/b059cc6ed93e40c91ef39c631f26805cc4d64886))
* **deps:** update github/codeql-action action to v4.32.3 ([34d159c](https://github.com/muhlba91/onyx-client/commit/34d159c89669bf4d35590e6335dc32e80202b9a4))
* **deps:** update github/codeql-action action to v4.32.4 ([d10f160](https://github.com/muhlba91/onyx-client/commit/d10f160f7709a50e701371b2b25450020e3fbc19))
* **deps:** update github/codeql-action action to v4.32.5 ([152d30c](https://github.com/muhlba91/onyx-client/commit/152d30ccbbda97ffcca10a419e1df6dbe15edcc7))
* **deps:** update github/codeql-action action to v4.32.6 ([5267614](https://github.com/muhlba91/onyx-client/commit/5267614b3fbee4d01b9526aa32a733f187400764))
* **deps:** update github/codeql-action action to v4.33.0 ([63cd475](https://github.com/muhlba91/onyx-client/commit/63cd475fb0859267c757d300cb8259d785630c7b))
* **deps:** update github/codeql-action action to v4.35.1 ([232309c](https://github.com/muhlba91/onyx-client/commit/232309ccb6df83ffde252f4c51cb3157526142e2))
* **deps:** update github/codeql-action action to v4.35.2 ([c477061](https://github.com/muhlba91/onyx-client/commit/c477061ff57aa5db797389e7f0052b79d9add6db))
* **deps:** update github/codeql-action action to v4.35.3 ([731e2b9](https://github.com/muhlba91/onyx-client/commit/731e2b9f086639fd4e3333777a890fc5a1404e53))
* **deps:** update github/codeql-action action to v4.35.4 ([3e98282](https://github.com/muhlba91/onyx-client/commit/3e9828206bf9d8f4e3bfeef4be039058654ec173))
* **deps:** update github/codeql-action action to v4.35.5 ([9ba5d4a](https://github.com/muhlba91/onyx-client/commit/9ba5d4a91701d56f76e2417f4d0f5b2de9ca696a))
* **deps:** update github/codeql-action action to v4.36.0 ([6eb2591](https://github.com/muhlba91/onyx-client/commit/6eb2591e5ba597f238665d93a70d7e38f35f8bcc))
* **deps:** update github/codeql-action action to v4.36.1 ([e207535](https://github.com/muhlba91/onyx-client/commit/e207535638288212cf5ea0c61733f4571c7338cc))
* **deps:** update github/codeql-action action to v4.36.2 ([a4f2626](https://github.com/muhlba91/onyx-client/commit/a4f2626ccc1aef50d8f8bc40ed5765899dd00dec))
* **deps:** update github/codeql-action action to v4.36.3 ([a44bcd9](https://github.com/muhlba91/onyx-client/commit/a44bcd94a303fe48527f5890a522fa3e8a31f936))
* **deps:** update github/codeql-action action to v4.37.0 ([a3afb33](https://github.com/muhlba91/onyx-client/commit/a3afb33bcc1f2961e45fb808be92398421f36df9))
* **deps:** update github/codeql-action action to v4.37.1 ([430ff58](https://github.com/muhlba91/onyx-client/commit/430ff58f84532c611ec2494c3a3c4d5211bd627c))
* **deps:** update github/codeql-action action to v4.37.2 ([5d99416](https://github.com/muhlba91/onyx-client/commit/5d99416ba275cbce86b0b2d34e0cf827b79bd9d2))
* **deps:** update github/codeql-action action to v4.37.3 ([338ddd1](https://github.com/muhlba91/onyx-client/commit/338ddd198d237dec1eb68a9b624f20f7255563e0))
* **deps:** update github/codeql-action action to v4.37.4 ([803eaf4](https://github.com/muhlba91/onyx-client/commit/803eaf44e4d51e4a92a2334d7d72afe41e9160bd))
* **deps:** update github/codeql-action action to v4.37.5 ([5ef52fd](https://github.com/muhlba91/onyx-client/commit/5ef52fd2316f8ec1b1313a2ac79b0d4da5438cef))
* **deps:** update github/codeql-action action to v4.37.6 ([2046baa](https://github.com/muhlba91/onyx-client/commit/2046baa07c7f203e72a3df297d67ab8a4f17acee))
* **deps:** update github/codeql-action action to v4.37.7 ([64d4e57](https://github.com/muhlba91/onyx-client/commit/64d4e57609d5d564f756b1af98103fa4bb35dc21))
* **deps:** update googleapis/release-please-action action to v4.4.1 ([29b84d3](https://github.com/muhlba91/onyx-client/commit/29b84d3634e90ea0c68359454b650e5810a6a811))
* **deps:** update googleapis/release-please-action action to v5 ([6d6c39d](https://github.com/muhlba91/onyx-client/commit/6d6c39dbefd298248b1725809bf340870c54b33f))
* **deps:** update ossf/scorecard-action action to v2.4.4 ([0e67c97](https://github.com/muhlba91/onyx-client/commit/0e67c97ffbe81f5f34a7c617f5f30a4b4be02123))
* **deps:** update pypa/gh-action-pypi-publish digest to ba38be9 ([31aadff](https://github.com/muhlba91/onyx-client/commit/31aadff8d35f94fe72062c22ac6a7beb4d5fa8fc))
* **deps:** update pypa/gh-action-pypi-publish digest to cef2210 ([c61385b](https://github.com/muhlba91/onyx-client/commit/c61385b36fc2d60305260a296ce1539faec81eb3))
* **deps:** update pypa/gh-action-pypi-publish digest to dc37677 ([b5c3017](https://github.com/muhlba91/onyx-client/commit/b5c30176398b5a07aed1930a9f76392b5f1c084f))
* **deps:** update pypa/gh-action-pypi-publish digest to ed0c539 ([d9805e4](https://github.com/muhlba91/onyx-client/commit/d9805e49b126299cc388862e041acdb5cd058896))
* **deps:** update siderolabs/conform action to v0.1.0-alpha.31 ([58f00a3](https://github.com/muhlba91/onyx-client/commit/58f00a304bde74e611ee205c76888b7cb2527c6f))
* **deps:** update step-security/harden-runner action to v2.14.1 ([de6c45a](https://github.com/muhlba91/onyx-client/commit/de6c45ab959e9c9d50d377f25600caab01d7819d))
* **deps:** update step-security/harden-runner action to v2.14.2 ([8d2ade0](https://github.com/muhlba91/onyx-client/commit/8d2ade0ec7994f406b1a039a5cd6c83f5a59a8e1))
* **deps:** update step-security/harden-runner action to v2.15.0 ([c9f6e4a](https://github.com/muhlba91/onyx-client/commit/c9f6e4a4c68010abaf02bd3d323f4b47e9b82404))
* **deps:** update step-security/harden-runner action to v2.15.1 ([da1d9c7](https://github.com/muhlba91/onyx-client/commit/da1d9c764115aa447f381404a5f4cc3ef73f8de1))
* **deps:** update step-security/harden-runner action to v2.16.0 ([fdaee52](https://github.com/muhlba91/onyx-client/commit/fdaee523e14589e452110a500e47279391e13ade))
* **deps:** update step-security/harden-runner action to v2.16.1 ([12ff99d](https://github.com/muhlba91/onyx-client/commit/12ff99df4c21a150990ce7a8b83b10b6f42b2c4e))
* **deps:** update step-security/harden-runner action to v2.17.0 ([9f4aa49](https://github.com/muhlba91/onyx-client/commit/9f4aa49c05204c2e86c467f71dbe5d59fb9f0849))
* **deps:** update step-security/harden-runner action to v2.18.0 ([f98d2ec](https://github.com/muhlba91/onyx-client/commit/f98d2ec70100db53c9cf439a714af9ef487209c0))
* **deps:** update step-security/harden-runner action to v2.19.0 ([4bb3be2](https://github.com/muhlba91/onyx-client/commit/4bb3be2a9a90f952c9bb49311b6ec84c3a4c50e6))
* **deps:** update step-security/harden-runner action to v2.19.1 ([2059813](https://github.com/muhlba91/onyx-client/commit/20598137f6168b1ba35380b0682bbfb27becea1e))
* **deps:** update step-security/harden-runner action to v2.19.2 ([f5b1281](https://github.com/muhlba91/onyx-client/commit/f5b1281de2b74ee592d12d86a0a5b7ec297d930b))
* **deps:** update step-security/harden-runner action to v2.19.3 ([684ab88](https://github.com/muhlba91/onyx-client/commit/684ab886f278d3fd459e4dd9247b65669f8afaad))
* **deps:** update step-security/harden-runner action to v2.19.4 ([349a095](https://github.com/muhlba91/onyx-client/commit/349a095510723236587ce392b089b2ed77266a24))
* **deps:** update step-security/harden-runner action to v2.20.0 ([c32dcba](https://github.com/muhlba91/onyx-client/commit/c32dcba65f87c84ce6e4f91c868fd6897f931f56))
* **deps:** update step-security/harden-runner action to v2.20.1 ([d0af3bb](https://github.com/muhlba91/onyx-client/commit/d0af3bb739ce82fcca164f2c5c20f2e71a0da0e1))
* **deps:** update step-security/harden-runner action to v2.21.0 ([6b298dd](https://github.com/muhlba91/onyx-client/commit/6b298dd37819bc16a5f3e2d675a22b4d0c191558))
* update poetry to 2.4.1 ([a6a5e14](https://github.com/muhlba91/onyx-client/commit/a6a5e147b4819a336ca10e5c6dfb13c0313c52e1))

## [10.1.3](https://github.com/muhlba91/onyx-client/compare/v10.1.2...v10.1.3) (2026-01-16)


### Bug Fixes

* do not update values if they are None ([4dbfb71](https://github.com/muhlba91/onyx-client/commit/4dbfb718c0854ef25e09c6961e2f3d04997b6cca))


### Miscellaneous Chores

* **ci:** separate tests from checks ([4e6da9c](https://github.com/muhlba91/onyx-client/commit/4e6da9cfa9d9619cc5794f7ad29c004b7bea06df))
* **ci:** separate tests from checks ([9f3981a](https://github.com/muhlba91/onyx-client/commit/9f3981accbe62806fe175690103f558d420ad564))
* **deps:** update github/codeql-action action to v4.31.10 ([70f8e76](https://github.com/muhlba91/onyx-client/commit/70f8e76cca2ace5bace4ddbb9d8e9a806bfe46d8))

## [10.1.2](https://github.com/muhlba91/onyx-client/compare/v10.1.1...v10.1.2) (2026-01-11)


### Miscellaneous Chores

* **deps:** update actions/checkout action to v5.0.1 ([2e44511](https://github.com/muhlba91/onyx-client/commit/2e445117fa5ec4927d60bc31df3f4b6fe78c374c))
* **deps:** update actions/checkout action to v6 ([8188fd5](https://github.com/muhlba91/onyx-client/commit/8188fd536052bf8828ff5a85b990806e27a36e69))
* **deps:** update actions/checkout action to v6.0.1 ([ae27a96](https://github.com/muhlba91/onyx-client/commit/ae27a964af64d3b4189547c2c52d2536a12c811c))
* **deps:** update actions/checkout digest to 8e8c483 ([10b3c97](https://github.com/muhlba91/onyx-client/commit/10b3c972506cbb00dfee5355b9bfc712a5f047ae))
* **deps:** update actions/checkout digest to 93cb6ef ([9cb230b](https://github.com/muhlba91/onyx-client/commit/9cb230b82e01a96ba0f89ceb9117cdb05e1b316a))
* **deps:** update actions/setup-python action to v6.1.0 ([6ae0cda](https://github.com/muhlba91/onyx-client/commit/6ae0cdafd6e27f14bbd0d4d0f97a2b96188e5cd1))
* **deps:** update actions/upload-artifact action to v6 ([2f6b435](https://github.com/muhlba91/onyx-client/commit/2f6b43568b7bd6b8a5f5aac2e4e25cedff962dc7))
* **deps:** update dependencies ([36b61bc](https://github.com/muhlba91/onyx-client/commit/36b61bc6c1500ed8709ceb1ccda5b1fecd7560f4))
* **deps:** update dependency aiohttp to v3.13.3 ([b9e8b49](https://github.com/muhlba91/onyx-client/commit/b9e8b49a31085ae1bf6830d4a26666a7e9ba502d))
* **deps:** update dependency coverage to v7.12.0 ([57f6b31](https://github.com/muhlba91/onyx-client/commit/57f6b31cd6198cdbe7bd77a952d085a2e6a92749))
* **deps:** update dependency coverage to v7.13.0 ([2d9d935](https://github.com/muhlba91/onyx-client/commit/2d9d9355a54d379e5999fc04d2f746eb4bacbb2d))
* **deps:** update dependency coverage to v7.13.1 ([d4e9e1f](https://github.com/muhlba91/onyx-client/commit/d4e9e1fa84e60ca130f7e31c4b99e8228e70223a))
* **deps:** update dependency pre-commit to v4.5.0 ([43a793f](https://github.com/muhlba91/onyx-client/commit/43a793f23561a7652df33f5c01de3bc3f1d6b647))
* **deps:** update dependency pre-commit to v4.5.1 ([1bdc8d2](https://github.com/muhlba91/onyx-client/commit/1bdc8d22214ff482480b558461e5ee8ff3045fd4))
* **deps:** update dependency pytest to v9.0.2 ([8f2da1b](https://github.com/muhlba91/onyx-client/commit/8f2da1b05a35b9542ad7f47a2e8c1613086623f2))
* **deps:** update dependency ruff to v0.14.10 ([1bab7cc](https://github.com/muhlba91/onyx-client/commit/1bab7cc1c8199044ecdd1b7ce5ebef9fe5dcafe8))
* **deps:** update dependency ruff to v0.14.11 ([f630951](https://github.com/muhlba91/onyx-client/commit/f630951cb42475402a8127536d5792c34ce28bd6))
* **deps:** update dependency ruff to v0.14.6 ([f29f922](https://github.com/muhlba91/onyx-client/commit/f29f92221685c7e43ab0d39cb5814311aa135aad))
* **deps:** update dependency ruff to v0.14.7 ([269eeaf](https://github.com/muhlba91/onyx-client/commit/269eeafccdc818508e8d7ffba6ee3d494140d198))
* **deps:** update dependency ruff to v0.14.8 ([c58e1b3](https://github.com/muhlba91/onyx-client/commit/c58e1b33e3330c9b537aa8045d8c8e059cf90e08))
* **deps:** update dependency ruff to v0.14.9 ([edd16cc](https://github.com/muhlba91/onyx-client/commit/edd16cc590c54cd48e443fef362f33290f1a4b4a))
* **deps:** update github/codeql-action action to v4.31.4 ([2fb110c](https://github.com/muhlba91/onyx-client/commit/2fb110c6381e51fce9ba5fd2bcb03b3b5ecda84b))
* **deps:** update github/codeql-action action to v4.31.5 ([03505ec](https://github.com/muhlba91/onyx-client/commit/03505ece5175690b5f2a626ece1fa2a9b256a481))
* **deps:** update github/codeql-action action to v4.31.6 ([998b905](https://github.com/muhlba91/onyx-client/commit/998b905b7e086ede11c0efd8391260cb14674653))
* **deps:** update github/codeql-action action to v4.31.7 ([91b7ef6](https://github.com/muhlba91/onyx-client/commit/91b7ef676f426764a83dc1715ca617f44fed6a70))
* **deps:** update github/codeql-action action to v4.31.8 ([883c539](https://github.com/muhlba91/onyx-client/commit/883c539bddafa9e7b826d1649242935542c86c42))
* **deps:** update github/codeql-action action to v4.31.9 ([ee94bbd](https://github.com/muhlba91/onyx-client/commit/ee94bbd2f4d3b4368d66f00a94db8f92234a31c0))
* **deps:** update step-security/harden-runner action to v2.13.3 ([4dc40ab](https://github.com/muhlba91/onyx-client/commit/4dc40ab20af3e92062738ff413ca442bd97c7a5c))
* **deps:** update step-security/harden-runner action to v2.14.0 ([17a04d8](https://github.com/muhlba91/onyx-client/commit/17a04d8d31dbea5286152820e2e9e2c072b4c155))

## [10.1.1](https://github.com/muhlba91/onyx-client/compare/v10.1.0...v10.1.1) (2025-11-14)


### Miscellaneous Chores

* **deps:** update actions/dependency-review-action action to v4.8.2 ([3d4b1d3](https://github.com/muhlba91/onyx-client/commit/3d4b1d381ad30103465e351a7121c3f2c1fd25d7))
* **deps:** update dependency aiohttp to v3.13.2 ([11c8f6c](https://github.com/muhlba91/onyx-client/commit/11c8f6c16b857b984881c379df04e22524595792))
* **deps:** update dependency coverage to v7.11.1 ([2279dfe](https://github.com/muhlba91/onyx-client/commit/2279dfe94cc6746d07c151f22990e982ad2a6424))
* **deps:** update dependency coverage to v7.11.2 ([16f4513](https://github.com/muhlba91/onyx-client/commit/16f4513c7e89b38b85309c31f6d53effe7c3380a))
* **deps:** update dependency coverage to v7.11.3 ([b0c0990](https://github.com/muhlba91/onyx-client/commit/b0c0990a0758525bd005605c021fbb24921128ec))
* **deps:** update dependency pre-commit to v4.4.0 ([3b06298](https://github.com/muhlba91/onyx-client/commit/3b06298bc5428509316fe2bc59ce849d499cae95))
* **deps:** update dependency pytest to v9 ([d1d0ff3](https://github.com/muhlba91/onyx-client/commit/d1d0ff320c79caa600db2e6659816393c49933a3))
* **deps:** update dependency pytest to v9.0.1 ([6b30a20](https://github.com/muhlba91/onyx-client/commit/6b30a20365e5cfe6fd2c3df70ed29ec6d2fed817))
* **deps:** update dependency ruff to v0.14.3 ([7a5bc71](https://github.com/muhlba91/onyx-client/commit/7a5bc71f75155165a199e6b584000356a4531c9a))
* **deps:** update dependency ruff to v0.14.4 ([2d4b531](https://github.com/muhlba91/onyx-client/commit/2d4b53186939be83d52fe651e524d246ef954369))
* **deps:** update dependency ruff to v0.14.5 ([26fecca](https://github.com/muhlba91/onyx-client/commit/26feccac8efb2a36885b405039897048ece59bd1))
* **deps:** update github/codeql-action action to v4.31.1 ([3810333](https://github.com/muhlba91/onyx-client/commit/381033330f67472518f32f6ac2971da5c0addc01))
* **deps:** update github/codeql-action action to v4.31.2 ([f8e213e](https://github.com/muhlba91/onyx-client/commit/f8e213e3b855f89da037a4c3cc5ebb4ef6a3dbde))
* **deps:** update github/codeql-action action to v4.31.3 ([83ee6f0](https://github.com/muhlba91/onyx-client/commit/83ee6f09296b9177642523c4aa647a109c4990a2))
* **deps:** update step-security/harden-runner action to v2.13.2 ([604d30e](https://github.com/muhlba91/onyx-client/commit/604d30e24391ef747b3f1382ecfd032df90c4b92))

## [10.1.0](https://github.com/muhlba91/onyx-client/compare/v10.0.0...v10.1.0) (2025-10-26)


### Features

* upgrade to python 3.13 ([3f2c2b2](https://github.com/muhlba91/onyx-client/commit/3f2c2b2d75e2087539f16ff8f08edeed342cb14a))

## [10.0.0](https://github.com/muhlba91/onyx-client/compare/v9.3.0...v10.0.0) (2025-10-26)


### ⚠ BREAKING CHANGES

* support local API address

### Features

* implement local API access; fix [#275](https://github.com/muhlba91/onyx-client/issues/275) ([ba95ed0](https://github.com/muhlba91/onyx-client/commit/ba95ed0e719fa60af6906777c952cfe9fd3bb84c))


### Bug Fixes

* fix authorizer for local API address ([bc07051](https://github.com/muhlba91/onyx-client/commit/bc070512cbc4c91423b77a0ae00f153e837c0b0c))
* fix ssl setting for local requests and examples ([e0c7743](https://github.com/muhlba91/onyx-client/commit/e0c7743741b00c7072ed7213c16e9798d8b3d3b1))


### Miscellaneous Chores

* **deps:** update actions/dependency-review-action action to v4.7.2 ([c16f6ad](https://github.com/muhlba91/onyx-client/commit/c16f6ade6637a2e1e014e336f37315e9b79b2218))
* **deps:** update actions/dependency-review-action action to v4.7.3 ([f85518a](https://github.com/muhlba91/onyx-client/commit/f85518a53ef59b03696ab2a05d6d8f95c1fd108d))
* **deps:** update actions/dependency-review-action action to v4.8.0 ([49b021d](https://github.com/muhlba91/onyx-client/commit/49b021db60c596986aa7f8e9f9f1b258651931a1))
* **deps:** update actions/dependency-review-action action to v4.8.1 ([8a4aca1](https://github.com/muhlba91/onyx-client/commit/8a4aca1a5175c03122cf7828f495b8b026822ff6))
* **deps:** update actions/setup-python action to v6 ([ed4ced1](https://github.com/muhlba91/onyx-client/commit/ed4ced12f7858995ca47f686d57dec6cc87c96c6))
* **deps:** update actions/upload-artifact action to v5 ([5ad0a5f](https://github.com/muhlba91/onyx-client/commit/5ad0a5f8ffff866890b5eed2c47539955f3c864f))
* **deps:** update dependency aiohttp to v3.13.0 ([37305db](https://github.com/muhlba91/onyx-client/commit/37305db8ded192ef57f74a48925cb29d4376f53d))
* **deps:** update dependency aiohttp to v3.13.1 ([328a359](https://github.com/muhlba91/onyx-client/commit/328a3595a5d31afe835fa30b934b34e3d7457f31))
* **deps:** update dependency coverage to v7.10.5 ([15ebf28](https://github.com/muhlba91/onyx-client/commit/15ebf28047218b7b140e79595c376b8e599b8a10))
* **deps:** update dependency coverage to v7.10.6 ([b63364e](https://github.com/muhlba91/onyx-client/commit/b63364e957d19c15519234b9ae0e26d351e97e78))
* **deps:** update dependency coverage to v7.10.7 ([ed42ac1](https://github.com/muhlba91/onyx-client/commit/ed42ac1816062ad1057d18f01eabe2f92b2f064d))
* **deps:** update dependency coverage to v7.11.0 ([b4b91ce](https://github.com/muhlba91/onyx-client/commit/b4b91ce71bc1a37149eb00c49789c88105fb1f0c))
* **deps:** update dependency pytest to v8.4.2 ([4d12c42](https://github.com/muhlba91/onyx-client/commit/4d12c42515d0b63b9cc3a063fee65a887596e418))
* **deps:** update dependency pytest-asyncio to v1.2.0 ([1a7b35b](https://github.com/muhlba91/onyx-client/commit/1a7b35b55a71acf291f3424b76eef0a770734c39))
* **deps:** update dependency pytest-cov to v6.3.0 ([9762ba4](https://github.com/muhlba91/onyx-client/commit/9762ba4ff64f7ae2014a23c3a14c6873718afa64))
* **deps:** update dependency pytest-cov to v7 ([caf7bd1](https://github.com/muhlba91/onyx-client/commit/caf7bd17d46521685921d73bf3fe6331bb631c7a))
* **deps:** update dependency ruff to ^0.13.0 ([7fd6357](https://github.com/muhlba91/onyx-client/commit/7fd6357382336008faf7744e6faff011815359f7))
* **deps:** update dependency ruff to ^0.14.0 ([17ef3f1](https://github.com/muhlba91/onyx-client/commit/17ef3f18b65557c07b242ff47e24c891ab4aaca0))
* **deps:** update dependency ruff to v0.12.10 ([61391a8](https://github.com/muhlba91/onyx-client/commit/61391a85e96fd1e7d685c66ea778b79b1d5f8dba))
* **deps:** update dependency ruff to v0.12.11 ([4be2a34](https://github.com/muhlba91/onyx-client/commit/4be2a348b4e222cdb8f74a2e5d39db279f473b87))
* **deps:** update dependency ruff to v0.12.12 ([04b7be2](https://github.com/muhlba91/onyx-client/commit/04b7be2b4a58e19f89227062dfa6c7a7913e4221))
* **deps:** update dependency ruff to v0.13.1 ([de05744](https://github.com/muhlba91/onyx-client/commit/de05744ce8d83fb039a38689ed89f9d2cba1fce5))
* **deps:** update dependency ruff to v0.13.2 ([a019da7](https://github.com/muhlba91/onyx-client/commit/a019da71155b895928f85e1b04c9628ba8aa70b4))
* **deps:** update dependency ruff to v0.13.3 ([ea56e09](https://github.com/muhlba91/onyx-client/commit/ea56e0933e20996dd47884070dbdac67564c15ec))
* **deps:** update dependency ruff to v0.14.1 ([c458374](https://github.com/muhlba91/onyx-client/commit/c4583748425c4a8aeb9150ce1b94bfbe3189a24a))
* **deps:** update dependency ruff to v0.14.2 ([2ea8bad](https://github.com/muhlba91/onyx-client/commit/2ea8bad0f282f31fb3d97b9dec07e0732a188b20))
* **deps:** update github/codeql-action action to v3.29.10 ([b6daadb](https://github.com/muhlba91/onyx-client/commit/b6daadbe9a50b168e5f74890d4ffb2c84def7878))
* **deps:** update github/codeql-action action to v3.29.11 ([1e863e3](https://github.com/muhlba91/onyx-client/commit/1e863e3c2e7ed2d1722e76a0b377f32750eff8c4))
* **deps:** update github/codeql-action action to v3.30.1 ([cfc917d](https://github.com/muhlba91/onyx-client/commit/cfc917de2ddcbc9302b0311230999c9f6807860b))
* **deps:** update github/codeql-action action to v3.30.2 ([bc0a949](https://github.com/muhlba91/onyx-client/commit/bc0a949397e95a7cdf3a2b31280e80802426065f))
* **deps:** update github/codeql-action action to v3.30.3 ([ec204a3](https://github.com/muhlba91/onyx-client/commit/ec204a3426d4297b730fcc480e0f1cbcd0480ec2))
* **deps:** update github/codeql-action action to v3.30.4 ([0ef6ef1](https://github.com/muhlba91/onyx-client/commit/0ef6ef1ee61507a928ca4ae7d4645bee6d7dbe7b))
* **deps:** update github/codeql-action action to v3.30.5 ([58d4f55](https://github.com/muhlba91/onyx-client/commit/58d4f55619900a1f9f5e4f79e3eb98651823b7d0))
* **deps:** update github/codeql-action action to v3.30.6 ([3385e55](https://github.com/muhlba91/onyx-client/commit/3385e5544c55e804656475c66596537cf78e44e5))
* **deps:** update github/codeql-action action to v3.30.7 ([0ec4101](https://github.com/muhlba91/onyx-client/commit/0ec4101619c0b033646f2fb8e32770b356febddf))
* **deps:** update github/codeql-action action to v4 ([a6223d1](https://github.com/muhlba91/onyx-client/commit/a6223d137eaeded307d0044d37a822b8161e617f))
* **deps:** update github/codeql-action action to v4.30.8 ([5eef2c9](https://github.com/muhlba91/onyx-client/commit/5eef2c94df4937ba456334ddb5e79de82e669d38))
* **deps:** update github/codeql-action action to v4.30.9 ([37c1ae8](https://github.com/muhlba91/onyx-client/commit/37c1ae810d04ae964f037c190de5a41ad3dd08d1))
* **deps:** update github/codeql-action action to v4.31.0 ([8c2e3a6](https://github.com/muhlba91/onyx-client/commit/8c2e3a61c9768df752524f57a548df0553138319))
* **deps:** update ossf/scorecard-action action to v2.4.3 ([5d36a09](https://github.com/muhlba91/onyx-client/commit/5d36a09b4b7a56f37ffa44d371dcfb02a837bca1))
* **deps:** update step-security/harden-runner action to v2.13.1 ([166dc1f](https://github.com/muhlba91/onyx-client/commit/166dc1f5ab681cf4a2acd6acd38462d956994ec8))

## [9.3.0](https://github.com/muhlba91/onyx-client/compare/v9.2.1...v9.3.0) (2025-08-17)


### Features

* update renovate to use preset ([9170922](https://github.com/muhlba91/onyx-client/commit/9170922eb5f6f68f41c75d96a9007ca19745365b))


### Miscellaneous Chores

* **config:** migrate config renovate.json ([e10d47a](https://github.com/muhlba91/onyx-client/commit/e10d47a1f255e5963e393b890a32873313e514f7))
* **deps:** update actions/checkout action to v4.3.0 ([b0eea79](https://github.com/muhlba91/onyx-client/commit/b0eea79466aed302e3e49ee2df0143fbadc1b75b))
* **deps:** update actions/checkout action to v5 ([8e677d3](https://github.com/muhlba91/onyx-client/commit/8e677d3f157319ff965b9b40376566f53b5df47b))
* **deps:** update actions/checkout digest to 08eba0b ([cf7eaf9](https://github.com/muhlba91/onyx-client/commit/cf7eaf9bebac85bd45cc22d2b9edb5c320859063))
* **deps:** update actions/dependency-review-action action to v4.7.0 ([7722e8c](https://github.com/muhlba91/onyx-client/commit/7722e8ce9d6d7dcaf0670eae593e33316c86f45a))
* **deps:** update actions/dependency-review-action action to v4.7.1 ([775a166](https://github.com/muhlba91/onyx-client/commit/775a166fb71326827404d4f77d7a25f8c1462cf0))
* **deps:** update actions/setup-python action to v5.6.0 ([5cec3ec](https://github.com/muhlba91/onyx-client/commit/5cec3ec970af5942ec45bfa6ccfef9726522822e))
* **deps:** update dependency aiohttp to v3.11.17 ([af6bdeb](https://github.com/muhlba91/onyx-client/commit/af6bdeb237986e1472ba25a8370e04ede1941d5d))
* **deps:** update dependency aiohttp to v3.11.18 ([f35e01f](https://github.com/muhlba91/onyx-client/commit/f35e01f2ae229fe119a817cbb0f2552c2c44740a))
* **deps:** update dependency aiohttp to v3.12.0 ([2095dd4](https://github.com/muhlba91/onyx-client/commit/2095dd4aa153d6447adce9db27ce7565d8af3d73))
* **deps:** update dependency aiohttp to v3.12.10 ([df3766c](https://github.com/muhlba91/onyx-client/commit/df3766c81ff3c8593c002dd39253d6f1d989ca42))
* **deps:** update dependency aiohttp to v3.12.12 ([b87924a](https://github.com/muhlba91/onyx-client/commit/b87924a15d7ad6909bd6f2c2001d564a6d21a485))
* **deps:** update dependency aiohttp to v3.12.13 ([d29acd7](https://github.com/muhlba91/onyx-client/commit/d29acd7aba6080ac20815db44dae334621572461))
* **deps:** update dependency aiohttp to v3.12.14 ([538c63d](https://github.com/muhlba91/onyx-client/commit/538c63d14d3017f81bf648b1ab4123af354d0a6c))
* **deps:** update dependency aiohttp to v3.12.15 ([96daf1f](https://github.com/muhlba91/onyx-client/commit/96daf1f37cae5629ae1e7d84087ffa27b481d3bd))
* **deps:** update dependency aiohttp to v3.12.2 ([8a7d9c6](https://github.com/muhlba91/onyx-client/commit/8a7d9c6817d35f7c97ef1b79215b29822dd3cdd8))
* **deps:** update dependency aiohttp to v3.12.4 ([1dafb74](https://github.com/muhlba91/onyx-client/commit/1dafb74490641d658e86cd19b85edd1110904a15))
* **deps:** update dependency aiohttp to v3.12.6 ([3a96e18](https://github.com/muhlba91/onyx-client/commit/3a96e188ca07188fe79207181d86d52e70e5243f))
* **deps:** update dependency aiohttp to v3.12.9 ([53ec9c6](https://github.com/muhlba91/onyx-client/commit/53ec9c604c46952e95f1de51fc19fbb037685f1c))
* **deps:** update dependency asyncio to v4 ([202d74c](https://github.com/muhlba91/onyx-client/commit/202d74c9a6d57f929d8ab4a584b642a39d1da6db))
* **deps:** update dependency coverage to v7.10.1 ([d69e513](https://github.com/muhlba91/onyx-client/commit/d69e5138c842f52fcb8d542c46d36d19bcafdf2d))
* **deps:** update dependency coverage to v7.10.2 ([c2e6498](https://github.com/muhlba91/onyx-client/commit/c2e64985de349db833be176be2834a059cba0e16))
* **deps:** update dependency coverage to v7.10.3 ([a2ec9ba](https://github.com/muhlba91/onyx-client/commit/a2ec9ba648bc8686bace04ad56c7a70cebe5cf18))
* **deps:** update dependency coverage to v7.10.4 ([d47618b](https://github.com/muhlba91/onyx-client/commit/d47618bd487806cb9d93f910e7f01fc2492b9511))
* **deps:** update dependency coverage to v7.8.1 ([251c1ea](https://github.com/muhlba91/onyx-client/commit/251c1ea49471951a858139522b06fe51f064c899))
* **deps:** update dependency coverage to v7.8.2 ([d879f45](https://github.com/muhlba91/onyx-client/commit/d879f451abc52e5508b7a9e7d77a80a06962b883))
* **deps:** update dependency coverage to v7.9.1 ([affdc4e](https://github.com/muhlba91/onyx-client/commit/affdc4e18b121d111ced19d69baddeae26dcd697))
* **deps:** update dependency coverage to v7.9.2 ([2f2b784](https://github.com/muhlba91/onyx-client/commit/2f2b784624aad29ec6a276db1d9354c135a8f321))
* **deps:** update dependency pre-commit to v4.3.0 ([1ff28e3](https://github.com/muhlba91/onyx-client/commit/1ff28e38cd3c23b12a0f778b6f95c9201e4bff44))
* **deps:** update dependency pytest to v8.4.0 ([ef9bf1c](https://github.com/muhlba91/onyx-client/commit/ef9bf1c7f576fec14c208ca7fe628c3063846158))
* **deps:** update dependency pytest to v8.4.1 ([81de501](https://github.com/muhlba91/onyx-client/commit/81de5012ebf0d58bfcc511b81e0b7f5eb6a1ae59))
* **deps:** update dependency pytest-asyncio to v1 ([2c04a49](https://github.com/muhlba91/onyx-client/commit/2c04a497a85a7b36c9a880426e4709468776f122))
* **deps:** update dependency pytest-asyncio to v1.1.0 ([a2cb9ec](https://github.com/muhlba91/onyx-client/commit/a2cb9ec56e84f8011be8909519b3ab9d04d073d1))
* **deps:** update dependency pytest-cov to v6.1.1 ([d8ceb11](https://github.com/muhlba91/onyx-client/commit/d8ceb11af853f8a4486a19b456ad5af95978bf20))
* **deps:** update dependency pytest-cov to v6.2.1 ([7510c5c](https://github.com/muhlba91/onyx-client/commit/7510c5c0d1afa6be288bd72c49f31cf057fc4282))
* **deps:** update dependency ruff to ^0.12.0 ([6eedce6](https://github.com/muhlba91/onyx-client/commit/6eedce6befa50bb3ffe82ec24929263658a3dd34))
* **deps:** update dependency ruff to v0.11.10 ([9a0fdc3](https://github.com/muhlba91/onyx-client/commit/9a0fdc371a68571b40acd4f6c1364fff5cb7440b))
* **deps:** update dependency ruff to v0.11.11 ([e9c539d](https://github.com/muhlba91/onyx-client/commit/e9c539d11fe0814c15fa259e0bc54e0d6ddd8ed9))
* **deps:** update dependency ruff to v0.11.12 ([85f5b7a](https://github.com/muhlba91/onyx-client/commit/85f5b7a5a7df11195082fbda92072c4f500bf00d))
* **deps:** update dependency ruff to v0.11.13 ([912510c](https://github.com/muhlba91/onyx-client/commit/912510c09ae89cb35af32357d09c7baa2fea6dd5))
* **deps:** update dependency ruff to v0.11.3 ([52b050b](https://github.com/muhlba91/onyx-client/commit/52b050b70d43cfe7e19a8834583dde6edc46cdd6))
* **deps:** update dependency ruff to v0.11.4 ([6e3550c](https://github.com/muhlba91/onyx-client/commit/6e3550ce6aea3a0d2eda29992e3b9bbc51dd3649))
* **deps:** update dependency ruff to v0.11.5 ([2ab0398](https://github.com/muhlba91/onyx-client/commit/2ab0398efe66b1380199bb3bd2c24c47672d696d))
* **deps:** update dependency ruff to v0.11.6 ([6eef240](https://github.com/muhlba91/onyx-client/commit/6eef240c95daa29fb6d10a2810cab718610c783f))
* **deps:** update dependency ruff to v0.11.7 ([e640f85](https://github.com/muhlba91/onyx-client/commit/e640f857c2e4c53ae8c270343922a13aadcaa964))
* **deps:** update dependency ruff to v0.11.8 ([49da0a7](https://github.com/muhlba91/onyx-client/commit/49da0a7f2a31a0408cf67b707c6ff4d909119536))
* **deps:** update dependency ruff to v0.11.9 ([ab0c914](https://github.com/muhlba91/onyx-client/commit/ab0c9145cde1b881e697fa718218b83ace2a9ac2))
* **deps:** update dependency ruff to v0.12.1 ([663956f](https://github.com/muhlba91/onyx-client/commit/663956f9fc028e7824b0121187ab91894bbbec5f))
* **deps:** update dependency ruff to v0.12.2 ([3a514e5](https://github.com/muhlba91/onyx-client/commit/3a514e538e8008afd4c18fc4820bca681902b9e6))
* **deps:** update dependency ruff to v0.12.3 ([b7f8d61](https://github.com/muhlba91/onyx-client/commit/b7f8d61736a48e50def8371de1823e0e1c907d63))
* **deps:** update dependency ruff to v0.12.4 ([b86df44](https://github.com/muhlba91/onyx-client/commit/b86df4435b7487057b8451894d3a163261d9d6e7))
* **deps:** update dependency ruff to v0.12.5 ([b626abf](https://github.com/muhlba91/onyx-client/commit/b626abff5a49227833d48ed1a139cde24033477b))
* **deps:** update dependency ruff to v0.12.7 ([b7f411e](https://github.com/muhlba91/onyx-client/commit/b7f411eaa2b073839dd8c71d399a4d7bb66a83a5))
* **deps:** update dependency ruff to v0.12.8 ([373fe7c](https://github.com/muhlba91/onyx-client/commit/373fe7c50755fb58d655928a407564346409c912))
* **deps:** update dependency ruff to v0.12.9 ([b73e4f9](https://github.com/muhlba91/onyx-client/commit/b73e4f9179e431f194674a05ae576daa38b0b224))
* **deps:** update github/codeql-action action to v3.28.14 ([f999c16](https://github.com/muhlba91/onyx-client/commit/f999c1624d1a980f445deb3c2c798d6f37fbec74))
* **deps:** update github/codeql-action action to v3.28.15 ([9fa2d83](https://github.com/muhlba91/onyx-client/commit/9fa2d83aa3103a04fff06d075e5db75342bceb4d))
* **deps:** update github/codeql-action action to v3.28.16 ([74720d4](https://github.com/muhlba91/onyx-client/commit/74720d49976f1fdfeef0e1851e3bcacd41ff95e5))
* **deps:** update github/codeql-action action to v3.28.17 ([1c9e2ad](https://github.com/muhlba91/onyx-client/commit/1c9e2ad1dbc93d91fb8c7091cde2efd2144b74a4))
* **deps:** update github/codeql-action action to v3.28.18 ([d9fd795](https://github.com/muhlba91/onyx-client/commit/d9fd795858800f5f0fe11047d1fa58fb734590f1))
* **deps:** update github/codeql-action action to v3.28.19 ([183d710](https://github.com/muhlba91/onyx-client/commit/183d710f0b96a5614fb348bd475d583e227146c5))
* **deps:** update github/codeql-action action to v3.29.0 ([1913903](https://github.com/muhlba91/onyx-client/commit/1913903dc457e83ae10d89b0b019cca8404ecce5))
* **deps:** update github/codeql-action action to v3.29.1 ([333320d](https://github.com/muhlba91/onyx-client/commit/333320d55f30228f8cdb17514e79466c7219df83))
* **deps:** update github/codeql-action action to v3.29.2 ([bbcda85](https://github.com/muhlba91/onyx-client/commit/bbcda85e4d9a31f5c9780c696d57e3bb02f548c4))
* **deps:** update github/codeql-action action to v3.29.3 ([5f90ba4](https://github.com/muhlba91/onyx-client/commit/5f90ba4a25bb366d187446ce8102c89dd84cae6a))
* **deps:** update github/codeql-action action to v3.29.4 ([11ceadc](https://github.com/muhlba91/onyx-client/commit/11ceadc23469502962e3853d6d333a7f77cb4e52))
* **deps:** update github/codeql-action action to v3.29.5 ([5b8719b](https://github.com/muhlba91/onyx-client/commit/5b8719bb30deb76888c07357cfcb2ca637ac4353))
* **deps:** update github/codeql-action action to v3.29.7 ([762fd4c](https://github.com/muhlba91/onyx-client/commit/762fd4cebd09f5082091cfc177656fcec2dc0afd))
* **deps:** update github/codeql-action action to v3.29.8 ([0418653](https://github.com/muhlba91/onyx-client/commit/0418653b82ff4ca2cb199c8d83c8edb7545e6fc3))
* **deps:** update github/codeql-action action to v3.29.9 ([19697b3](https://github.com/muhlba91/onyx-client/commit/19697b3e39b55b743714f94f99d4330a1fcee24b))
* **deps:** update ossf/scorecard-action action to v2.4.2 ([98cd9ab](https://github.com/muhlba91/onyx-client/commit/98cd9ab97e84b869ed5be0a2b60d94eae60908d4))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.10 ([d7544aa](https://github.com/muhlba91/onyx-client/commit/d7544aa7202a785fc2b9367711d70adcc934c791))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.11 ([c9a61fa](https://github.com/muhlba91/onyx-client/commit/c9a61fab1f872fc6349503674fa16a3a7788cb43))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.12 ([707e035](https://github.com/muhlba91/onyx-client/commit/707e03563daacb74d6166876d967b525f084b47b))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.13 ([b5accb5](https://github.com/muhlba91/onyx-client/commit/b5accb51778c2f6dfdf435566dbe35ddaf85058a))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.3 ([2a0ee45](https://github.com/muhlba91/onyx-client/commit/2a0ee455266a8f850395f7cb8f2f9365cae003e5))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.4 ([b08ecbc](https://github.com/muhlba91/onyx-client/commit/b08ecbc46aee6800efa866cbe4a8034820ba2ef3))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.5 ([6b0f5cb](https://github.com/muhlba91/onyx-client/commit/6b0f5cbeaeaa46067bca91b82b82aa2cc3f5f5fd))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.6 ([6739c5b](https://github.com/muhlba91/onyx-client/commit/6739c5bf9492d55c30dd649596fda2c874a4c57a))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.7 ([4553d79](https://github.com/muhlba91/onyx-client/commit/4553d792f469beae0e6e8c164e8f21f4a13124a5))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.8 ([b5359d7](https://github.com/muhlba91/onyx-client/commit/b5359d7e1148eff5d12e5ae6f0c825bf74ff15a6))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.9 ([38fda12](https://github.com/muhlba91/onyx-client/commit/38fda1247874067e538822709a9c7d7b20679e57))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.0 ([2d4de2b](https://github.com/muhlba91/onyx-client/commit/2d4de2ba1f98358901e8a602a8b59aa367881940))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.1 ([b7b5f05](https://github.com/muhlba91/onyx-client/commit/b7b5f05d9caa7ae020233cef46c30d9a2f878840))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.2 ([d764d0e](https://github.com/muhlba91/onyx-client/commit/d764d0ec9758cc7982fd4dc34050509cf97b49b7))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.3 ([36af392](https://github.com/muhlba91/onyx-client/commit/36af3920c3a56d38825f925e9874c97f649c91f6))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.4 ([8427eb5](https://github.com/muhlba91/onyx-client/commit/8427eb5279b6e70cd4fab413c83b457adf53b243))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.12.5 ([751093c](https://github.com/muhlba91/onyx-client/commit/751093c7d482a583c8368c16ff3c550a88ab47f4))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.24.3 ([bb1d362](https://github.com/muhlba91/onyx-client/commit/bb1d362fdc99b233f3633e4952448c552e8dcd5d))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.25.0 ([5fe0318](https://github.com/muhlba91/onyx-client/commit/5fe03188dff54e8b24005ffda3076dfd720fa6c0))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.25.1 ([64807df](https://github.com/muhlba91/onyx-client/commit/64807dfc024be61dc14981f2a0b0c3e99780ce46))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.26.0 ([23ea009](https://github.com/muhlba91/onyx-client/commit/23ea0095121509cf2becbe519d4a8423be7fcc00))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.27.0 ([0f3a63e](https://github.com/muhlba91/onyx-client/commit/0f3a63ea9f56b1277c9c243d6ed3a67a32a2dfbb))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.27.1 ([c89e427](https://github.com/muhlba91/onyx-client/commit/c89e4271012e148abdc1bc0e3080a43e05ae83ce))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.27.2 ([3676396](https://github.com/muhlba91/onyx-client/commit/36763963006715713c3380f25fcacb76700d9810))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.28.0 ([147ab00](https://github.com/muhlba91/onyx-client/commit/147ab00bde9b972b04b562dedde67e069e175c15))
* **deps:** update step-security/harden-runner action to v2.12.0 ([b1ece90](https://github.com/muhlba91/onyx-client/commit/b1ece9038cb8b937d363ec7d395aa0ab359a4600))
* **deps:** update step-security/harden-runner action to v2.12.1 ([0e46198](https://github.com/muhlba91/onyx-client/commit/0e461981bd8d2305fa904ad6c191e49eb6fe230b))
* **deps:** update step-security/harden-runner action to v2.12.2 ([aee410c](https://github.com/muhlba91/onyx-client/commit/aee410c79afeebf918a3d076784583cb30a2f2f6))
* **deps:** update step-security/harden-runner action to v2.13.0 ([0185757](https://github.com/muhlba91/onyx-client/commit/0185757ba3d28b554d8e393921ac5fdba13e3ffe))

## [9.2.1](https://github.com/muhlba91/onyx-client/compare/v9.2.0...v9.2.1) (2025-04-02)


### Miscellaneous Chores

* **deps:** update abatilo/actions-poetry action to v4 ([b519840](https://github.com/muhlba91/onyx-client/commit/b519840daf6e921e91557c8d18936307d7c27b88))
* **deps:** update actions/dependency-review-action action to v4.6.0 ([eb122bc](https://github.com/muhlba91/onyx-client/commit/eb122bc250c78a6fe2e5042f0f6de151957e5859))
* **deps:** update actions/setup-python action to v5.4.0 ([4e4b9ca](https://github.com/muhlba91/onyx-client/commit/4e4b9ca24d7db5da9ca1deacfccb550ebae7be52))
* **deps:** update actions/setup-python action to v5.5.0 ([cd190f0](https://github.com/muhlba91/onyx-client/commit/cd190f04ae6bd1342069717db9e4cd40dde6748f))
* **deps:** update actions/upload-artifact action to v4.5.0 ([d5fa71a](https://github.com/muhlba91/onyx-client/commit/d5fa71a60471936fbfc4d6a248887fa2ff038ec9))
* **deps:** update actions/upload-artifact action to v4.6.0 ([7b865d1](https://github.com/muhlba91/onyx-client/commit/7b865d13107c4bc9589074d934e2abb34f474570))
* **deps:** update actions/upload-artifact action to v4.6.1 ([53d4cd4](https://github.com/muhlba91/onyx-client/commit/53d4cd456df87f5f7d5a7760abd761832430e7c0))
* **deps:** update actions/upload-artifact action to v4.6.2 ([ea4fdeb](https://github.com/muhlba91/onyx-client/commit/ea4fdebf77cfc86081a2273f3a3d70e9822f5a28))
* **deps:** update coverallsapp/github-action action to v2.3.6 ([b41f1d9](https://github.com/muhlba91/onyx-client/commit/b41f1d9de8ec21bd32b8d19889c3d8ed07989c08))
* **deps:** update dependency aiohttp to v3.11.11 ([6564ed7](https://github.com/muhlba91/onyx-client/commit/6564ed74e137a49524abeb3329708ae944cd43fc))
* **deps:** update dependency aiohttp to v3.11.12 ([97b9203](https://github.com/muhlba91/onyx-client/commit/97b92038f885ed660e666f10b04a22a6bce1836a))
* **deps:** update dependency aiohttp to v3.11.13 ([8dd36cb](https://github.com/muhlba91/onyx-client/commit/8dd36cb20d586549834040a8aa7cba4f38623b21))
* **deps:** update dependency aiohttp to v3.11.14 ([0c5a6ae](https://github.com/muhlba91/onyx-client/commit/0c5a6ae1681c041f2c8eb30166927f1e40b9bff4))
* **deps:** update dependency aiohttp to v3.11.15 ([38c71ed](https://github.com/muhlba91/onyx-client/commit/38c71eddc7fb77ae286a1a5588859ed1b76db44c))
* **deps:** update dependency aiohttp to v3.11.16 ([003e229](https://github.com/muhlba91/onyx-client/commit/003e229a8c4c8abf24dc142614a7c2d99dbb0380))
* **deps:** update dependency aioresponses to v0.7.8 ([b6aaa03](https://github.com/muhlba91/onyx-client/commit/b6aaa039195424eb6af55581cdf9996e8cc65acb))
* **deps:** update dependency coverage to v7.6.10 ([0bebb0f](https://github.com/muhlba91/onyx-client/commit/0bebb0f1112c29484b8688d2179547a692a11aef))
* **deps:** update dependency coverage to v7.6.11 ([d20230f](https://github.com/muhlba91/onyx-client/commit/d20230f24d2d28372630a56d906f8e0d91193ac3))
* **deps:** update dependency coverage to v7.6.12 ([a602842](https://github.com/muhlba91/onyx-client/commit/a6028427617b4e08479d940d39027110f5d2dd9e))
* **deps:** update dependency coverage to v7.7.0 ([42b9918](https://github.com/muhlba91/onyx-client/commit/42b99184433b0c7f072ca93eb68b7c31281d16c7))
* **deps:** update dependency coverage to v7.7.1 ([4e010b8](https://github.com/muhlba91/onyx-client/commit/4e010b86c7a6b5c59bb22653c8868e75540f080c))
* **deps:** update dependency coverage to v7.8.0 ([1b99757](https://github.com/muhlba91/onyx-client/commit/1b997576d6a36fb165ef823085396e368baf7b77))
* **deps:** update dependency pre-commit to v4.1.0 ([22f760d](https://github.com/muhlba91/onyx-client/commit/22f760d096331a841698c50da78b364624214bd2))
* **deps:** update dependency pre-commit to v4.2.0 ([af2646b](https://github.com/muhlba91/onyx-client/commit/af2646b7e88b0c2061eeb7d413cd64c1af8985c3))
* **deps:** update dependency pytest to v8.3.5 ([03173c2](https://github.com/muhlba91/onyx-client/commit/03173c25283194f66dadb9737ddef8169f3e225c))
* **deps:** update dependency pytest-asyncio to ^0.25.0 ([f9f06a4](https://github.com/muhlba91/onyx-client/commit/f9f06a4e5535ee9b76cfa491237abda01a555894))
* **deps:** update dependency pytest-asyncio to ^0.26.0 ([1802377](https://github.com/muhlba91/onyx-client/commit/18023776604964c4cd1c1f94cd666ff6223e37ba))
* **deps:** update dependency pytest-asyncio to v0.25.1 ([ef3f9c3](https://github.com/muhlba91/onyx-client/commit/ef3f9c3e27f099a1141d40435bfe03246fae66bb))
* **deps:** update dependency pytest-asyncio to v0.25.2 ([52f68c1](https://github.com/muhlba91/onyx-client/commit/52f68c1bf949cfe6d12179366f8cc3547212c39d))
* **deps:** update dependency pytest-asyncio to v0.25.3 ([3ca4c2a](https://github.com/muhlba91/onyx-client/commit/3ca4c2a281a710a88439cd15382275a05038e55a))
* **deps:** update dependency pytest-cov to v6.1.0 ([d2ed85a](https://github.com/muhlba91/onyx-client/commit/d2ed85a56dd33a389e004599f023dcaeeab0f8c1))
* **deps:** update dependency ruff to ^0.10.0 ([820cd67](https://github.com/muhlba91/onyx-client/commit/820cd67bc91aaa3326b29880bf535f709fe5699f))
* **deps:** update dependency ruff to ^0.11.0 ([c685bfa](https://github.com/muhlba91/onyx-client/commit/c685bfa11d5b3fb9f46dd8717e14e7951e38fe6c))
* **deps:** update dependency ruff to ^0.9.0 ([e6d71d7](https://github.com/muhlba91/onyx-client/commit/e6d71d7d901db4c8a13e420b1382bb7298d04405))
* **deps:** update dependency ruff to v0.11.1 ([da591e5](https://github.com/muhlba91/onyx-client/commit/da591e52f44c70c603f5e0c84bb28fb8058ca6ef))
* **deps:** update dependency ruff to v0.11.2 ([b980227](https://github.com/muhlba91/onyx-client/commit/b980227ce8ea4aaf661a0064f99af29aa14b9582))
* **deps:** update dependency ruff to v0.8.3 ([ddaccd5](https://github.com/muhlba91/onyx-client/commit/ddaccd5b2d5728ec3469a09908084e4b7aa31c88))
* **deps:** update dependency ruff to v0.8.4 ([0d30397](https://github.com/muhlba91/onyx-client/commit/0d30397f42e1df5b0289f4b681f4c92e54b334ef))
* **deps:** update dependency ruff to v0.8.5 ([c57f8ab](https://github.com/muhlba91/onyx-client/commit/c57f8ab9b50ebe56365b939badf44fce47fda920))
* **deps:** update dependency ruff to v0.8.6 ([02aa8f9](https://github.com/muhlba91/onyx-client/commit/02aa8f92466d7eb0be085184a9cf3810dc5dd082))
* **deps:** update dependency ruff to v0.9.1 ([375e5ae](https://github.com/muhlba91/onyx-client/commit/375e5ae862e79b8d6de9cae44b639582a26523e0))
* **deps:** update dependency ruff to v0.9.10 ([b0ebf03](https://github.com/muhlba91/onyx-client/commit/b0ebf033258951fd0605135d133e60f4a3b7173d))
* **deps:** update dependency ruff to v0.9.2 ([e184ad3](https://github.com/muhlba91/onyx-client/commit/e184ad315454113ff5e374f34f307386986ab894))
* **deps:** update dependency ruff to v0.9.3 ([c368f3b](https://github.com/muhlba91/onyx-client/commit/c368f3bf0ca975c2626502682dde35199b072906))
* **deps:** update dependency ruff to v0.9.4 ([f6f1aa5](https://github.com/muhlba91/onyx-client/commit/f6f1aa5ed63622013ffd1703dc9f939be5253a1e))
* **deps:** update dependency ruff to v0.9.5 ([71ce0f9](https://github.com/muhlba91/onyx-client/commit/71ce0f91cd07e80f0be7afeca8b24c9f5e6e72cc))
* **deps:** update dependency ruff to v0.9.6 ([45e457e](https://github.com/muhlba91/onyx-client/commit/45e457e528b1fcf82fb5fadf3c7630f24818fbf4))
* **deps:** update dependency ruff to v0.9.7 ([b220ba0](https://github.com/muhlba91/onyx-client/commit/b220ba02a6456ebcb979090fe09cb5c615e6782f))
* **deps:** update dependency ruff to v0.9.8 ([68b78f3](https://github.com/muhlba91/onyx-client/commit/68b78f3819b27a7500ff6bb69ab5eb7b613f36c1))
* **deps:** update dependency ruff to v0.9.9 ([667f601](https://github.com/muhlba91/onyx-client/commit/667f6014f2389991497d6717a51fee28b5526c3e))
* **deps:** update github/codeql-action action to v3.27.7 ([87cc243](https://github.com/muhlba91/onyx-client/commit/87cc2436d371011f771c94a2630b1801014991a7))
* **deps:** update github/codeql-action action to v3.27.8 ([e05b319](https://github.com/muhlba91/onyx-client/commit/e05b319e3560eb7bc687da95614ff86d3b6e6809))
* **deps:** update github/codeql-action action to v3.27.9 ([3426e1f](https://github.com/muhlba91/onyx-client/commit/3426e1f44831b1a3879bf429e3dfc507a69f434d))
* **deps:** update github/codeql-action action to v3.28.0 ([205b6e1](https://github.com/muhlba91/onyx-client/commit/205b6e1983207721d936eaa5b0321ff37bc2fcf8))
* **deps:** update github/codeql-action action to v3.28.1 ([c5441e5](https://github.com/muhlba91/onyx-client/commit/c5441e54141650218c018da479642c7febc4d12f))
* **deps:** update github/codeql-action action to v3.28.10 ([edb0d8d](https://github.com/muhlba91/onyx-client/commit/edb0d8dcc3e6331ba6d56ca692cadd4831f08584))
* **deps:** update github/codeql-action action to v3.28.11 ([45ade7b](https://github.com/muhlba91/onyx-client/commit/45ade7b8df57f38aec3fbd8dcc46b8d33eb6afcf))
* **deps:** update github/codeql-action action to v3.28.12 ([81c2876](https://github.com/muhlba91/onyx-client/commit/81c287610ea7987a9d065af01e5605a548595618))
* **deps:** update github/codeql-action action to v3.28.13 ([e930d0f](https://github.com/muhlba91/onyx-client/commit/e930d0f4623158760fd4b2eaaf790a2e3346722e))
* **deps:** update github/codeql-action action to v3.28.2 ([7962028](https://github.com/muhlba91/onyx-client/commit/7962028181e7fab358a855208688e4bfc14e5be8))
* **deps:** update github/codeql-action action to v3.28.3 ([d2339b4](https://github.com/muhlba91/onyx-client/commit/d2339b4d10f3baeb2bac22c014475301d424fd21))
* **deps:** update github/codeql-action action to v3.28.4 ([219f1b3](https://github.com/muhlba91/onyx-client/commit/219f1b374400a92a8a038e4ca5e7af41b7149309))
* **deps:** update github/codeql-action action to v3.28.5 ([6156fd6](https://github.com/muhlba91/onyx-client/commit/6156fd65398b5a8b42f5144ec42c8ef045c99707))
* **deps:** update github/codeql-action action to v3.28.6 ([f987ad8](https://github.com/muhlba91/onyx-client/commit/f987ad8c996f062578a57048c4cde767cda103af))
* **deps:** update github/codeql-action action to v3.28.7 ([bb39f12](https://github.com/muhlba91/onyx-client/commit/bb39f12754c612bd4f3f0029e25cbc410a44405c))
* **deps:** update github/codeql-action action to v3.28.8 ([a1c909f](https://github.com/muhlba91/onyx-client/commit/a1c909ff5b2e57f5a9aa3dc2725f56236b2ac1e0))
* **deps:** update github/codeql-action action to v3.28.9 ([df6f968](https://github.com/muhlba91/onyx-client/commit/df6f9686853333b342e54a86ce355232b39e69fd))
* **deps:** update ossf/scorecard-action action to v2.4.1 ([8a044b1](https://github.com/muhlba91/onyx-client/commit/8a044b1ff430c8596b87ddd2229eab50fb93a1aa))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.10.0 ([5746b03](https://github.com/muhlba91/onyx-client/commit/5746b03c5831e37a39f073d5a88cf4ce0d78ec10))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.0 ([ac3f21f](https://github.com/muhlba91/onyx-client/commit/ac3f21f1759a643fd1e9d2df6e27403c4e8a4366))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.1 ([aa1c716](https://github.com/muhlba91/onyx-client/commit/aa1c7160f3ed3cd624b371eb7e6e9cd6a54b676f))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.11.2 ([078a2d5](https://github.com/muhlba91/onyx-client/commit/078a2d5c598cb99a8e203da1d2836d6acde602f3))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.3 ([4b42bbc](https://github.com/muhlba91/onyx-client/commit/4b42bbc067788a1edc6f1e892e717a3cc3d11460))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.4 ([6a2db2a](https://github.com/muhlba91/onyx-client/commit/6a2db2a8ba88224d5b635176c35509d8642d3f5d))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.5 ([d6d31c8](https://github.com/muhlba91/onyx-client/commit/d6d31c835febeb31cbf059c727042a5064b3613d))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.6 ([78241fa](https://github.com/muhlba91/onyx-client/commit/78241fa8d7ffb4ec0c12bd9f108306c91ad28da8))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.0 ([c4c1571](https://github.com/muhlba91/onyx-client/commit/c4c157134583833d97b5085d9f33f3594c8c06fc))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.1 ([5e1d853](https://github.com/muhlba91/onyx-client/commit/5e1d8531fdd0ca13a552fd277a9fbaa8355e6bb5))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.10 ([51446ca](https://github.com/muhlba91/onyx-client/commit/51446ca00955989dcc8c76aa78f668019b2df6a3))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.2 ([219fbda](https://github.com/muhlba91/onyx-client/commit/219fbda5b5c23076fd4ec52cc8dca65ee29cdfe2))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.3 ([df7cb88](https://github.com/muhlba91/onyx-client/commit/df7cb889ac59c89b2c58814d56a2f2737252c4f9))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.4 ([651cb48](https://github.com/muhlba91/onyx-client/commit/651cb48e092b7aeffcbb672cacc743ae23689661))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.5 ([d526b35](https://github.com/muhlba91/onyx-client/commit/d526b3555f969883f63160746735442704d273a6))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.6 ([9946c2b](https://github.com/muhlba91/onyx-client/commit/9946c2b0a3fc9df2f84b0df067667b7274684d2a))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.7 ([239bad9](https://github.com/muhlba91/onyx-client/commit/239bad9b3b12d9692607c5fd75ccb029204562d9))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.8 ([da29e1b](https://github.com/muhlba91/onyx-client/commit/da29e1b30e5d06d986d961928b637b796e5a5458))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.9.9 ([2153e7b](https://github.com/muhlba91/onyx-client/commit/2153e7ba8d512146cbbb468e685337c436c66ea0))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.21.3 ([e45b490](https://github.com/muhlba91/onyx-client/commit/e45b49098b316104e2efd4037041eadb6fd17bf4))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.22.0 ([1fe25f9](https://github.com/muhlba91/onyx-client/commit/1fe25f9259fd614aae79a9be7a7de5d7b5623246))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.22.1 ([fd36336](https://github.com/muhlba91/onyx-client/commit/fd36336323fd14f4ef45f1f68ad5ab42514e1c3c))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.23.0 ([7263385](https://github.com/muhlba91/onyx-client/commit/72633858266e4441c0387ba9b0745928efa064cd))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.23.1 ([11939a4](https://github.com/muhlba91/onyx-client/commit/11939a49303051df20398045034bc2df28b018a7))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.23.2 ([458025f](https://github.com/muhlba91/onyx-client/commit/458025ff96221e3be0554d38949e2b96c20bf50a))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.23.3 ([ed25e28](https://github.com/muhlba91/onyx-client/commit/ed25e28f383fe901d5a183c53e28492427be3334))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.24.0 ([2dd6dd7](https://github.com/muhlba91/onyx-client/commit/2dd6dd777b0d0dc0e33089e3768b0b8ac003c27f))
* **deps:** update pre-commit hook gitleaks/gitleaks to v8.24.2 ([74f5021](https://github.com/muhlba91/onyx-client/commit/74f5021f226ba1e9afc441f0323ced92494eeb2d))
* **deps:** update pypa/gh-action-pypi-publish digest to 20d40f6 ([ddd05cf](https://github.com/muhlba91/onyx-client/commit/ddd05cf7137a007ecf81060509c3ea86e950048e))
* **deps:** update pypa/gh-action-pypi-publish digest to 31b23f5 ([c7c9e3f](https://github.com/muhlba91/onyx-client/commit/c7c9e3f74860ad451faec4fef33f6916df77368b))
* **deps:** update pypa/gh-action-pypi-publish digest to 67339c7 ([e6350e2](https://github.com/muhlba91/onyx-client/commit/e6350e2d7cbbf3fac532ca6030092c1758e0ceef))
* **deps:** update pypa/gh-action-pypi-publish digest to 8cafb5c ([a6522fb](https://github.com/muhlba91/onyx-client/commit/a6522fbcb9026347a3838e64d076d3937e32ac8b))
* **deps:** update pypa/gh-action-pypi-publish digest to 916e576 ([bcd4734](https://github.com/muhlba91/onyx-client/commit/bcd47348ee11e32f4c12e66c00942cdbb6297727))
* **deps:** update pypa/gh-action-pypi-publish digest to daa8997 ([31a832c](https://github.com/muhlba91/onyx-client/commit/31a832c1bf3f536e34ea3aebdb068427e1c26f57))
* **deps:** update pypa/gh-action-pypi-publish digest to db8f07d ([ae5f25f](https://github.com/muhlba91/onyx-client/commit/ae5f25f55da55d87d6e9dfc2d6310e517feff7f2))
* **deps:** update pypa/gh-action-pypi-publish digest to e1dad8a ([1fc18ef](https://github.com/muhlba91/onyx-client/commit/1fc18ef1ee6799b10974c637477e530328e25640))
* **deps:** update step-security/harden-runner action to v2.10.3 ([3f8015e](https://github.com/muhlba91/onyx-client/commit/3f8015e64bb8e317ca386d7f2f2ef6f7a6a0765a))
* **deps:** update step-security/harden-runner action to v2.10.4 ([c9e049f](https://github.com/muhlba91/onyx-client/commit/c9e049fa7b40acc506bd859955c4d4ef95eb56ce))
* **deps:** update step-security/harden-runner action to v2.11.0 ([61783ce](https://github.com/muhlba91/onyx-client/commit/61783ce890d9b904ab5a9f85d44d5cdcae5eaa62))
* **deps:** update step-security/harden-runner action to v2.11.1 ([bcfe8a2](https://github.com/muhlba91/onyx-client/commit/bcfe8a2870e85b45f0f40c68bf46f7932808f1bd))

## [9.2.0](https://github.com/muhlba91/onyx-client/compare/v9.1.1...v9.2.0) (2024-12-07)


### Features

* update to include python 3.13 ([c27de4a](https://github.com/muhlba91/onyx-client/commit/c27de4a304b95334f03a4348eab8c6d908f4b047))


### Miscellaneous Chores

* **deps:** update dependency aiohttp to v3.11.10 ([6123eb3](https://github.com/muhlba91/onyx-client/commit/6123eb3c18f946833799c8063f421d94680a084c))
* **deps:** update dependency aiohttp to v3.11.9 ([875db99](https://github.com/muhlba91/onyx-client/commit/875db99b832b3f15478119e6b0dcbea67a68732e))
* **deps:** update dependency coverage to v7.6.9 ([caffb41](https://github.com/muhlba91/onyx-client/commit/caffb41a4576ceb2cbbfe4216bc2244e7f053040))
* **deps:** update dependency pytest to v8.3.4 ([04e48de](https://github.com/muhlba91/onyx-client/commit/04e48de8d7f1dedb516d661560f368dae6e7e32f))
* **deps:** update dependency ruff to v0.8.2 ([ee3408c](https://github.com/muhlba91/onyx-client/commit/ee3408ce4512b3c9280d61382b1a432de918852d))
* **deps:** update github/codeql-action action to v3.27.6 ([951c176](https://github.com/muhlba91/onyx-client/commit/951c1762a8fb32ce244e63a541010b40fd342f6a))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.2 ([7d8e94b](https://github.com/muhlba91/onyx-client/commit/7d8e94ba1f9051122874bdb9504465e8d5d5ee4b))
* **deps:** update pypa/gh-action-pypi-publish digest to a536fa9 ([f70e72a](https://github.com/muhlba91/onyx-client/commit/f70e72a8ddf1008c577a5aab88378502a13be44c))
* **deps:** update pypa/gh-action-pypi-publish digest to cbd6d01 ([83fe816](https://github.com/muhlba91/onyx-client/commit/83fe81639a715aa878e8d24d26b845ee95001408))
* **deps:** update pypa/gh-action-pypi-publish digest to e7723a4 ([25c6d5d](https://github.com/muhlba91/onyx-client/commit/25c6d5d6b52b87519afc8fdb606fdc57fce79154))
* **deps:** update pypa/gh-action-pypi-publish digest to f371c3d ([f216bc7](https://github.com/muhlba91/onyx-client/commit/f216bc795e5d799eb5a0d7da69fa344c482a789d))

## [9.1.1](https://github.com/muhlba91/onyx-client/compare/v9.1.0...v9.1.1) (2024-11-29)


### Bug Fixes

* add more tests for events ([5a0f32e](https://github.com/muhlba91/onyx-client/commit/5a0f32e332cd3447313d985624dc74970fe49326))
* **ci:** add scopes to conform ([2aa518f](https://github.com/muhlba91/onyx-client/commit/2aa518f3267550dc423db481eb2ecdfb634c48ba))

## [9.1.0](https://github.com/muhlba91/onyx-client/compare/v9.0.0...v9.1.0) (2024-11-29)


### Features

* support new api ([04aef51](https://github.com/muhlba91/onyx-client/commit/04aef51f118b612b0acb77faf02b95a3f5612d04))


### Miscellaneous Chores

* **ci:** update renovate config ([d9a1ae1](https://github.com/muhlba91/onyx-client/commit/d9a1ae1e8183d0990f960d193000bac9876385fb))
* **ci:** update renovate config ([f76f563](https://github.com/muhlba91/onyx-client/commit/f76f563bdf018bf71b48f2601932f2deb23ad211))
* **deps:** update abatilo/actions-poetry action to v3.0.1 ([53415f5](https://github.com/muhlba91/onyx-client/commit/53415f5ba4730c196a4b60ec11414b0b464200c1))
* **deps:** update actions/checkout action to v4.2.2 ([176d955](https://github.com/muhlba91/onyx-client/commit/176d9555ecbfbd92e81969b4f9178f67b15076ba))
* **deps:** update actions/dependency-review-action action to v4.4.0 ([4d5b121](https://github.com/muhlba91/onyx-client/commit/4d5b121f8a1849d08e448f8fefe5826cb059b8ec))
* **deps:** update actions/dependency-review-action action to v4.5.0 ([eeff7b8](https://github.com/muhlba91/onyx-client/commit/eeff7b8ddc0476d25623a496fbe332529fc7a5a6))
* **deps:** update actions/setup-python action to v5.3.0 ([c8d9e60](https://github.com/muhlba91/onyx-client/commit/c8d9e600e6234160ae9aa7529a5dbee7c9bd73d4))
* **deps:** update coverallsapp/github-action action to v2.3.4 ([00bc3cc](https://github.com/muhlba91/onyx-client/commit/00bc3cc70e4a703c07a9bb2f3b0a7c69b25a63aa))
* **deps:** update dependency aiohttp to v3.10.0 ([dd32ed1](https://github.com/muhlba91/onyx-client/commit/dd32ed16d60c72152679123426832444c2092f9e))
* **deps:** update dependency aiohttp to v3.10.1 ([662ddaa](https://github.com/muhlba91/onyx-client/commit/662ddaa5858c069729550badde122f23afbb5c47))
* **deps:** update dependency aiohttp to v3.10.10 ([ceca932](https://github.com/muhlba91/onyx-client/commit/ceca9329c0925bccc2827e829400736038dfaeff))
* **deps:** update dependency aiohttp to v3.10.2 ([38b830d](https://github.com/muhlba91/onyx-client/commit/38b830d6069f7d1efab3123dc307a9e8f488c76e))
* **deps:** update dependency aiohttp to v3.10.3 ([b0f1790](https://github.com/muhlba91/onyx-client/commit/b0f17909188c3b14a812dfc5c0a322e88880f1dd))
* **deps:** update dependency aiohttp to v3.10.4 ([7e5d37c](https://github.com/muhlba91/onyx-client/commit/7e5d37c0e1cb65b497146b6cfbd12f6cf1e38a3b))
* **deps:** update dependency aiohttp to v3.10.5 ([dfe7a41](https://github.com/muhlba91/onyx-client/commit/dfe7a417cfb4c09fb61c4cf1a3a4afe4f19c0339))
* **deps:** update dependency aiohttp to v3.10.6 ([063dee9](https://github.com/muhlba91/onyx-client/commit/063dee97cd7d373d52d693e231701b6956507659))
* **deps:** update dependency aiohttp to v3.10.7 ([add893d](https://github.com/muhlba91/onyx-client/commit/add893df06e4f9332384d1523076ff3eae797612))
* **deps:** update dependency aiohttp to v3.10.8 ([c782f91](https://github.com/muhlba91/onyx-client/commit/c782f913ee61432519c4d1a4c725eb113e75c7c1))
* **deps:** update dependency aiohttp to v3.10.9 ([471f5b7](https://github.com/muhlba91/onyx-client/commit/471f5b77c371e9938dd5f84d7b422df55e66c8a4))
* **deps:** update dependency aiohttp to v3.11.0 ([ddc6846](https://github.com/muhlba91/onyx-client/commit/ddc684676cc8a6c44e7d5c4043cfc58a24cab747))
* **deps:** update dependency aiohttp to v3.11.1 ([186b320](https://github.com/muhlba91/onyx-client/commit/186b320eefc173c61f991a5798b45404beb31968))
* **deps:** update dependency aiohttp to v3.11.2 ([29091c4](https://github.com/muhlba91/onyx-client/commit/29091c4549578c9548307f38beeed892a9eaf914))
* **deps:** update dependency aiohttp to v3.11.3 ([f814252](https://github.com/muhlba91/onyx-client/commit/f814252ef14f280ee648c067748ef882e46cc74c))
* **deps:** update dependency aiohttp to v3.11.4 ([ead70e9](https://github.com/muhlba91/onyx-client/commit/ead70e93daacf2c47becbc3c5b593d5995dbf611))
* **deps:** update dependency aiohttp to v3.11.5 ([be1e838](https://github.com/muhlba91/onyx-client/commit/be1e8383c92862969bf3826bf99e073efd00656a))
* **deps:** update dependency aiohttp to v3.11.6 ([3b0ac14](https://github.com/muhlba91/onyx-client/commit/3b0ac144cf57baefb7ff31c58c774d584606a4d8))
* **deps:** update dependency aiohttp to v3.11.7 ([4144f20](https://github.com/muhlba91/onyx-client/commit/4144f2022b98f27b232c9ceaac727ea941c44310))
* **deps:** update dependency aiohttp to v3.11.8 ([1f7ca24](https://github.com/muhlba91/onyx-client/commit/1f7ca24007beba079d78cb2570a981bfbc702b02))
* **deps:** update dependency aiohttp to v3.9.4 ([e223824](https://github.com/muhlba91/onyx-client/commit/e22382410d1cdff0f50acb09398634eef3918803))
* **deps:** update dependency aiohttp to v3.9.5 ([eb97976](https://github.com/muhlba91/onyx-client/commit/eb979762d78377658cf5488656d4cd54e22c8de4))
* **deps:** update dependency aioresponses to v0.7.7 ([e0cfdd7](https://github.com/muhlba91/onyx-client/commit/e0cfdd7bff1646c0f267127e8456f3d1095b9e1c))
* **deps:** update dependency coverage to v7.4.2 ([55b7c66](https://github.com/muhlba91/onyx-client/commit/55b7c668d77a152ba72fbddf743b14bd0ba5ed90))
* **deps:** update dependency coverage to v7.4.3 ([301cf89](https://github.com/muhlba91/onyx-client/commit/301cf896b23975e550b3d044f8d6e89b69151331))
* **deps:** update dependency coverage to v7.4.4 ([5bb9ba7](https://github.com/muhlba91/onyx-client/commit/5bb9ba7a4265d9db86c16e0113d482f302c464b3))
* **deps:** update dependency coverage to v7.5.0 ([fa3d5f8](https://github.com/muhlba91/onyx-client/commit/fa3d5f8c9c146d6b8e262c633cf3475af58bb91c))
* **deps:** update dependency coverage to v7.5.1 ([11325ee](https://github.com/muhlba91/onyx-client/commit/11325ee8a586cc16e25fc8d7a1baf401d66d5b49))
* **deps:** update dependency coverage to v7.5.2 ([a8c4961](https://github.com/muhlba91/onyx-client/commit/a8c4961c7a3edc065a23d3b7b82845a01af27415))
* **deps:** update dependency coverage to v7.5.3 ([6ebd4af](https://github.com/muhlba91/onyx-client/commit/6ebd4afe8d5d4bb000afe028db667353fbe406d9))
* **deps:** update dependency coverage to v7.5.4 ([61bf51a](https://github.com/muhlba91/onyx-client/commit/61bf51a8bbf1e5de270b5e8ce73a4726246755d9))
* **deps:** update dependency coverage to v7.6.0 ([c130924](https://github.com/muhlba91/onyx-client/commit/c1309240e6b66ef12332c344acabdd0da03cac24))
* **deps:** update dependency coverage to v7.6.1 ([9464424](https://github.com/muhlba91/onyx-client/commit/946442403bd4d2eaa0a73e28bee8e6a7c060dbac))
* **deps:** update dependency coverage to v7.6.2 ([ef4286f](https://github.com/muhlba91/onyx-client/commit/ef4286fc8ab959269e787646110098e00bb10658))
* **deps:** update dependency coverage to v7.6.3 ([4d1e4a3](https://github.com/muhlba91/onyx-client/commit/4d1e4a38ebdbd4d298e82a2adfe54bf127d602af))
* **deps:** update dependency coverage to v7.6.4 ([2730352](https://github.com/muhlba91/onyx-client/commit/2730352dc63afdf32a06566e717f2537edfbb829))
* **deps:** update dependency coverage to v7.6.5 ([eefb190](https://github.com/muhlba91/onyx-client/commit/eefb190265cb027cea5bf9578c85eb6d6ed003f5))
* **deps:** update dependency coverage to v7.6.7 ([4d98d42](https://github.com/muhlba91/onyx-client/commit/4d98d42c7b40b48638eba30de2dab5545fa3f03a))
* **deps:** update dependency coverage to v7.6.8 ([b00749b](https://github.com/muhlba91/onyx-client/commit/b00749ba400b273ec182e4f36075ec236f24bd71))
* **deps:** update dependency pre-commit to v3.6.2 ([9fe44b7](https://github.com/muhlba91/onyx-client/commit/9fe44b7df419679f5a17b9f44124fbce60eed1a8))
* **deps:** update dependency pre-commit to v3.7.0 ([e7bda03](https://github.com/muhlba91/onyx-client/commit/e7bda034272bea1123f1faeee9f685e3953c2a46))
* **deps:** update dependency pre-commit to v3.7.1 ([90b7b64](https://github.com/muhlba91/onyx-client/commit/90b7b64735f3b72e312da2d797e0befa564826e2))
* **deps:** update dependency pre-commit to v3.8.0 ([5624e61](https://github.com/muhlba91/onyx-client/commit/5624e6156a8856cafd3e9ae36f235d163e38fbac))
* **deps:** update dependency pre-commit to v4 ([a375824](https://github.com/muhlba91/onyx-client/commit/a3758248c15ae6ef815456ad0a0cbcf0a86bbcec))
* **deps:** update dependency pre-commit to v4.0.1 ([2f285f5](https://github.com/muhlba91/onyx-client/commit/2f285f53f8e13c54cebe521c07aa9716312b5910))
* **deps:** update dependency pytest to v8.0.1 ([2cec6d2](https://github.com/muhlba91/onyx-client/commit/2cec6d2c785444db9d56ca9ddc87fbfc7d6676b8))
* **deps:** update dependency pytest to v8.0.2 ([5a62d13](https://github.com/muhlba91/onyx-client/commit/5a62d13af9d962c05fbef5555df24d07b0bc1157))
* **deps:** update dependency pytest to v8.1.0 ([93c8038](https://github.com/muhlba91/onyx-client/commit/93c8038ec3afdcc25729d6376605cf4b50d61043))
* **deps:** update dependency pytest to v8.1.1 ([55f289c](https://github.com/muhlba91/onyx-client/commit/55f289c19ee3f1572faa1b4c573e26f66d334c00))
* **deps:** update dependency pytest to v8.1.2 ([5e06f6d](https://github.com/muhlba91/onyx-client/commit/5e06f6da6519c75243e7fe32cb5d1642fa422ade))
* **deps:** update dependency pytest to v8.2.0 ([241b46b](https://github.com/muhlba91/onyx-client/commit/241b46bd7f4a45830c82acacd387c0241a8f3216))
* **deps:** update dependency pytest to v8.2.1 ([5c80892](https://github.com/muhlba91/onyx-client/commit/5c80892c2ea9815c431e202e9000607ce66dad3b))
* **deps:** update dependency pytest to v8.2.2 ([e49a090](https://github.com/muhlba91/onyx-client/commit/e49a090f5d4c73ccde119cdda765bd87bb8d365c))
* **deps:** update dependency pytest to v8.3.1 ([d68549c](https://github.com/muhlba91/onyx-client/commit/d68549cb83c564804674c5d335cc125a27e11fce))
* **deps:** update dependency pytest to v8.3.2 ([2e47f4a](https://github.com/muhlba91/onyx-client/commit/2e47f4ace620fcfb301700a49656812177be88fb))
* **deps:** update dependency pytest to v8.3.3 ([91639c2](https://github.com/muhlba91/onyx-client/commit/91639c2665da89ce40645690ec6d815c1db7ab38))
* **deps:** update dependency pytest-asyncio to ^0.24.0 ([538cb4f](https://github.com/muhlba91/onyx-client/commit/538cb4f1bf60c8f0d7bdf1d00dd0035ad5280282))
* **deps:** update dependency pytest-asyncio to v0.23.6 ([7006820](https://github.com/muhlba91/onyx-client/commit/7006820a8f9d53eb1b01edfbbadbf3e9a0bf1f9d))
* **deps:** update dependency pytest-asyncio to v0.23.7 ([1c27d48](https://github.com/muhlba91/onyx-client/commit/1c27d481340bca82a4ddf3e7fae855008f10dc49))
* **deps:** update dependency pytest-asyncio to v0.23.8 ([36befcc](https://github.com/muhlba91/onyx-client/commit/36befccad72beecabe6515759c0e0bc9d4047e74))
* **deps:** update dependency pytest-cov to v5 ([0a81db8](https://github.com/muhlba91/onyx-client/commit/0a81db833f52ee76a2613c9feb76733505b121c4))
* **deps:** update dependency pytest-cov to v6 ([2104461](https://github.com/muhlba91/onyx-client/commit/2104461c149a68852eb240e7f569a21071a5ae8f))
* **deps:** update dependency ruff to ^0.3.0 ([274899b](https://github.com/muhlba91/onyx-client/commit/274899bf54123b29a8c8c07e84a75788984831bf))
* **deps:** update dependency ruff to ^0.4.0 ([e672f11](https://github.com/muhlba91/onyx-client/commit/e672f119b3f06fb9ebbb61db298f40390f2cf7f0))
* **deps:** update dependency ruff to ^0.5.0 ([922900c](https://github.com/muhlba91/onyx-client/commit/922900c42af974f6b22123819d80202409e41876))
* **deps:** update dependency ruff to ^0.6.0 ([c88163d](https://github.com/muhlba91/onyx-client/commit/c88163dc591730afdd9a3a247c9180c41500f353))
* **deps:** update dependency ruff to ^0.7.0 ([529a097](https://github.com/muhlba91/onyx-client/commit/529a0977628bf8ea1a05d021209c65936e4e9dd3))
* **deps:** update dependency ruff to ^0.8.0 ([2324438](https://github.com/muhlba91/onyx-client/commit/23244380aa332e6280d78b373c2992e044e9abd9))
* **deps:** update dependency ruff to v0.2.2 ([460bec9](https://github.com/muhlba91/onyx-client/commit/460bec916b1058058a89ac0d3efc8441193635c9))
* **deps:** update dependency ruff to v0.3.1 ([f68e7e0](https://github.com/muhlba91/onyx-client/commit/f68e7e076025c990c3619c4efb153e21826cfa46))
* **deps:** update dependency ruff to v0.3.2 ([7b9de16](https://github.com/muhlba91/onyx-client/commit/7b9de16120631581abb0a2107a331ca6e029474c))
* **deps:** update dependency ruff to v0.3.3 ([a068d5e](https://github.com/muhlba91/onyx-client/commit/a068d5ed786124b93fb6f9bafcd8bbdd6f84597d))
* **deps:** update dependency ruff to v0.3.4 ([be5b1ff](https://github.com/muhlba91/onyx-client/commit/be5b1fffaf123ea61dfd7a0345f889382601a7e4))
* **deps:** update dependency ruff to v0.3.5 ([facf977](https://github.com/muhlba91/onyx-client/commit/facf977f5cede62e47873b06889ffbbc74dd17b4))
* **deps:** update dependency ruff to v0.3.6 ([08c6877](https://github.com/muhlba91/onyx-client/commit/08c68772f14751a985d0a6f5ce3d4c99f72a4581))
* **deps:** update dependency ruff to v0.3.7 ([6a41642](https://github.com/muhlba91/onyx-client/commit/6a4164204e6f4c8eb24d01833ffc95c02b49e132))
* **deps:** update dependency ruff to v0.4.1 ([5f21f63](https://github.com/muhlba91/onyx-client/commit/5f21f6339a0b2160db822afe3d3420aebc9d58af))
* **deps:** update dependency ruff to v0.4.10 ([ea57c47](https://github.com/muhlba91/onyx-client/commit/ea57c47c9975feda37c428786ccfc775582ffe12))
* **deps:** update dependency ruff to v0.4.2 ([17d7f6d](https://github.com/muhlba91/onyx-client/commit/17d7f6d777b651ccf67ee66b8eafa7721e359de2))
* **deps:** update dependency ruff to v0.4.3 ([6cdb067](https://github.com/muhlba91/onyx-client/commit/6cdb067c6863da7c6dd8f015826184f2fc2a5101))
* **deps:** update dependency ruff to v0.4.4 ([a0671e1](https://github.com/muhlba91/onyx-client/commit/a0671e19d3440021405d8de56fa74a8d9161f975))
* **deps:** update dependency ruff to v0.4.5 ([ad6fe48](https://github.com/muhlba91/onyx-client/commit/ad6fe48ff36c5184c2e7dc595519b809990800f1))
* **deps:** update dependency ruff to v0.4.6 ([767831d](https://github.com/muhlba91/onyx-client/commit/767831d1baf2fa1d47f75a5d2f5717afb2787957))
* **deps:** update dependency ruff to v0.4.7 ([48a1b14](https://github.com/muhlba91/onyx-client/commit/48a1b1444ec9d22edfa62d4df4ce2d9bf28f851c))
* **deps:** update dependency ruff to v0.4.8 ([8b5d552](https://github.com/muhlba91/onyx-client/commit/8b5d552b150ec14b56e827230958c72fde85f72d))
* **deps:** update dependency ruff to v0.4.9 ([cb02e8f](https://github.com/muhlba91/onyx-client/commit/cb02e8f878766b55ee96f28aff7881b46c576412))
* **deps:** update dependency ruff to v0.5.1 ([9945ca7](https://github.com/muhlba91/onyx-client/commit/9945ca79687b2347525247b85f8efd0cee769f27))
* **deps:** update dependency ruff to v0.5.2 ([7db5dbf](https://github.com/muhlba91/onyx-client/commit/7db5dbfeea79e94094c688ba0ffdfb4ca8e54e4a))
* **deps:** update dependency ruff to v0.5.3 ([bcfd7be](https://github.com/muhlba91/onyx-client/commit/bcfd7be4f9dbcbc18efff1b5bec2f7490f397059))
* **deps:** update dependency ruff to v0.5.4 ([c9368e1](https://github.com/muhlba91/onyx-client/commit/c9368e10c33bf57f3c981ae53ff5f0e587371f1f))
* **deps:** update dependency ruff to v0.5.5 ([75b59bc](https://github.com/muhlba91/onyx-client/commit/75b59bc506cf2f20ea98a48ee8011a9592ee835f))
* **deps:** update dependency ruff to v0.5.6 ([58ceff5](https://github.com/muhlba91/onyx-client/commit/58ceff548bec4b726e3127f50b426d2dc1aac1bd))
* **deps:** update dependency ruff to v0.5.7 ([34bcb60](https://github.com/muhlba91/onyx-client/commit/34bcb60e33b45d09acb18aa4ddce9fcbc2a15263))
* **deps:** update dependency ruff to v0.6.1 ([10c7af4](https://github.com/muhlba91/onyx-client/commit/10c7af4920f5b412a4f99a1aa038a743871c9e36))
* **deps:** update dependency ruff to v0.6.2 ([3e8ec98](https://github.com/muhlba91/onyx-client/commit/3e8ec98238769cde06d8fd027cfb681d5927cc3b))
* **deps:** update dependency ruff to v0.6.3 ([6e9bf94](https://github.com/muhlba91/onyx-client/commit/6e9bf94a84f378a41118ce2d476b3bbd23051500))
* **deps:** update dependency ruff to v0.6.4 ([74e99db](https://github.com/muhlba91/onyx-client/commit/74e99dbac935e88771a802f625b25a86818f609d))
* **deps:** update dependency ruff to v0.6.5 ([f8ed1bb](https://github.com/muhlba91/onyx-client/commit/f8ed1bbf3fb1e363d5154a187edeecb0719fd941))
* **deps:** update dependency ruff to v0.6.6 ([c456241](https://github.com/muhlba91/onyx-client/commit/c456241142eeb7a3fe6296ecad0379d382a933cb))
* **deps:** update dependency ruff to v0.6.7 ([d98bb2a](https://github.com/muhlba91/onyx-client/commit/d98bb2aae33a282b776390150146126fec08df36))
* **deps:** update dependency ruff to v0.6.8 ([8a6f019](https://github.com/muhlba91/onyx-client/commit/8a6f019e8e5b6b629021ca4b2b089539acc34665))
* **deps:** update dependency ruff to v0.6.9 ([59932b4](https://github.com/muhlba91/onyx-client/commit/59932b4d4599229f7f6de90dfbb7e753dfcd5b7b))
* **deps:** update dependency ruff to v0.7.1 ([8dbc276](https://github.com/muhlba91/onyx-client/commit/8dbc276e3100b493902d4cd9a968392ea8d4d5d8))
* **deps:** update dependency ruff to v0.7.2 ([490713b](https://github.com/muhlba91/onyx-client/commit/490713b3f23bf43d7943525c3a1a7a26ee0a654e))
* **deps:** update dependency ruff to v0.7.3 ([0787860](https://github.com/muhlba91/onyx-client/commit/0787860b8cb18fdfd91776ff5cc1f26787ce66bd))
* **deps:** update dependency ruff to v0.7.4 ([abd8f6c](https://github.com/muhlba91/onyx-client/commit/abd8f6c51d343ba66a5f80c59079f68dad5aae46))
* **deps:** update dependency ruff to v0.8.1 ([fdbb3a9](https://github.com/muhlba91/onyx-client/commit/fdbb3a9f7eaf73c69d07f81297b5be6726827209))
* **deps:** update github/codeql-action action to v3.27.1 ([339c245](https://github.com/muhlba91/onyx-client/commit/339c2457c6ded415b9c5cfcea000725e6a8cf736))
* **deps:** update github/codeql-action action to v3.27.2 ([86f2dbe](https://github.com/muhlba91/onyx-client/commit/86f2dbe6c53e66723088ec3fef000825add1ae55))
* **deps:** update github/codeql-action action to v3.27.3 ([3f83edc](https://github.com/muhlba91/onyx-client/commit/3f83edca9db8be1abf19540c4cefcf6b7d8fdd0e))
* **deps:** update github/codeql-action action to v3.27.4 ([55e017c](https://github.com/muhlba91/onyx-client/commit/55e017c611f3868c65630cfc20c9fba665cf60f7))
* **deps:** update github/codeql-action action to v3.27.5 ([db35776](https://github.com/muhlba91/onyx-client/commit/db35776d59e233b765111ef0a322f933109384ff))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.7.2 ([55fe796](https://github.com/muhlba91/onyx-client/commit/55fe796c087d25149549c379cfc39906a8113b1a))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.7.3 ([388fd1c](https://github.com/muhlba91/onyx-client/commit/388fd1cdc09c8f3d9e55e4601da209746ceebea8))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.7.4 ([a8580ba](https://github.com/muhlba91/onyx-client/commit/a8580baf8c905d4596d2d55b43ea72b614dd25df))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.0 ([b2f44ca](https://github.com/muhlba91/onyx-client/commit/b2f44ca500efc71bbb352c892c7cc30d8aa1a3c8))
* **deps:** update pre-commit hook astral-sh/ruff-pre-commit to v0.8.1 ([ce1beee](https://github.com/muhlba91/onyx-client/commit/ce1beee491c161c0637469118fde25032aabc179))
* **deps:** update pypa/gh-action-pypi-publish digest to 0d02f37 ([d174ea9](https://github.com/muhlba91/onyx-client/commit/d174ea9db7e5a7ea76895d819f8ed57aac00d293))
* **deps:** update pypa/gh-action-pypi-publish digest to 15c56db ([3ce129b](https://github.com/muhlba91/onyx-client/commit/3ce129bdc5481213e5df17b05086fd3dc941d8da))
* **deps:** update pypa/gh-action-pypi-publish digest to 218af42 ([ed356d6](https://github.com/muhlba91/onyx-client/commit/ed356d6f6d751b311d89179fc45fde8140617f4e))
* **deps:** update pypa/gh-action-pypi-publish digest to 61da13d ([8200a68](https://github.com/muhlba91/onyx-client/commit/8200a687676a0fe841a45bc56bb85e53dc81a873))
* **deps:** update pypa/gh-action-pypi-publish digest to 93e8795 ([19a9225](https://github.com/muhlba91/onyx-client/commit/19a9225ab1729a219c35e348964b0b181f0c45f3))
* **deps:** update pypa/gh-action-pypi-publish digest to a8b73a6 ([fce23da](https://github.com/muhlba91/onyx-client/commit/fce23da4a305f406e0002c008882fbd5041cfb08))
* **deps:** update pypa/gh-action-pypi-publish digest to fb13cb3 ([3c6e302](https://github.com/muhlba91/onyx-client/commit/3c6e302abe817b0c00391c0ba321a59e4226cf6c))
* **deps:** update step-security/harden-runner action to v2.10.2 ([7119a81](https://github.com/muhlba91/onyx-client/commit/7119a815662bc30b26a806024c0b313a0795435e))
* fix minor scorecard issues ([7645d0e](https://github.com/muhlba91/onyx-client/commit/7645d0e16ba0df2f3c71146979eb9ffd89651bdc))
* introduce repository and project security scanning ([9295516](https://github.com/muhlba91/onyx-client/commit/9295516033616d36a20d5adcf6c730de446c6c12))

## [9.0.0](https://github.com/muhlba91/onyx-client/compare/v8.3.4...v9.0.0) (2024-02-14)


### ⚠ BREAKING CHANGES

* set the minimum python version 3.12

### Features

* update python to 3.12 ([aeaf3be](https://github.com/muhlba91/onyx-client/commit/aeaf3bece13d5436222c4c919c54a64aba567123))


### Bug Fixes

* **ci:** remove snyk ([efb5a03](https://github.com/muhlba91/onyx-client/commit/efb5a038304a18a879bb7ee97ea61258d02066b7))


### Miscellaneous Chores

* **deps:** update abatilo/actions-poetry action to v3 ([b94509e](https://github.com/muhlba91/onyx-client/commit/b94509ef68aec858265dcdd9bb53ad44c341fb22))
* **deps:** update dependencies ([df30a2b](https://github.com/muhlba91/onyx-client/commit/df30a2b9bb57b4c7a950c6dd019a7e891ec4b8bf))
* **deps:** update dependency aiohttp to v3.9.2 ([7e980af](https://github.com/muhlba91/onyx-client/commit/7e980af3a6206a07b81fcacc870a62d62f31cb0e))
* **deps:** update dependency aiohttp to v3.9.3 ([6e0e38b](https://github.com/muhlba91/onyx-client/commit/6e0e38bfcf8c783fa6212d2bf7b0160a72b3472d))
* **deps:** update dependency coverage to v7.3.4 ([dd81b56](https://github.com/muhlba91/onyx-client/commit/dd81b5694c6780186dbaddee29dd4279c184d0ce))
* **deps:** update dependency coverage to v7.4.0 ([dc17c57](https://github.com/muhlba91/onyx-client/commit/dc17c57c04b66552e43f1fde5e3fcc85093d63b0))
* **deps:** update dependency coverage to v7.4.1 ([53ce856](https://github.com/muhlba91/onyx-client/commit/53ce8563b304e14490d6f078829cd4f46cf7ce78))
* **deps:** update dependency pre-commit to v3.6.1 ([cb33b42](https://github.com/muhlba91/onyx-client/commit/cb33b421edd2ac5a703f6f08d35ab69994009f00))
* **deps:** update dependency pytest to v7.4.4 ([7b9d028](https://github.com/muhlba91/onyx-client/commit/7b9d028eec520e92a67e90ba853ae406be6d765f))
* **deps:** update dependency pytest to v8 ([b2cdb42](https://github.com/muhlba91/onyx-client/commit/b2cdb42f093edac1ec926b6921a423fe32591cca))
* **deps:** update dependency pytest-asyncio to v0.23.3 ([ae36715](https://github.com/muhlba91/onyx-client/commit/ae36715974a70bb68aed816b14b2e8c0d36b59f1))
* **deps:** update dependency pytest-asyncio to v0.23.4 ([a48a652](https://github.com/muhlba91/onyx-client/commit/a48a6525dbbaf197ca92890324a3d3857bdc1e97))
* **deps:** update dependency pytest-asyncio to v0.23.5 ([0e93524](https://github.com/muhlba91/onyx-client/commit/0e935249fca4ee026eb0f6676ec67ffbdaf3d591))
* **deps:** update dependency ruff to ^0.2.0 ([c3004df](https://github.com/muhlba91/onyx-client/commit/c3004df7d47027a5387845b0d054cc2669169539))
* **deps:** update dependency ruff to v0.1.11 ([4ad5836](https://github.com/muhlba91/onyx-client/commit/4ad5836c453fa3e51304c66d2f29b8eed39ce32a))
* **deps:** update dependency ruff to v0.1.13 ([67a4123](https://github.com/muhlba91/onyx-client/commit/67a4123beac8c9ca53fd1971cb2b8430e0354fcb))
* **deps:** update dependency ruff to v0.1.14 ([031792e](https://github.com/muhlba91/onyx-client/commit/031792ee8be5f534d7a6e1e28175f223443b7590))
* **deps:** update dependency ruff to v0.1.15 ([2f7e01c](https://github.com/muhlba91/onyx-client/commit/2f7e01c5c23dcdb5a82a49bddd4ce59d456bf051))
* **deps:** update dependency ruff to v0.1.9 ([7db8f6e](https://github.com/muhlba91/onyx-client/commit/7db8f6e4a3e02745ed78e76e717ebb39d7f80312))
* **deps:** update dependency ruff to v0.2.1 ([e34cc92](https://github.com/muhlba91/onyx-client/commit/e34cc92c33221651d5c68f77fc9514b456c44ece))

## [8.3.4](https://github.com/muhlba91/onyx-client/compare/v8.3.3...v8.3.4) (2023-12-19)


### Bug Fixes

* fix code exchange ([7f87813](https://github.com/muhlba91/onyx-client/commit/7f87813bb4eb2615f1ffddae97a88f2334bceb89))

## [8.3.3](https://github.com/muhlba91/onyx-client/compare/v8.3.2...v8.3.3) (2023-12-15)


### Bug Fixes

* fix numeric value initialization defaults ([5ac467e](https://github.com/muhlba91/onyx-client/commit/5ac467ebf58ebdcb5e47cc8402f14c0639375d9d))

## [8.3.2](https://github.com/muhlba91/onyx-client/compare/v8.3.1...v8.3.2) (2023-12-14)


### Bug Fixes

* hard update animations ([63b341e](https://github.com/muhlba91/onyx-client/commit/63b341e4dc885437310aa8844be851d073cc1d29))

## [8.3.1](https://github.com/muhlba91/onyx-client/compare/v8.3.0...v8.3.1) (2023-12-14)


### Bug Fixes

* fix exception when targets are none ([ae8517a](https://github.com/muhlba91/onyx-client/commit/ae8517a96b3d57b2fc4d8d0a1e5b6b321c283978))

## [8.3.0](https://github.com/muhlba91/onyx-client/compare/v8.2.0...v8.3.0) (2023-12-14)


### Features

* perform deep merging of updates ([e560027](https://github.com/muhlba91/onyx-client/commit/e560027a892a48c51bb96ce505508443fc089cbe))


### Bug Fixes

* add typings to update_with methods ([4dd841c](https://github.com/muhlba91/onyx-client/commit/4dd841c3d0c3ad6c71761408b453863601675c0e))


### Miscellaneous Chores

* **deps:** update dependency coverage to v7.3.3 ([c0c9b81](https://github.com/muhlba91/onyx-client/commit/c0c9b81cb206ca181c9565892f5b36829464b365))
* **deps:** update dependency ruff to v0.1.8 ([87af727](https://github.com/muhlba91/onyx-client/commit/87af727d20a941789d8d3d8cb34a64248ee2a607))
* **deps:** update github/codeql-action action to v3 ([0e733bb](https://github.com/muhlba91/onyx-client/commit/0e733bbbad87a27b576ff304accd45740a459a3a))

## [8.2.0](https://github.com/muhlba91/onyx-client/compare/v8.1.3...v8.2.0) (2023-12-12)


### Features

* allow passing in an event loop for background tasks ([570d095](https://github.com/muhlba91/onyx-client/commit/570d09597e435061d5e8844c67f0f5f53d36990a))

## [8.1.3](https://github.com/muhlba91/onyx-client/compare/v8.1.2...v8.1.3) (2023-12-12)


### Bug Fixes

* add __str__ method to all devices ([8e71a57](https://github.com/muhlba91/onyx-client/commit/8e71a57fb78c84abf2a4e24396a35bf1989e309d))

## [8.1.2](https://github.com/muhlba91/onyx-client/compare/v8.1.1...v8.1.2) (2023-12-12)


### Bug Fixes

* add test case for dimmable light animation ([22eb648](https://github.com/muhlba91/onyx-client/commit/22eb6480e7c77241eaffc2078ce558894bab5b18))
* fix dimmable light test ([0d45376](https://github.com/muhlba91/onyx-client/commit/0d45376a148c248728f5e7044510b8203842fb54))


### Miscellaneous Chores

* add __str__ method to device ([6498e94](https://github.com/muhlba91/onyx-client/commit/6498e94bac9b80d09c2f5b3ba018a9091077be83))
* add __str__ methods to data ([ea689ae](https://github.com/muhlba91/onyx-client/commit/ea689ae436448d2d240b7092d79865c4c4cbd0df))

## [8.1.1](https://github.com/muhlba91/onyx-client/compare/v8.1.0...v8.1.1) (2023-12-11)


### Bug Fixes

* reduce backoff time for reconnects ([3166824](https://github.com/muhlba91/onyx-client/commit/3166824af53e3077d9fb7566b54b52d6b52db7ab))

## [8.1.0](https://github.com/muhlba91/onyx-client/compare/v8.0.2...v8.1.0) (2023-12-11)


### Features

* replace linters with ruff ([36bea9d](https://github.com/muhlba91/onyx-client/commit/36bea9d83020c63af1c6713984c13430b6406da8))


### Bug Fixes

* add dimmable light mapping ([bd85d11](https://github.com/muhlba91/onyx-client/commit/bd85d11091049d5a1dbf1c2d180a329fe1dd5e1e))
* add tests for pergola and awning ([d9fb32c](https://github.com/muhlba91/onyx-client/commit/d9fb32cf6c9f65f57a4028375559d90933b45331))


### Miscellaneous Chores

* **ci:** adopt release please for v4 ([d14c22e](https://github.com/muhlba91/onyx-client/commit/d14c22e39ba3156db7d29b6432689b6c86c9c557))
* **ci:** update poetry version ([271c1da](https://github.com/muhlba91/onyx-client/commit/271c1daf8e37fe707f87c03fce54a78b20556c99))
* **deps:** update actions/setup-python action to v5 ([3b4d1ba](https://github.com/muhlba91/onyx-client/commit/3b4d1bab5d206aeafe1a8b85dbf8cefc994b508f))
* **deps:** update dependency aiohttp to v3.9.0 ([c3967c2](https://github.com/muhlba91/onyx-client/commit/c3967c280088e9508584dd3d12526a31bfb3d053))
* **deps:** update dependency aiohttp to v3.9.1 ([84fa5c9](https://github.com/muhlba91/onyx-client/commit/84fa5c9d27c24bed7dab37355047f89be5103085))
* **deps:** update dependency aioresponses to v0.7.6 ([ed3a04d](https://github.com/muhlba91/onyx-client/commit/ed3a04d3d76467faf2efd086d771d6f67fe402a3))
* **deps:** update dependency pre-commit to v3.6.0 ([bc65cf2](https://github.com/muhlba91/onyx-client/commit/bc65cf2db9e2f5374de29d3958e5c928bda37125))
* **deps:** update dependency pytest-asyncio to ^0.23.0 ([d92aa9b](https://github.com/muhlba91/onyx-client/commit/d92aa9b1844b7d44dada09da47b67744d5881168))
* **deps:** update dependency pytest-asyncio to v0.23.1 ([63ae0af](https://github.com/muhlba91/onyx-client/commit/63ae0afe77f91c64cddc44108533f08d4dc9745d))
* **deps:** update dependency pytest-asyncio to v0.23.2 ([8cb25b3](https://github.com/muhlba91/onyx-client/commit/8cb25b3436a34483322216bd1f8ca5749fbc123b))
* **deps:** update dependency ruff to v0.1.7 ([e87dc27](https://github.com/muhlba91/onyx-client/commit/e87dc27a38119249d0bf3ba893d39f6bae1103a5))
* **deps:** update google-github-actions/release-please-action action to v4 ([49badce](https://github.com/muhlba91/onyx-client/commit/49badcecf1862b4e9414a81e212e7f1f0b6d4cdf))

## [8.0.2](https://github.com/muhlba91/onyx-client/compare/v8.0.1...v8.0.2) (2023-11-17)


### Bug Fixes

* make log messages clearer for streaming ([a65d0d9](https://github.com/muhlba91/onyx-client/commit/a65d0d9f5d3c98d7f4aac9c4615536c848e2b626))

## [8.0.1](https://github.com/muhlba91/onyx-client/compare/v8.0.0...v8.0.1) (2023-11-17)


### Bug Fixes

* fix timeout and restart of read loop ([5e669bc](https://github.com/muhlba91/onyx-client/commit/5e669bc119935ca6264738891b2b90129f027739))

## [8.0.0](https://github.com/muhlba91/onyx-client/compare/v7.2.1...v8.0.0) (2023-11-17)


### ⚠ BREAKING CHANGES

* adds new method to listen for events in the background

### Features

* implement listening to events endpoint using callbacks ([330dd41](https://github.com/muhlba91/onyx-client/commit/330dd41964175ebb98a6f995e83c431805abde6d))


### Miscellaneous Chores

* **deps:** update pre-commit ([3a52c1e](https://github.com/muhlba91/onyx-client/commit/3a52c1e83492a70334b2e486509a075747e029b8))

## [7.2.1](https://github.com/muhlba91/onyx-client/compare/v7.2.0...v7.2.1) (2023-11-15)


### Bug Fixes

* fix aiohttp version to align with homeassistant ([d5c7634](https://github.com/muhlba91/onyx-client/commit/d5c763479dc01a91dd4596f4f022de1644350cd1))

## [7.2.0](https://github.com/muhlba91/onyx-client/compare/v7.1.1...v7.2.0) (2023-11-15)


### Features

* use real values for weather device tests ([d9a4e5e](https://github.com/muhlba91/onyx-client/commit/d9a4e5e48ff7c832e211f731f32742fd0a90f55e))


### Miscellaneous Chores

* **deps:** update actions/checkout action to v4 ([5beccd3](https://github.com/muhlba91/onyx-client/commit/5beccd32c11f58edc1a87a5c15cebed60611d612))
* **deps:** update dependency aiohttp to v3.8.6 ([633284e](https://github.com/muhlba91/onyx-client/commit/633284e8de57a463c1d18f79d06d2e2b0f69e8e1))
* **deps:** update dependency aioresponses to v0.7.5 ([a76bfc3](https://github.com/muhlba91/onyx-client/commit/a76bfc3a0fd13273eb5dc5f9001bdc4297525e4e))
* **deps:** update dependency black to v23.10.0 ([b21e719](https://github.com/muhlba91/onyx-client/commit/b21e7194d0c0ac245428953e5847cde6718af677))
* **deps:** update dependency black to v23.10.1 ([71b57b9](https://github.com/muhlba91/onyx-client/commit/71b57b947c2656c9367d0f58811ef44b3463b624))
* **deps:** update dependency black to v23.11.0 ([7134dc4](https://github.com/muhlba91/onyx-client/commit/7134dc403f639a50e87d3603bedcf5daba0086b7))
* **deps:** update dependency black to v23.9.0 ([7630c03](https://github.com/muhlba91/onyx-client/commit/7630c03fe3feae5a5b70b512ed28e7e7cac7911d))
* **deps:** update dependency black to v23.9.1 ([9beb2b0](https://github.com/muhlba91/onyx-client/commit/9beb2b033308868577a9e73fcdde22e1a5e9337a))
* **deps:** update dependency coverage to v7.3.1 ([1b90fcc](https://github.com/muhlba91/onyx-client/commit/1b90fcc2ef6d2b5f6bfadc9fdd8543cf995f532d))
* **deps:** update dependency coverage to v7.3.2 ([0d1b304](https://github.com/muhlba91/onyx-client/commit/0d1b304d6238bb427527d70a44fbe79142ddd625))
* **deps:** update dependency pre-commit to v3.4.0 ([6946b3c](https://github.com/muhlba91/onyx-client/commit/6946b3c31b3d906ec7708fab538e652391b1ae56))
* **deps:** update dependency pre-commit to v3.5.0 ([69ea510](https://github.com/muhlba91/onyx-client/commit/69ea510be6f861085d5098918a26969fddbcccf5))
* **deps:** update dependency pytest to v7.4.1 ([db60906](https://github.com/muhlba91/onyx-client/commit/db609065c2c011a1fc53ee5417c939a15864665c))
* **deps:** update dependency pytest to v7.4.2 ([a051c07](https://github.com/muhlba91/onyx-client/commit/a051c07dd6b93a5b2b56e5b795ab97cfa002997a))
* **deps:** update dependency pytest to v7.4.3 ([537384e](https://github.com/muhlba91/onyx-client/commit/537384e172c735ba4a29a04f2d968e57ff248ea1))
* **deps:** update dependency pytest-asyncio to ^0.22.0 ([789c7ce](https://github.com/muhlba91/onyx-client/commit/789c7ceec140883d85478f1a77a21915fbd57881))

## [7.1.1](https://github.com/muhlba91/onyx-client/compare/v7.1.0...v7.1.1) (2023-08-29)


### Bug Fixes

* fix device_type enumeration ([d9483e7](https://github.com/muhlba91/onyx-client/commit/d9483e7217fc10625889ba98617bea2f22571dbb))


### Miscellaneous Chores

* **deps:** update dependency aiohttp to v3.8.5 ([3dd61c6](https://github.com/muhlba91/onyx-client/commit/3dd61c6ec91bec8a7e893ff44a6bc376dce630ef))
* **deps:** update dependency coverage to v7.3.0 ([5606fbc](https://github.com/muhlba91/onyx-client/commit/5606fbc5d63fdc026ee3506ceb2a118f31c7293b))

## [7.1.0](https://github.com/muhlba91/onyx-client/compare/v7.0.0...v7.1.0) (2023-07-19)


### Features

* **ci:** add build verification in pipeline ([ebb017f](https://github.com/muhlba91/onyx-client/commit/ebb017f472f275f84a44c3104bf1294e562e09dd))
* remove dynamic versioning and test pypi publishing ([f4d6810](https://github.com/muhlba91/onyx-client/commit/f4d6810a18ea2987fbe643d1e5584e929c0a024e))


### Bug Fixes

* add missing device types and shutter configuration ([43331f2](https://github.com/muhlba91/onyx-client/commit/43331f295b98b5d2101c00861e67342e6b1ea5c6))


### Miscellaneous Chores

* **ci:** fix release workflow ([771ebe0](https://github.com/muhlba91/onyx-client/commit/771ebe071f625389069c4b973909124bdb324f65))
* **ci:** fix release-please commit message ([4a3904b](https://github.com/muhlba91/onyx-client/commit/4a3904b5abe5f37ddae88d8f675a900446e72348))
* **ci:** leverage pypi trusted publishers ([0439942](https://github.com/muhlba91/onyx-client/commit/04399424465d0b930a542d8b103b66bd44b9ad2e))
* **deps:** update dependency black to v23.7.0 ([3054798](https://github.com/muhlba91/onyx-client/commit/3054798fe0d1d948991a1188854bb099636dceec))
* **deps:** update dependency pre-commit to v3.3.3 ([0106403](https://github.com/muhlba91/onyx-client/commit/0106403c99ec2d5a96d6d84ad34c59fc3f4dd50a))
* **deps:** update dependency pytest to v7.3.2 ([f841806](https://github.com/muhlba91/onyx-client/commit/f84180629c6fd07ae5bb5302fb3ff70be14fd20e))
* **deps:** update dependency pytest to v7.4.0 ([e019b0f](https://github.com/muhlba91/onyx-client/commit/e019b0f82d19f320f8f2c6661a4eddae7b701f21))
* **deps:** update dependency pytest-asyncio to v0.21.1 ([6b2919c](https://github.com/muhlba91/onyx-client/commit/6b2919c1e6caf424f746450ad05ab8243dcf5bf1))
* replace standard-version with release-please ([b747f7c](https://github.com/muhlba91/onyx-client/commit/b747f7c28ee1bd06385b19866210e872f6f273d1))

## [7.0.0](https://github.com/muhlba91/onyx-client/compare/v6.1.0...v7.0.0) (2023-06-08)


### ⚠ BREAKING CHANGES

* upgrades python to 3.11

### Features

* **ci:** update coverage to v7; use coveralls github action ([eccc20d](https://github.com/muhlba91/onyx-client/commit/eccc20d48246c5e7b584b6e3f550f2222290d059))
* update dependencies ([343543b](https://github.com/muhlba91/onyx-client/commit/343543bd9f38f2d6cc8c86fdca5b1f26b9ba9d01))
* upgrade to python 3.11 ([444b6a2](https://github.com/muhlba91/onyx-client/commit/444b6a2a270e7831d41575fd91b6c46e87a4ebdc))


### Bug Fixes

* **ci:** fix renovate commit message ([e10e528](https://github.com/muhlba91/onyx-client/commit/e10e528ae0fee477d1f3802ddb78e5d059e3f802))

## [6.1.0](https://github.com/muhlba91/onyx-client/compare/v6.0.0...v6.1.0) (2023-05-29)


### Features

* update dependencies ([9d997cd](https://github.com/muhlba91/onyx-client/commit/9d997cdca56bb78c86ef3a622a3efd76c6b4e6dc))

## [6.0.0](https://github.com/muhlba91/onyx-client/compare/v5.0.1...v6.0.0) (2023-03-24)


### ⚠ BREAKING CHANGES

* downgrade to python 3.10

### Features

* revert upgrade to python 3.11 ([9a532b2](https://github.com/muhlba91/onyx-client/commit/9a532b2c7f96ffa891043ea8c95c74c03dbf12c6))

### [5.0.1](https://github.com/muhlba91/onyx-client/compare/v5.0.0...v5.0.1) (2023-03-02)


### Bug Fixes

* fix versioning ([7fbf6dd](https://github.com/muhlba91/onyx-client/commit/7fbf6dd85e9fd909b0f525f2ab8eee7e22752202))

## [5.0.0](https://github.com/muhlba91/onyx-client/compare/v4.0.1...v5.0.0) (2023-03-02)


### ⚠ BREAKING CHANGES

* update to python 3.11

### Features

* update dependencies ([cf0c45a](https://github.com/muhlba91/onyx-client/commit/cf0c45a9f594ac8f18bf1f8fc496cc5ffc4fbf3a))

### [4.0.1](https://github.com/muhlba91/onyx-client/compare/v4.0.0...v4.0.1) (2022-07-08)


### Bug Fixes

* update min python version to 3.9 ([1c27d89](https://github.com/muhlba91/onyx-client/commit/1c27d89b7a0947f1a46b406fdd9978a6e35e8f40))
* update min python version to 3.9 ([db399ab](https://github.com/muhlba91/onyx-client/commit/db399ab77be7ded714f7ffc1e22f3ec99ead1472))

## [4.0.0](https://github.com/muhlba91/onyx-client/compare/v3.1.2...v4.0.0) (2022-07-08)


### ⚠ BREAKING CHANGES

* remove brotlipy dependency

### Features

* **ci:** add snyk monitor ([d4c8877](https://github.com/muhlba91/onyx-client/commit/d4c8877c2beb8cb76dbe01835d469d79981dbe13))
* update dependencies; use python 3.10 for testing ([ab4c55e](https://github.com/muhlba91/onyx-client/commit/ab4c55ef6ca07c278c66d55fed6e38a831c3f627))


### Bug Fixes

* **ci:** add remote repo url to snyk ([de3f739](https://github.com/muhlba91/onyx-client/commit/de3f739944c150a634eef8c94a07b9a7e74b079e))
* **ci:** fix python version ([ebbf387](https://github.com/muhlba91/onyx-client/commit/ebbf387c84eada8d360b005b541bf1625efd545c))
* **ci:** remove branch modifier for snyk ([5ae9172](https://github.com/muhlba91/onyx-client/commit/5ae9172521219e0d6b856bdb93e3180f700fa994))

### [3.1.2](https://github.com/muhlba91/onyx-client/compare/v3.1.1...v3.1.2) (2022-01-16)

### [3.1.1](https://github.com/muhlba91/onyx-client/compare/v3.1.0...v3.1.1) (2021-11-24)

## [3.1.0](https://github.com/muhlba91/onyx-client/compare/v3.0.4...v3.1.0) (2021-11-24)


### Features

* add switch device; [#11](https://github.com/muhlba91/onyx-client/issues/11) ([c7477bd](https://github.com/muhlba91/onyx-client/commit/c7477bdb35de5f83ae8eb846b5cecba51122705d))
* refactor client class; fix [#10](https://github.com/muhlba91/onyx-client/issues/10) ([8a052b6](https://github.com/muhlba91/onyx-client/commit/8a052b6fd3a9716171b5a99a07814fdb7e5352e2))


### Bug Fixes

* add new click device type; do not rely on properties; fix [#8](https://github.com/muhlba91/onyx-client/issues/8) ([fa039fc](https://github.com/muhlba91/onyx-client/commit/fa039fcdb9b66486b2c495926dec5458c6c62e05))
* merge in branch next ([462852e](https://github.com/muhlba91/onyx-client/commit/462852e0fb1eefc94eb62110b36efdf362aa0a82))
* remove dependency on properties being present ([59c4f2a](https://github.com/muhlba91/onyx-client/commit/59c4f2a249fc5dfedad40f46ab900986d31dc814))

### [3.0.4](https://github.com/muhlba91/onyx-client/compare/v3.0.3...v3.0.4) (2021-11-22)


### Bug Fixes

* detect device types correctly ([c5285c0](https://github.com/muhlba91/onyx-client/commit/c5285c0b0fb6d3a3acff61dfebdb223a428ff3d8))

### [3.0.3](https://github.com/muhlba91/onyx-client/compare/v3.0.2...v3.0.3) (2021-11-22)


### Bug Fixes

* handle none types on dicts ([96c4676](https://github.com/muhlba91/onyx-client/commit/96c467609756fd5233dff0591bd117d77c6c6ce5))

### [3.0.2](https://github.com/muhlba91/onyx-client/compare/v3.0.1...v3.0.2) (2021-11-22)


### Bug Fixes

* add new click device type; do not rely on properties; fix [#8](https://github.com/muhlba91/onyx-client/issues/8) ([9e92a1c](https://github.com/muhlba91/onyx-client/commit/9e92a1c15f27aea6b2a7c1ba5c43f32d362f32a8))
* remove dependency on properties being present ([3dac7a4](https://github.com/muhlba91/onyx-client/commit/3dac7a4afffb079095d9c7a078da0acadf3150ed))

### [3.0.1](https://github.com/muhlba91/onyx-client/compare/v3.0.0...v3.0.1) (2021-11-22)

## [3.0.0](https://github.com/muhlba91/onyx-client/compare/v2.5.0...v3.0.0) (2021-11-22)


### ⚠ BREAKING CHANGES

* uses Hella API v3

### Features

* bump version to use v3 ([251f63f](https://github.com/muhlba91/onyx-client/commit/251f63fa680453117cadbd799a2e494eeb61817b))


### Bug Fixes

* fix event streaming ([60f3eae](https://github.com/muhlba91/onyx-client/commit/60f3eae6f3bec563a15a467dcc1907594969800d))
* fix line length ([28a56f6](https://github.com/muhlba91/onyx-client/commit/28a56f6494bd27120b65755f2f583e45fc26b7c2))
* fix mapping of animations ([1ddea91](https://github.com/muhlba91/onyx-client/commit/1ddea910fd167cf38447c487d19a8cf81d143469))
* remove print statements ([f267b8c](https://github.com/muhlba91/onyx-client/commit/f267b8ccf66bad8afea4f76dbf81473198bc19b4))
* remove print statements ([5b14d2a](https://github.com/muhlba91/onyx-client/commit/5b14d2ab47534c92e063f21f2ab9715e3ef22210))
* support partial updates of animations ([7eafab3](https://github.com/muhlba91/onyx-client/commit/7eafab3f53d2173912e5bcdb0d8f7658fa5883f0))

## [2.5.0](https://github.com/muhlba91/onyx-client/compare/v2.4.0...v2.5.0) (2021-11-21)


### Features

* upgrade to API v3; fix [#5](https://github.com/muhlba91/onyx-client/issues/5) ([be1b1c3](https://github.com/muhlba91/onyx-client/commit/be1b1c39ca7472251e8243917480270de4f2eae7))

## [2.4.0](https://github.com/muhlba91/onyx-client/compare/v2.3.1...v2.4.0) (2021-02-14)


### Features

* add events endpoint, fix [#4](https://github.com/muhlba91/onyx-client/issues/4) ([5331c71](https://github.com/muhlba91/onyx-client/commit/5331c71dedbe839d8ca93b012afd612e2854a7b8))
* add update_with method to devices ([5e01c11](https://github.com/muhlba91/onyx-client/commit/5e01c11bf6e9221d6f42a5aa61eaab0d1ea767cc))

### [2.3.1](https://github.com/muhlba91/onyx-client/compare/v2.3.0...v2.3.1) (2021-02-12)


### Bug Fixes

* fix parsing of boolean values ([1bb9717](https://github.com/muhlba91/onyx-client/commit/1bb9717a2f1da871e6562d006f6b69d319e5b75c))

## [2.3.0](https://github.com/muhlba91/onyx-client/compare/v2.2.0...v2.3.0) (2021-02-12)


### Features

* add switch button and drive direction ([f378d96](https://github.com/muhlba91/onyx-client/commit/f378d9635cf0f26924242e860666793cef3b9a0c))

## [2.2.0](https://github.com/muhlba91/onyx-client/compare/v2.1.0...v2.2.0) (2021-02-10)


### Features

* add drivetime and rotationtime properties to shutters ([9ac7e95](https://github.com/muhlba91/onyx-client/commit/9ac7e9511caa0578684240c2e0d6890a375f13bc))

## [2.1.0](https://github.com/muhlba91/onyx-client/compare/v2.0.2...v2.1.0) (2021-02-09)


### Features

* downgrade python to 3.8 ([e140367](https://github.com/muhlba91/onyx-client/commit/e140367bb6138c7ed33e0712d1fa9d233fbf9c1d))


### Bug Fixes

* downgrade to python 3.8 ([dec639b](https://github.com/muhlba91/onyx-client/commit/dec639bf42ccfd6ba06478d8179b5606c3544e34))

### [2.0.2](https://github.com/muhlba91/onyx-client/compare/v2.0.1...v2.0.2) (2021-02-09)


### Bug Fixes

* fix changelog duplication ([5e2c02e](https://github.com/muhlba91/onyx-client/commit/5e2c02e6e5d56664e5e4f71b6be0827daf7d118b))

### [2.0.1](https://github.com/muhlba91/onyx-client/compare/v2.0.0...v2.0.1) (2021-02-09)


### Bug Fixes

* fix versioning ([5ef5810](https://github.com/muhlba91/onyx-client/commit/5ef581036f472bcf1874e33ba4e962c8d20c3b97))
* remove package json from versioning ([49e6506](https://github.com/muhlba91/onyx-client/commit/49e6506c56909dff64dc1b632c096ee237a695b5))

## 2.0.0 (2021-02-09)


### ⚠ BREAKING CHANGES

* update to api v2, include new properties and positions

### Features

* update to api v2, include new properties and positions ([0b1c497](https://github.com/muhlba91/onyx-client/commit/0b1c497262a91c7b61b65eb9f7c315eac16522d9))


### Bug Fixes

* json payload for post requests ([f41e0be](https://github.com/muhlba91/onyx-client/commit/f41e0bea5a496b0cdad2b697ce483bcd8002a716))
