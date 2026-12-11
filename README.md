# Azerbaijan - Accounting (Odoo 19.0)

[![License: LGPL-3](https://img.shields.io/badge/license-LGPL--3-blue.svg)](LICENSE)

Accounting localization for Azerbaijan for Odoo 19.0 (Community and Enterprise):
the unified chart of accounts of the Ministry of Finance, VAT and withholding taxes,
fiscal positions and a VAT return, with names in Azerbaijani, Russian and English.

Maintained by [302 Digital](https://302.digital).

## Contents

| Module | Description |
|---|---|
| [`l10n_aze`](l10n_aze) | Chart template `az`: 194 accounts in 54 groups (3 official digits + 2 subaccount digits), VAT 18% / 0% / exempt, reverse charge, withholding taxes, 4 fiscal positions, VAT return report |

The chart follows the unified chart of accounts for commercial organisations
(Ministry of Finance order İ-38 of 18.04.2006, edition of Collegium decision
Q-01 of 30.01.2017). Row codes of the VAT return are ours; check them against
the current official form before filing.

## Installation

1. Add this repository (branch `19.0`) to your `addons_path`.
2. Install **Azerbaijan - Accounting** (`l10n_aze`); it depends only on `account`.
3. For a company with country Azerbaijan and currency AZN, open
   *Accounting → Configuration → Settings → Fiscal Localization*, choose
   **Azerbaijan (MinFin unified chart)** and save, before posting any entries.

Branches: [`18.0`](../../tree/18.0), [`19.0`](../../tree/19.0), [`20.0`](../../tree/20.0).

## Support

Issues and pull requests are welcome. For implementation and support in
Azerbaijan contact [302 Digital](https://302.digital).

## License

[LGPL-3](LICENSE).
