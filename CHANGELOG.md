# Changelog

## [0.31.0](https://github.com/kernel/hypeman-python/compare/v0.30.0...v0.31.0) (2026-12-17)


### Features

* Import Firecracker standby instances from trusted peers ([f4aa522](https://github.com/kernel/hypeman-python/commit/f4aa52292b8d2d8d00a9fa902163f1fe22a4551f))


### Styles

* normalize semgrep workflow formatting ([2862788](https://github.com/kernel/hypeman-python/commit/28627887d307ca0eb176c15cbc37d16152746f8d))

## [0.30.0](https://github.com/kernel/hypeman-python/compare/v0.28.0...v0.30.0) (2026-11-30)


### Features

* Add force option to instance stop ([3ae497e](https://github.com/kernel/hypeman-python/commit/3ae497eeaf68f8a45cd2a4fd12073b80c26a0677))
* Add Windows hypervisor primitives ([5c037b9](https://github.com/kernel/hypeman-python/commit/5c037b9f9c5926025ba9e5852bea964b4e1ace7c))
* Allow updating instance network bandwidth after creation ([e7c8d96](https://github.com/kernel/hypeman-python/commit/e7c8d964cb4ca1b69cffff683a47404ba0b7546e))
* Integrate vendor VFIO vGPUs into the instance lifecycle ([24934bb](https://github.com/kernel/hypeman-python/commit/24934bb5e6f4a2ab636e0d893d056276ce2fd3dd))
* Place vGPU profiles the driver hides from creatable lists ([3578ec1](https://github.com/kernel/hypeman-python/commit/3578ec14db5cf79817e7e8606c9e260865deafd3))
* Support per-build registry credentials ([938d880](https://github.com/kernel/hypeman-python/commit/938d880dc46a012d9c622758746765bf624258fc))
* Update Hypeman build toolchains to Go 1.26.10 ([6a79c69](https://github.com/kernel/hypeman-python/commit/6a79c6927c90a1b35c971dcb749d1cddc0ecf8e3))

## [0.28.0](https://github.com/kernel/hypeman-python/compare/v0.27.0...v0.28.0) (2026-09-01)


### Features

* Add local image tagging on shared content storage ([a466b24](https://github.com/kernel/hypeman-python/commit/a466b241a26272ca1e1e1c5ba0d787c3e26ed582))

## [0.27.0](https://github.com/kernel/hypeman-python/compare/v0.2.0...v0.27.0) (2026-08-31)


### Features

* Allow skipping graceful shutdown on instance delete ([cfc7ca8](https://github.com/kernel/hypeman-python/commit/cfc7ca84d29e364889896f01c6e10cedd3ec0541))


### Chores

* align release version ([918cac7](https://github.com/kernel/hypeman-python/commit/918cac7aea641e285791de9d2377fc245b696da7))

## [0.2.0](https://github.com/kernel/hypeman-python/compare/v0.1.0...v0.2.0) (2026-08-21)


### Features

* Repair SDK tracking generation ([da303fc](https://github.com/kernel/hypeman-python/commit/da303fcc32f896bcba886a5101a82d8a6ba728cd))

## [0.1.0](https://github.com/kernel/hypeman-python/compare/v0.0.1...v0.1.0) (2026-08-17)


### Features

* add exec and copy WebSocket APIs ([654958e](https://github.com/kernel/hypeman-python/commit/654958e88c2dd079dd0127cf6cf31cd990b3a768))
* add Python SDK WebSocket primitives ([103ef77](https://github.com/kernel/hypeman-python/commit/103ef77803b0377c65c72f0e86a4213a2c86a341))
* Use PyPI trusted publishing ([894fcad](https://github.com/kernel/hypeman-python/commit/894fcad5ef7b8c2132cfef42934d80dad85b3ef9))


### Bug Fixes

* bootstrap empty Python production repo ([4cf851e](https://github.com/kernel/hypeman-python/commit/4cf851e21bfe1e48a6b4ba4f8ec4417f4f4d5e52))
* bound WebSocket frames before dispatch ([caf7196](https://github.com/kernel/hypeman-python/commit/caf71961faafb465db0d8f7c00de1d40e56ba731))
* harden Python release gates ([870bee9](https://github.com/kernel/hypeman-python/commit/870bee9282b5ceb1ffc30ac9bbeb19a3e422cc33))
* tighten WebSocket API contracts ([dec9f14](https://github.com/kernel/hypeman-python/commit/dec9f14361d7e6dda73da2e7ee29896cd621b0d8))


### Chores

* initialize SDK release history ([677f579](https://github.com/kernel/hypeman-python/commit/677f579d0e5a5d45d4457bfe8ed5d923e03da0a6))
