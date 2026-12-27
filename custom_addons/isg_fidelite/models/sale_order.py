from odoo import models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        res = super().action_confirm()
        Mouvement = self.env['isg.fidelite.mouvement'].sudo()
        for order in self:
            points = int(order.amount_untaxed // 10)  # 1 point pour 10 (HT)
            if points > 0 and not Mouvement.search_count([('order_id', '=', order.id)]):
                Mouvement.create({
                    'partner_id': order.partner_id.id,
                    'order_id': order.id,
                    'points': points,
                    'motif': 'Commande %s' % order.name,
                })
        return res

    def _action_cancel(self):
        res = super()._action_cancel()
        self.env['isg.fidelite.mouvement'].sudo().search([('order_id', 'in', self.ids)]).unlink()
        return res