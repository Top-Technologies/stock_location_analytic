from odoo import fields, models


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    analytic_account_id = fields.Many2one(
        comodel_name='account.analytic.account',
        string='Analytic Account',
        related='move_id.analytic_account_id',
        store=True,
        readonly=True,
    )
