from odoo import fields, models


class StockLocation(models.Model):
    _inherit = 'stock.location'

    analytic_account_id = fields.Many2one(
        comodel_name='account.analytic.account',
        string='Analytic Account',
        check_company=True,
        help='Analytic account linked to this inventory location for cost and movement traceability.',
    )
    trace_on_stock_moves = fields.Boolean(
        string='Trace on Stock Moves',
        default=True,
        help='Automatically propagate this location\'s analytic account onto stock moves and related accounting entries.',
    )

