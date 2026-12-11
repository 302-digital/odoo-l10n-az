# -*- coding: utf-8 -*-
from odoo import models
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    # Unified chart of accounts for commercial organisations of the Republic of
    # Azerbaijan (Ministry of Finance, order İ-38 of 2006-04-18, current edition per
    # Collegium decision Q-01 of 2017-01-30). Odoo code = 3 official digits + 2
    # subaccount digits; "00" is the synthetic account itself.

    @template("az")
    def _get_az_template_data(self):
        return {
            "name": "Azerbaijan (MinFin unified chart)",
            "code_digits": "5",
            "property_account_receivable_id": "az21100",
            "property_account_payable_id": "az53100",
        }

    @template("az", "res.company")
    def _get_az_res_company(self):
        return {
            self.env.company.id: {
                "account_fiscal_country_id": "base.az",
                "income_account_id": "az60100",
                "expense_account_id": "az72100",
                "bank_account_code_prefix": "223",
                "cash_account_code_prefix": "221",
                "transfer_account_code_prefix": "222",
                "transfer_account_id": "az22201",
                "account_journal_suspense_account_id": "az22290",
                "income_currency_exchange_account_id": "az61191",
                "expense_currency_exchange_account_id": "az73191",
                "account_journal_early_pay_discount_loss_account_id": "az60390",
                "account_journal_early_pay_discount_gain_account_id": "az61192",
                "default_cash_difference_income_account_id": "az61190",
                "default_cash_difference_expense_account_id": "az73190",
                "account_sale_tax_id": "az_vat_sale_18",
                "account_purchase_tax_id": "az_vat_purchase_18",
            },
        }

    @template("az", "account.journal")
    def _get_az_account_journal(self):
        return {
            "cash": {
                "name": self.env._("Cash"),
                "type": "cash",
                "default_account_id": "az22100",
            },
            "bank": {"default_account_id": "az22300"},
        }
