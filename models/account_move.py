from odoo import api, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    @api.model_create_multi
    def create(self, vals_list):
        """Inject stock location analytic_distribution into journal item creation vals."""
        distribution = self.env.context.get('stock_location_analytic_distribution')
        if distribution:
            for vals in vals_list:
                for line_cmd in vals.get('line_ids', []):
                    if (
                        isinstance(line_cmd, (list, tuple))
                        and len(line_cmd) == 3
                        and line_cmd[0] == 0
                        and isinstance(line_cmd[2], dict)
                        and not line_cmd[2].get('analytic_distribution')
                    ):
                        line_cmd[2]['analytic_distribution'] = distribution
        return super().create(vals_list)