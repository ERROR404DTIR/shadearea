# shadearea

Calculate shade-cloth area and purchase quantity with overlap allowance.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green) ![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

<p align="center"><img src="assets/activity.svg" alt="shade cloth material estimator" width="520"></p>

## Quick start

```bash
python3 main.py
```

Example:

```bash
python3 main.py --length 12 --width 4 --overlap 0.15
```

No API key, network connection, or third-party package is required. Results are printed as JSON.

## Self-test

```bash
python3 main.py --self-test
```

## Assumptions

Outputs are estimates from a simplified model. Verify product specifications, applicable standards, and site conditions before using results for real-world work.

## Contributing

Issues and focused pull requests are welcome. Keep the tool dependency-free and add a reproducible self-test for behavior changes.
