# -*- coding: utf-8 -*-

from odoo import models, fields, api


class MisReport(models.Model):
    _inherit = "mis.report"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.report_balance_sheet').id,
                self.env.ref('tx_mis_templates_and_improvements.report_profit_and_loss').id,
                self.env.ref('tx_mis_templates_and_improvements.report_unallocated_profit_and_loss').id,
                self.env.ref('tx_mis_templates_and_improvements.report_sales_tax').id,
            ]:
                raise ValueError("You cannot modify this report template since it is a report template template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)


class MisReportInstance(models.Model):
    _inherit = "mis.report.instance"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.profit_and_loss_report_instance').id,
                self.env.ref('tx_mis_templates_and_improvements.balance_sheet_report_instance').id,
                self.env.ref('tx_mis_templates_and_improvements.sales_tax_report_instance').id,
            ]:
                raise ValueError("You cannot modify this report since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

class MisReportSubreport(models.Model):
    _inherit = "mis.report.subreport"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.balance_sheet_subreport_pl').id,
                self.env.ref('tx_mis_templates_and_improvements.balance_sheet_subreport_plu').id,
            ]:
                raise ValueError("You cannot modify this subreport since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

class MisReportStyle(models.Model):
    _inherit = "mis.report.style"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.main_header_style').id,
                self.env.ref('tx_mis_templates_and_improvements.secondary_header_style').id,
                self.env.ref('tx_mis_templates_and_improvements.expanded_account_type_header_style').id,
                self.env.ref('tx_mis_templates_and_improvements.expanded_account_type_style').id,
            ]:
                raise ValueError("You cannot modify this style since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

class MisReportInstancePeriod(models.Model):
    _inherit = "mis.report.instance.period"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.balance_sheet_period_current_year').id,
                self.env.ref('tx_mis_templates_and_improvements.balance_sheet_period_last_year').id,
                self.env.ref('tx_mis_templates_and_improvements.profit_and_loss_period_current_year').id,
                self.env.ref('tx_mis_templates_and_improvements.profit_and_loss_period_last_year').id,
                self.env.ref('tx_mis_templates_and_improvements.sales_tax_period_current_month').id,
                self.env.ref('tx_mis_templates_and_improvements.sales_tax_period_last_month').id,
            ]:
                raise ValueError("You cannot modify this report period since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

class MisReportKPI(models.Model):
    _inherit = "mis.report.kpi"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.kpi_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_bank_and_cash').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_receivables').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_current_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_other_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_fixed_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_liability_and_equity').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_payables').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_liability').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_equity').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_retained_earnings').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_profit_and_loss').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_revenue').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_cost_of_revenue').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expense').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_net_profit').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_income').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_cost_of_revenue_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expense_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_pl_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_retained_earnings_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_undistributed_profit_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_taxable_sales').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_tax_total').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_non_taxable_sales').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_gross_sales').id,
            ]:
                raise ValueError("You cannot modify this KPI since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

class MisReportKPIExpression(models.Model):
    _inherit = "mis.report.kpi.expression"

    def write(self, vals):
        # allow bypass during module installation/upgrade or when an explicit
        # skip flag is provided in the context.
        ctx = self.env.context or {}
        if any(ctx.get(k) for k in ('install_mode', 'module_install', 'module_upgrade')):
            return super().write(vals)

        for id in self.ids:
            if id in [
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_bank_and_cash').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_receivables').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_current_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_other_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_fixed_assets').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_liability_and_equity').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_payables').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_liability').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_equity').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_retained_earnings').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_profit_and_loss').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_revenue').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_cost_of_revenue').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_expense').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_net_profit').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_income').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_cost_of_revenue_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_expense_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_pl_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_retained_earnings_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_undistributed_profit_prev_yr_cum').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_taxable_sales').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_tax_total').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_non_taxable_sales').id,
                self.env.ref('tx_mis_templates_and_improvements.kpi_expr_gross_sales').id,
            ]:
                raise ValueError("You cannot modify this KPI expression since it is a template. If you want to modify it, please copy it and modify the copy.")
        return super().write(vals)

