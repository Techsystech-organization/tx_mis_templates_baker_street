# -*- coding: utf-8 -*-
{
    'name': "Techsystech MIS Templates and Improvements",

    'summary': "Adds ready made templates for the MIS Reporting addon",

    'description': """
    This module provides ready-made templates for the MIS Reporting addon, streamlining the reporting process and enhancing usability.
    It also removes the pdf reports from the Odoo Mates Account module to avoid confusion for the user in which reports to use.
    """,

    'author': "Techsystech",
    'website': "https://erp.techsystech.io",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Accounting',
    'version': '18.0',

    # any module necessary for this one to work correctly
    'depends': ['base', 'account', 'om_account_accountant', 'om_account_daily_reports','accounting_pdf_reports', 'mis_builder'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/hidden_menus.xml',
        'data/report_styles.xml',
        'data/profit_and_loss_report.xml',
        'data/unallocated_profit_and_loss_report.xml',
        'data/balance_sheet_report.xml',
        'data/sales_tax_report.xml',
        'views/menus.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

