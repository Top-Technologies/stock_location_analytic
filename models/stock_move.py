from odoo import api, fields, models


class StockMove(models.Model):
    _inherit = 'stock.move'

    analytic_account_id = fields.Many2one(
        comodel_name='account.analytic.account',
        string='Analytic Account',
        compute='_compute_analytic_account_id',
        store=True,
        readonly=False,
        check_company=True,
        help='Analytic account traced from the destination or source inventory location.',
    )

    @api.depends(
        'location_id',
        'location_id.analytic_account_id',
        'location_id.trace_on_stock_moves',
        'location_dest_id',
        'location_dest_id.analytic_account_id',
        'location_dest_id.trace_on_stock_moves',
    )
    def _compute_analytic_account_id(self):
        for move in self:
            if move.location_dest_id.trace_on_stock_moves and move.location_dest_id.analytic_account_id:
                move.analytic_account_id = move.location_dest_id.analytic_account_id
            elif move.location_id.trace_on_stock_moves and move.location_id.analytic_account_id:
                move.analytic_account_id = move.location_id.analytic_account_id
            elif not move.analytic_account_id:
                move.analytic_account_id = False

    def _get_location_analytic_distribution(self):
        """Return Odoo analytic_distribution JSON dict for this move."""
        self.ensure_one()
        if self.analytic_account_id:
            return {str(self.analytic_account_id.id): 100.0}
        return False

    def _create_account_move(self):
        """Propagate location analytic distribution into Odoo 19 stock valuation journal entries."""
        self.filtered(lambda m: not m.analytic_account_id)._compute_analytic_account_id()
        for analytic_account, moves in self.grouped('analytic_account_id').items():
            if analytic_account:
                distribution = {str(analytic_account.id): 100.0}
                super(
                    StockMove,
                    moves.with_context(stock_location_analytic_distribution=distribution),
                )._create_account_move()
            else:
                super(StockMove, moves)._create_account_move()